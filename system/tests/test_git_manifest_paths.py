"""Publication path boundaries, using isolated local repositories only."""
import importlib.util
from unittest.mock import patch
from contextlib import redirect_stdout
import io
from pathlib import Path
import subprocess
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts/git/git20260905.py'
spec = importlib.util.spec_from_file_location('manifest_helper', SCRIPT)
helper = importlib.util.module_from_spec(spec)
spec.loader.exec_module(helper)


class ManifestPaths(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.git('init', '-q')
        self.git('-c', 'user.name=Test', '-c', 'user.email=test@example.invalid',
                 'commit', '--allow-empty', '-qm', 'baseline')

    def tearDown(self):
        self.tmp.cleanup()

    def git(self, *args):
        return subprocess.check_output(['git', '-C', str(self.root), *args])

    def test_unicode_quotes_and_whitespace(self):
        names = ['knowledge/中文 "引号".md', 'knowledge/ trailing .md', 'knowledge/a\nb.md']
        for name in names:
            p = self.root / name
            p.parent.mkdir(exist_ok=True)
            p.write_text('x')
        self.assertEqual(helper.changed_paths(self.root), set(names))

    def test_literal_metacharacter_filename(self):
        name = 'knowledge/[abc]*.md'
        p = self.root / name
        p.parent.mkdir()
        p.write_text('x')
        helper.validate_stage_path(self.root, name)
        self.assertIn(name, helper.changed_paths(self.root))

    def test_reject_directory_dot_traversal_and_protected(self):
        (self.root / 'knowledge').mkdir()
        for name in ['.', 'knowledge', '../escape', 'knowledge/../PLAN.md',
                     '/absolute', 'raw/test.pdf', 'PLAN.md', '.git/config']:
            with self.subTest(name=name), self.assertRaises(ValueError):
                helper.validate_stage_path(self.root, name)

    def test_reject_symlink_to_protected_file(self):
        (self.root / 'PLAN.md').write_text('protected')
        (self.root / 'knowledge').mkdir()
        (self.root / 'knowledge/link.md').symlink_to('../PLAN.md')
        with self.assertRaises(ValueError):
            helper.validate_stage_path(self.root, 'knowledge/link.md')

    def test_rename_rejected_without_mutating_index(self):
        (self.root / 'before').write_text('x')
        self.git('add', '--', 'before')
        self.git('-c', 'user.name=Test', '-c', 'user.email=test@example.invalid',
                 'commit', '-qm', 'file')
        self.git('mv', 'before', 'after')
        before = self.git('diff', '--cached', '--raw')
        with self.assertRaises(ValueError):
            helper.changed_paths(self.root)
        self.assertEqual(before, self.git('diff', '--cached', '--raw'))

    def test_root_accepts_worktree_git_file(self):
        (self.root / 'nested').mkdir()
        self.assertEqual(helper.repository_root(self.root / 'nested'), self.root)
        other = self.root / 'worktree'
        other.mkdir()
        (other / '.git').write_text('gitdir: ../.git/worktrees/example\n')
        self.assertEqual(helper.repository_root(other), other)


class OrderedPublication(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.origin = self.root / "remote.git"
        self.git("init", "-q", "-b", "main")
        self.git("init", "--bare", "-q", "-b", "main", str(self.origin))
        self.git("remote", "add", "origin", str(self.origin))
        self.base = self.commit("baseline")
        self.git("push", "-q", "origin", "main")

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.root), *args], text=True).strip()

    def commit(self, subject, name="笔记.md"):
        file = self.root / name
        file.parent.mkdir(exist_ok=True, parents=True)
        file.write_text(subject + "\n")
        self.git("add", "--", name)
        self.git("-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                 "commit", "-qm", subject)
        return self.git("rev-parse", "HEAD")

    def publish(self, **options):
        with redirect_stdout(io.StringIO()):
            return helper.publish_pending(self.root, **options)

    def test_pushes_each_commit_and_resumes_after_rejection(self):
        first = self.commit("first")
        second = self.commit("second")
        third = self.commit("third")
        original = helper.run
        attempts = []

        def reject_second(root, *args, **kwargs):
            if args[0] == "push" and "--dry-run" not in args:
                attempts.append(args[-1])
                if len(attempts) == 2:
                    return subprocess.CompletedProcess(args, 1)
            return original(root, *args, **kwargs)

        with patch.object(helper, "run", side_effect=reject_second):
            self.assertEqual(self.publish(dry_run=True), 0)
            self.assertEqual(helper.remote_main(self.root), self.base)
            self.assertEqual(self.publish(), 53)
            self.assertEqual(helper.remote_main(self.root), first)
            self.assertEqual(self.publish(), 0)
            self.assertEqual(self.publish(), 0)
        self.assertEqual(attempts, [f"{sha}:refs/heads/main" for sha in (first, second, second, third)])
        self.assertEqual(helper.remote_main(self.root), third)

    def test_no_jump_over_unfinished_or_private_commit(self):
        completed = self.commit("done")
        self.commit("WIP ingest: unfinished")
        self.commit("later")
        self.assertEqual(self.publish(), 54)
        self.assertEqual(helper.remote_main(self.root), completed)

    def test_rejects_new_commit_after_verification(self):
        verified = self.commit("first")
        self.commit("other task")
        with self.assertRaisesRegex(ValueError, "HEAD changed"):
            self.publish(expected_head=verified)
        self.assertEqual(helper.remote_main(self.root), self.base)

    def test_protected_path_in_earlier_commit(self):
        self.commit("private", "raw/papers/x.pdf")
        self.commit("later")
        with self.assertRaisesRegex(ValueError, "protected raw"):
            self.publish()
        self.assertEqual(helper.remote_main(self.root), self.base)

    def test_diverged_remote_and_merge(self):
        self.git("switch", "-q", "-c", "other")
        other = self.commit("other", "other.md")
        self.git("push", "-q", "origin", "HEAD:main")
        self.git("switch", "-q", "main")
        self.commit("local")
        self.assertEqual(self.publish(), 51)
        self.git("-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                 "merge", "-q", "--no-edit", "other")
        self.assertEqual(self.publish(), 51)
        self.assertEqual(helper.remote_main(self.root), other)


if __name__ == '__main__':
    unittest.main()
