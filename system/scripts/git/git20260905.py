#!/usr/bin/env python3
"""Explicit manifest-based commit and non-force publication helper."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path, PurePosixPath


def run(root: Path, *args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
    p = subprocess.run(["git", "-C", str(root), *args], text=True,
                       capture_output=True, check=False)
    if check and p.returncode:
        raise RuntimeError(f"git {' '.join(args)} failed ({p.returncode})\n{p.stdout}{p.stderr}")
    return p


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def repository_root(start: Path) -> Path:
    for candidate in (start.resolve(), *start.resolve().parents):
        if (candidate / '.git').exists():
            return candidate
    raise ValueError('No repository root found; refusing cwd fallback')


def validate_stage_path(root: Path, rel: str) -> None:
    # A manifest authorizes individual literal files, never directories/pathspecs.
    parts = PurePosixPath(rel).parts
    if (not parts or not rel or rel != PurePosixPath(rel).as_posix() or '\\' in rel
            or PurePosixPath(rel).is_absolute() or '..' in parts
            or parts[0] in ('raw', '.git', '.codex', '.agents', '.opencode')
            or rel == 'PLAN.md'):
        raise ValueError(f'Protected or invalid literal path: {rel!r}')
    cursor = root
    for part in parts:
        cursor = cursor / part
        if cursor.is_symlink():
            raise ValueError(f'Symlink is not stageable: {rel!r}')
    candidate = root / rel
    if root not in candidate.resolve().parents or not candidate.is_file():
        raise ValueError(f'Manifest requires an existing individual file: {rel!r}')


def changed_paths(root: Path, allowed=()) -> set[str]:
    # NUL-delimited bytes preserve Unicode, newlines, quotes and whitespace.
    result = subprocess.run(['git', '-C', str(root), '--literal-pathspecs', 'status',
                             '--porcelain=v1', '-z', '--untracked-files=all', '--', *allowed],
                            capture_output=True, check=True)
    paths = set()
    for record in result.stdout.split(b'\0'):
        if not record:
            continue
        status = record[:2]
        if b'R' in status or b'C' in status or b'U' in status:
            raise ValueError('Rename/copy/conflict requires separate explicit review')
        if len(record) < 4 or record[2:3] != b' ':
            raise ValueError('Invalid porcelain status record')
        paths.add(os.fsdecode(record[3:]))
    return paths


def staged_paths(root: Path) -> list[str]:
    result = subprocess.run(['git', '-C', str(root), 'diff', '--cached',
                             '--name-only', '-z'], capture_output=True, check=True)
    return [os.fsdecode(p) for p in result.stdout.split(b'\0') if p]


def commit_paths(root: Path, commit: str) -> list[str]:
    data = subprocess.check_output(["git", "-C", str(root), "diff-tree", "--root", "--no-commit-id",
                                    "--no-renames", "--name-only", "-r", "-z", commit])
    return [os.fsdecode(p) for p in data.split(b"\0") if p]


def remote_main(root: Path) -> str:
    result = run(root, "ls-remote", "--exit-code", "--refs", "origin", "refs/heads/main", check=False)
    if result.returncode:
        raise RuntimeError("cannot verify origin/main")
    return result.stdout.split()[0]


def publish_pending(root: Path, *, dry_run=False, expected_head=None) -> int:
    """Publish a linear sequence one immutable commit at a time. A retry starts at the live tip."""
    head = run(root, "rev-parse", "HEAD").stdout.strip()
    if expected_head and head != expected_head:
        raise ValueError("HEAD changed after the task commit")
    if run(root, "branch", "--show-current").stdout.strip() != "main":
        raise ValueError("ordered publication requires the local main branch")
    destinations = run(root, "remote", "get-url", "--push", "--all", "origin").stdout.splitlines()
    if destinations != [run(root, "remote", "get-url", "origin").stdout.strip()]:
        raise ValueError("origin must have one matching fetch and push destination")
    if run(root, "fetch", "--no-tags", "origin", "main", check=False).returncode:
        print("GIT20260905_STATUS=final-not-pushed\nFresh fetch failed.")
        return 50
    base = run(root, "rev-parse", "FETCH_HEAD").stdout.strip()
    if (run(root, "rev-parse", "origin/main").stdout.strip() != base
            or run(root, "merge-base", "--is-ancestor", base, head, check=False).returncode):
        print("GIT20260905_STATUS=remote-drift")
        return 51
    commits = run(root, "rev-list", "--reverse", "--topo-order", "--parents", f"{base}..{head}")
    pending = []
    parent = base
    for row in commits.stdout.splitlines():
        commit, *parents = row.split()
        if parents != [parent]:
            print(f"GIT20260905_STATUS=nonlinear-history Commit={commit}")
            return 51
        parent = commit
        pending.append(commit)
    if not pending:
        print("GIT20260905_STATUS=up-to-date")
        return 0
    for commit in pending:
        subject = run(root, "show", "-s", "--format=%s", commit).stdout.strip()
        files = commit_paths(root, commit)
        print(f"Commit={commit} Files={len(files)} Subject={subject}", flush=True)
        if re.match(r"^(WIP\b|fixup!|squash!)", subject, re.I):
            print("GIT20260905_STATUS=unfinished-commit")
            return 54
        for name in files:
            path = PurePosixPath(name)
            if (path.parts[0] in (".git", "tmp", ".qmd") or name == "PLAN.md"
                    or any(part == ".env" or part.startswith(".env.") for part in path.parts)):
                raise ValueError(f"protected path in outgoing commit {commit}: {name}")
            if name.startswith("raw/") and not name.startswith((
                "raw/writing/gpt/", "raw/proposal/", "raw/code/PDM/GUI/", "raw/code/PDM/analysis/"
            )) and name not in ("raw/zotero/wiki-auto-generated.bib", "raw/zotero/README.md", "raw/.gitkeep"):
                raise ValueError(f"protected raw path in outgoing commit {commit}: {name}")
        if run(root, "diff", "--check", commit + "^", commit, check=False).returncode:
            raise ValueError(f"outgoing diff check failed: {commit}")
        refspec = f"{commit}:refs/heads/main"
        if run(root, "push", "--no-follow-tags", "--dry-run", "origin", refspec, check=False).returncode:
            print("GIT20260905_STATUS=final-not-pushed\nPush dry-run failed.")
            return 52
        if (run(root, "rev-parse", "HEAD").stdout.strip() != head
                or run(root, "branch", "--show-current").stdout.strip() != "main"
                or remote_main(root) != base):
            print("GIT20260905_STATUS=remote-drift")
            return 51
        if dry_run:
            continue
        push = run(root, "push", "--no-follow-tags", "origin", refspec, check=False)
        try:
            actual = remote_main(root)
        except RuntimeError:
            print(f"GIT20260905_STATUS=push-uncertain Commit={commit}")
            return 53
        if actual != commit:
            print("GIT20260905_STATUS=" + ("final-not-pushed" if actual == base else "remote-drift"))
            return 53
        base = actual
        print(f"GIT20260905_STATUS=published Commit={actual} RefSpec={refspec}", flush=True)
        if push.returncode:
            print("Remote confirms the requested commit despite a transport error.")
    if dry_run:
        print("GIT20260905_STATUS=dry-run-ok")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--expected-head", help="require the exact verified main tip for --push-pending")
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--manifest", help="explicit commit manifest")
    action.add_argument("--push-pending", action="store_true", help="publish completed main commits in order")
    args = parser.parse_args()
    root = repository_root(Path(__file__).resolve().parent)
    try:
        if args.push_pending:
            return publish_pending(root, dry_run=args.dry_run, expected_head=args.expected_head)
        if args.expected_head:
            parser.error("--expected-head requires --push-pending")
        if not args.manifest:
            args.manifest = "outputs/degree-dissertation-ingest-20260905.manifest.json"
        manifest_path = (root / args.manifest).resolve()
        if root not in manifest_path.parents or not manifest_path.is_file():
            print(f"GIT20260905_STATUS=manifest-missing\nManifest not found: {args.manifest}")
            return 20
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if int(manifest.get("schema_version", 0)) != 1:
            print("GIT20260905_STATUS=manifest-invalid\nManifest schema_version must be 1.")
            return 22
        branch = run(root, "branch", "--show-current").stdout.strip()
        expected_branch = manifest.get("expected_branch", "main")
        if branch != expected_branch:
            print(f"GIT20260905_STATUS=wrong-branch\nExpected branch {expected_branch!r}, found {branch!r}.")
            return 23
        allowed = sorted(set(str(p) for p in manifest.get("allowed_paths", [])))
        if not allowed:
            print("GIT20260905_STATUS=manifest-invalid\nManifest allowed_paths is empty.")
            return 24
        for rel in allowed:
            try:
                validate_stage_path(root, rel)
            except ValueError as exc:
                print(f"GIT20260905_STATUS=manifest-invalid\n{exc}")
                return 25
        cached = staged_paths(root)
        if cached:
            print("GIT20260905_STATUS=preexisting-index-changes\n" + ", ".join(cached))
            return 26
        for protected in manifest.get("protected_paths", []):
            path = (root / str(protected["path"])).resolve()
            if digest(path) != str(protected["sha256"]).upper():
                print(f"GIT20260905_STATUS=protected-file-changed\nProtected file hash changed: {protected['path']}")
                return 28
        all_changed = changed_paths(root, allowed)
        changed = [rel for rel in allowed if rel in all_changed]
        if not changed:
            print("GIT20260905_STATUS=nothing-to-commit")
            return 0
        before = run(root, "rev-parse", "HEAD").stdout.strip()
        versions = {rel: digest(root / rel) for rel in changed}
        preflight = subprocess.run([sys.executable, str(root / "system/scripts/wiki_automation_preflight.py"),
                                    "--root", str(root), "--lint", "--", *changed],
                                   text=True, capture_output=True, check=False)
        if preflight.returncode:
            print(f"GIT20260905_STATUS=preflight-failed\n{preflight.stdout}{preflight.stderr}")
            return 42
        print("Manifest-listed changed paths:\n" + "\n".join(f"  {p}" for p in changed))
        if args.dry_run:
            print("GIT20260905_STATUS=dry-run-ok\nNo files were staged, committed, fetched, or pushed.")
            return 0
        if run(root, "rev-parse", "HEAD").stdout.strip() != before or staged_paths(root):
            raise ValueError("HEAD or index changed during task preflight")
        run(root, "--literal-pathspecs", "add", "--", *changed)
        staged = staged_paths(root)
        if set(staged) != set(changed):
            print("GIT20260905_STATUS=stage-boundary-failed\n" + ", ".join(staged))
            return 45
        if run(root, "diff", "--cached", "--check", check=False).returncode:
            return 46
        if any(digest(root / rel) != versions[rel] for rel in changed):
            raise ValueError("task files changed during preflight")
        tree = run(root, "write-tree").stdout.strip()
        message = manifest.get("commit_message", "Ingest dissertation corpus")
        run(root, "commit", "-m", str(message))
        head = run(root, "rev-parse", "HEAD").stdout.strip()
        if (run(root, "rev-parse", "HEAD^").stdout.strip() != before
                or run(root, "rev-parse", "HEAD^{tree}").stdout.strip() != tree
                or set(commit_paths(root, head)) != set(changed) or staged_paths(root)):
            print("GIT20260905_STATUS=post-commit-scope-mismatch")
            return 48
        return publish_pending(root, expected_head=head)
    except Exception as exc:
        print(f"GIT20260905_STATUS=error\n{exc}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
