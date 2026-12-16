"""Incremental document discovery and subprocess timeout regressions for both QA hook events."""

import json
import os
from pathlib import Path
import shutil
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
        self.assertIn('document_inventory', receipt['execution']['completed_stages_seconds'])
        self.assertIn('document_comparison', receipt['execution']['completed_stages_seconds'])

    def test_both_events_time_out_with_a_receipt_and_keep_the_initial_failure(self):
        progress = hook.TRACE_PREFIX.decode() + json.dumps({'stage': 'document_inventory'})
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
                self.assertIn('HOOK_DEADLINE at document_inventory', response['systemMessage'])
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
                commands = [command for group in config['hooks'][event] for command in group['hooks']
                            if 'documents_qa_hook.py' in command['command']]
                self.assertTrue(commands)
                for command in commands:
                    self.assertGreater(command['timeout'], hook.WORK_TIMEOUT_SECONDS + hook.RECEIPT_TIMEOUT_SECONDS + 4)
                    for key in ('command', 'commandWindows'):
                        self.assertNotIn('git ', command[key])

    def test_both_events_prune_other_files_before_document_reads(self):
        self.write('notes.md', 'Edited note.\n')
        self.write('system/asset.csv', '1\n')
        self.write('raw/proposal/稿件 Draft.TeX', 'Staged draft.\n')
        self.git('add', '--', 'raw/proposal/稿件 Draft.TeX')
        self.write('raw/writing/gpt/Appendix.LTX', 'Untracked draft.\n')
        self.write('ignored.md', '$$\n')
        self.write('raw/papers/original.md', '$$\n')
        self.write('outputs/data/array.csv', '1\n')

        with patch.object(hook, 'check_bytes', side_effect=AssertionError('submit must not lint')):
            self.assertEqual(self.event('UserPromptSubmit'), {})

        report = 'outputs/reports/topic/Report.Markdown'
        self.write(report, '$$\n')
        self.write('outputs/reports/topic/figure.svg', 'fixture\n')
        self.git('add', '--', report, 'outputs/reports/topic/figure.svg')
        self.commit()

        with patch.object(hook, 'check_bytes', wraps=hook.check_bytes) as check:
            response = self.event('Stop')
            self.assertEqual({call.args[0] for call in check.call_args_list}, {report})
        self.assertEqual(response.get('decision'), 'block')
        self.assertIn(f'{report}:1 MATH_UNCLOSED', response['reason'])

    def test_no_git_no_report_scan_and_no_repeat_reads(self):
        self.write('system/report-contracts/registry.json', 'invalid registry')
        self.write('knowledge/已有.md', '正文\n')
        self.write('outputs/ignore.pdf', 'not a document source')
        self.write('raw/papers/paper.md', '$$\n')
        with patch('documents_qa.git', side_effect=AssertionError('git called')):
            self.assertEqual(self.event('UserPromptSubmit'), {})
            self.assertEqual(self.event('Stop'), {})
            with patch.object(hook, 'check_bytes', side_effect=AssertionError('unmodified document')):
                start = self.supervised_payload('UserPromptSubmit', 'again')
                self.assertEqual(hook.handle(self.root, start), {})
                self.assertEqual(hook.handle(self.root, dict(start, hook_event_name='Stop')), {})

    def test_same_size_rewrite_and_restored_mtime(self):
        self.event('UserPromptSubmit')
        path = self.root / 'notes.md'
        old = path.stat()
        path.write_bytes(b'\xff' + b'x' * (old.st_size - 1))
        os.utime(path, ns=(old.st_atime_ns, old.st_mtime_ns))
        self.assertIn('ENCODING', self.event('Stop')['reason'])

    def test_overlapping_turns_keep_their_own_document_versions(self):
        first = self.supervised_payload('UserPromptSubmit', 'first')
        second = self.supervised_payload('UserPromptSubmit', 'second')
        hook.handle(self.root, first)
        self.write('notes.md', 'bad \ufffd\n')
        hook.handle(self.root, second)
        self.write('notes.md', 'heading\nbad \ufffd\n')
        self.assertEqual(hook.handle(self.root, dict(second, hook_event_name='Stop')), {})
        self.assertEqual(hook.handle(self.root, dict(first, hook_event_name='Stop'))['decision'], 'block')

    def test_render_failure_preserves_other_diagnostics_and_is_retried(self):
        self.event('UserPromptSubmit')
        self.write('notes.md', '| key | x |\n| --- | --- |\n| v | $|x|$ |\n')
        with patch.object(hook, 'check_render', side_effect=OSError('renderer unavailable')):
            self.assertIn('TABLE_ROW', self.event('Stop')['reason'])
            self.write('notes.md', r'$\alpha$')
            self.assertIn('renderer unavailable', self.event('Stop')['systemMessage'])
        with patch.object(hook, 'check_render', return_value=[]) as render:
            self.assertIn('passed', self.event('Stop')['systemMessage'])
            render.assert_called_once()

    def test_text_only_edit_skips_rendering_of_old_formula_blocks(self):
        self.write('notes.md', '题目\n\n$$\n' + r'\badtex' + '\n$$\n\n旧段落\n')
        self.event('UserPromptSubmit')
        self.write('notes.md', '新题目\n\n$$\n' + r'\badtex' + '\n$$\n\n新段落\n')
        with patch.object(hook, 'check_render', side_effect=AssertionError('old formula')):
            self.assertEqual(self.event('Stop'), {})

    @unittest.skipUnless(shutil.which('pandoc'), 'Pandoc unavailable')
    def test_render_position_for_changed_paragraph_and_legacy_math(self):
        old = r'已有 $\oldcommand$' + '\n\n'
        self.write('notes.md', old + '新段落\n')
        self.event('UserPromptSubmit')
        self.write('notes.md', '标题\n\n' + old + '正文\n\n' + r'新式 $\badtex$' + '\n')
        result = self.event('Stop')
        self.assertIn('notes.md:7 MATH_RENDER', result['reason'])
        self.assertNotIn('notes.md:3', result['reason'])

    @unittest.skipUnless(shutil.which('pandoc'), 'Pandoc unavailable')
    def test_table_rendering_and_unchanged_document_after_repair(self):
        self.event('UserPromptSubmit')
        table = '| Name | x |\n| --- | --- |\n'
        self.write('notes.md', table + '| V | $|x|$ |\n\n' + r'$\badtex$')
        reason = self.event('Stop')['reason']
        self.assertIn('TABLE_ROW', reason)
        self.assertIn('MATH_RENDER', reason)
        self.write('notes.md', table + r'| V | $\lvert x\rvert$ |')
        self.assertIn('passed', self.event('Stop')['systemMessage'])
        with patch.object(hook, 'check_bytes', side_effect=AssertionError('repeated check')):
            self.assertIn('passed', self.event('Stop')['systemMessage'])


if __name__ == '__main__':
    unittest.main()
