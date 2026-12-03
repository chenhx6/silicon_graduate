"""Git discovery and subprocess timeout regressions for both QA hook events."""

import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from time import monotonic
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import documents_qa_hook as hook


class HookDocumentPaths(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()
        self.git('init', '-q')
        self.write('.gitignore', 'tmp/\nignored.md\n')
        self.write('notes.md', 'Original note.\n')
        self.write('system/asset.csv', '0\n')
        self.git('add', '--', '.gitignore', 'notes.md', 'system/asset.csv')
        self.commit()

    def git(self, *args):
        subprocess.run(['git', '-C', str(self.root), *args], check=True, capture_output=True)

    def commit(self):
        self.git('-c', 'user.name=Fixture', '-c', 'user.email=fixture@example.invalid', 'commit', '-qm', 'fixture')

    def write(self, relative, text):
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='utf-8')

    def event(self, name):
        payload = {'hook_event_name': name, 'session_id': 'fixture', 'turn_id': 'discovery'}
        return hook.handle(self.root, payload)

    def supervised_payload(self, event, turn):
        return {'hook_event_name': event, 'session_id': 'fixture', 'turn_id': turn}

    def read_receipt(self, payload):
        path = hook.turn_cache(self.root) / f'{hook.turn_key(payload)}-qa.json'
        return json.loads(path.read_text(encoding='utf-8'))

    def replace_worker(self, code, children):
        launch = subprocess.Popen

        def substitute(command, **kwargs):
            if command[-2] == '--worker':
                process = launch([sys.executable, '-c', code], **kwargs)
                children.append(process)
                return process
            return launch(command, **kwargs)

        return patch.object(hook.subprocess, 'Popen', side_effect=substitute)

    def test_supervised_hook_checks_new_document_and_records_phases(self):
        start = self.supervised_payload('UserPromptSubmit', 'regular')
        self.assertEqual(hook.run_hook(self.root, start), {})
        self.write('knowledge/新文档.md', '$$\n')
        stop = self.supervised_payload('Stop', 'regular')
        response = hook.run_hook(self.root, stop)
        self.assertEqual(response['decision'], 'block')
        receipt = self.read_receipt(stop)
        self.assertEqual(receipt['status'], 'failed')
        self.assertIn('git_enumeration', receipt['execution']['completed_stages_seconds'])
        self.assertIn('document_comparison', receipt['execution']['completed_stages_seconds'])

    def test_both_events_time_out_with_a_receipt_and_keep_the_initial_failure(self):
        progress = hook.TRACE_PREFIX.decode() + json.dumps({'stage': 'git_enumeration'})
        code = f'import sys, time\nprint({progress!r}, file=sys.stderr, flush=True)\ntime.sleep(60)\n'
        for event in ('UserPromptSubmit', 'Stop'):
            with self.subTest(event=event):
                payload = self.supervised_payload(event, event)
                if event == 'Stop':
                    self.assertEqual(hook.handle(self.root, dict(payload, hook_event_name='UserPromptSubmit')), {})
                children = []
                started = monotonic()
                with self.replace_worker(code, children):
                    response = hook.run_hook(self.root, payload, timeout=1)
                self.assertLess(monotonic() - started, 7)
                self.assertIsNotNone(children[0].poll())
                self.assertIn('HOOK_DEADLINE at git_enumeration', response['systemMessage'])
                receipt = self.read_receipt(payload)
                self.assertEqual(receipt['event'], event)
                self.assertFalse(receipt['delivery_allowed'])
                self.assertEqual(receipt['execution']['budget_seconds'], 1)
                if event == 'UserPromptSubmit':
                    stop = self.supervised_payload('Stop', event)
                    self.assertIn('UserPromptSubmit tool_error', hook.handle(self.root, stop)['systemMessage'])
                    self.assertEqual(self.read_receipt(stop), receipt)

    def test_worker_exit_and_invalid_output_record_tool_errors(self):
        for code, issue in (('raise SystemExit(7)', 'WORKER_EXIT'), ("print('no JSON')", 'WORKER_PROTOCOL')):
            with self.subTest(issue=issue):
                payload = self.supervised_payload('Stop', issue)
                with self.replace_worker(code, []):
                    response = hook.run_hook(self.root, payload)
                self.assertIn(issue, response['systemMessage'])
                receipt = self.read_receipt(payload)
                self.assertEqual(receipt['issues'][0]['code'], issue)
                self.assertFalse(receipt['delivery_allowed'])

    def test_project_deadlines_reserve_time_to_report_worker_failure(self):
        project = Path(__file__).resolve().parents[2]
        config = json.loads((project / '.codex/hooks.json').read_text(encoding='utf-8'))
        for event in hook.HOOK_EVENTS:
            with self.subTest(event=event):
                for group in config['hooks'][event]:
                    for command in group['hooks']:
                        self.assertGreater(command['timeout'], hook.WORK_TIMEOUT_SECONDS + hook.RECEIPT_TIMEOUT_SECONDS + 4)

    def test_both_events_prune_other_files_before_document_reads(self):
        self.write('notes.md', 'Edited note.\n')
        self.write('system/asset.csv', '1\n')
        self.write('raw/proposal/稿件 Draft.TeX', 'Staged draft.\n')
        self.git('add', '--', 'raw/proposal/稿件 Draft.TeX')
        self.write('raw/writing/gpt/Appendix.LTX', 'Untracked draft.\n')
        self.write('ignored.md', '$$\n')
        self.write('raw/papers/original.md', '$$\n')
        self.write('outputs/data/array.csv', '1\n')
        baseline = {'notes.md', 'raw/proposal/稿件 Draft.TeX', 'raw/writing/gpt/Appendix.LTX'}

        with patch.object(hook, 'read_documents', wraps=hook.read_documents) as read_documents:
            self.assertEqual(self.event('UserPromptSubmit'), {})
            self.assertEqual(set(read_documents.call_args.args[1]), baseline)

        report = 'outputs/reports/topic/Report.Markdown'
        self.write(report, '$$\n')
        self.write('outputs/reports/topic/figure.svg', 'fixture\n')
        self.git('add', '--', report, 'outputs/reports/topic/figure.svg')
        self.commit()

        with patch.object(hook, 'read_documents', wraps=hook.read_documents) as read_documents:
            response = self.event('Stop')
            self.assertEqual(set(read_documents.call_args.args[1]), baseline | {report})
        self.assertEqual(response.get('decision'), 'block')
        self.assertIn(f'{report}:1 MATH_UNCLOSED', response['reason'])


if __name__ == '__main__':
    unittest.main()
