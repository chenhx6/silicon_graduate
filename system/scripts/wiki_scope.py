"""Literal task paths shared by the Wiki's daily checks."""
from __future__ import annotations

import os
from pathlib import Path
import subprocess


def task_paths(root: Path, paths) -> list[str]:
    """Normalize individual files, including removed paths, without expanding globs."""
    root = root.resolve()
    result = set()
    for value in paths:
        path = Path(value)
        if path.is_absolute():
            path = path.relative_to(root)
        if not path.parts or '..' in path.parts or '.git' in path.parts:
            raise ValueError(f'invalid task path: {value!r}')
        target = root / path
        if target.resolve() != target or target.is_dir():
            raise ValueError(f'expected a literal file without symlinks: {value!r}')
        result.add(path.as_posix())
    return sorted(result)


def git_changes(root: Path, patterns=(), *, staged=False, deleted=False) -> list[str]:
    """Read NUL-separated paths from Git. An empty selection stays empty."""
    diff = ['diff', '--name-only', '--no-renames', '-z']
    if not deleted:
        diff.append('--diff-filter=ACMT')
    commands = [[*diff, '--cached']]
    if not staged:
        commands.extend([diff, ['ls-files', '--others', '--exclude-standard', '-z']])
    paths = set()
    for command in commands:
        result = subprocess.run(['git', '--no-optional-locks', '-C', str(root), *command,
                                 '--', *patterns], capture_output=True, timeout=60)
        if result.returncode:
            raise ValueError('cannot determine changed files: ' + os.fsdecode(result.stderr).strip())
        paths.update(os.fsdecode(name) for name in result.stdout.split(b'\0') if name)
    if staged and paths:
        # The validators read files, so never approve the wrong version of a partial edit.
        check = subprocess.run(['git', '-C', str(root), '--literal-pathspecs', 'diff',
                                '--quiet', '--', *sorted(paths)], timeout=60)
        if check.returncode:
            raise ValueError('staged files differ from their worktree versions')
    return sorted(paths)
