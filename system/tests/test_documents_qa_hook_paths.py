"""Regression for document-only Git discovery in both QA hook events."""

from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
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
