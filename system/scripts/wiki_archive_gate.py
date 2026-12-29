#!/usr/bin/env python3
"""Deterministic raw-archive and source-to-raw reconciliation checks."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path
from threading import Lock
from typing import Iterable

try:
    from .wiki_lint import parse_frontmatter_text
    from .wiki_scope import git_changes
except ImportError:
    from wiki_lint import parse_frontmatter_text
    from wiki_scope import git_changes


RAW_ROOT = Path("raw")
SOURCE_ROOT = Path("knowledge/sources")
ARCHIVE_TYPES = ("papers", "theses", "notes", "figures", "data", "reports")
CHANGED_ARCHIVE_PATHSPECS = (SOURCE_ROOT.as_posix(), ":(top,glob)**/manifest.json")
SHA256_RE = re.compile(r"[a-fA-F0-9]{64}")
PROVENANCE_ONLY_FIELDS = {"library_file", "actual_body_file", "public_staging_file", "staging_file"}


def repo_root(requested: str | None = None) -> Path:
    if requested:
        return Path(requested).resolve()
    result = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"],
        text=True,
        capture_output=True,
        check=True,
    )
    return Path(result.stdout.strip()).resolve()


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def batch_digest():
    """Share verified file versions within one invocation only."""
    cache = {}
    locks = {}

    def signature(path):
        info = path.stat()
        return (info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns)

    def read(path):
        # Two source records can reach the same artifact concurrently.
        with locks.setdefault(path, Lock()):
            version = signature(path)
            previous = cache.get(path)
            if previous and previous[0] == version:
                return previous[1]
            value = sha256(path)
            if signature(path) != version:
                raise ValueError(f"archive file changed while hashing: {path}")
            cache[path] = (version, value)
            return value

    return read


def frontmatter(path: Path) -> dict[str, object]:
    text = path.read_text(encoding="utf-8-sig")
    metadata, _, errors = parse_frontmatter_text(text)
    if errors:
        raise ValueError(f"invalid source frontmatter: {path}: {'; '.join(errors)}")
    return metadata


def safe_relative(root: Path, value: str) -> Path:
    candidate = Path(value)
    if candidate.is_absolute():
        candidate = candidate.resolve()
    else:
        candidate = (root / candidate).resolve()
    try:
        return candidate.relative_to(root)
    except ValueError as exc:
        raise ValueError(f"path outside repository: {value}") from exc


def manifest_entries(root: Path, manifest: Path) -> list[dict[str, object]]:
    try:
        payload = json.loads(manifest.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"invalid manifest {manifest}: {exc}") from exc
    entries = payload.get("files") if isinstance(payload, dict) else None
    # A previous v1 writer named the same per-file array "entries".
    if (isinstance(payload, dict) and "files" not in payload
            and payload.get("archive_type") == "research-archive-v1"):
        entries = payload.get("entries")
    if not isinstance(entries, list) or not entries:
        raise ValueError(f"manifest has no nonempty files list: {manifest}")
    retrieved_at = payload.get("retrieved_at")
    if not isinstance(retrieved_at, str):
        raise ValueError(f"manifest lacks retrieved_at: {manifest}")
    try:
        recorded_time = datetime.fromisoformat(retrieved_at.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError(f"manifest has invalid retrieved_at: {manifest}") from exc
    if recorded_time.tzinfo is None:
        raise ValueError(f"manifest retrieved_at lacks timezone: {manifest}")
    normalized: list[dict[str, object]] = []
    seen: set[Path] = set()
    manifest_path = manifest.resolve()
    for index, entry in enumerate(entries):
        if not isinstance(entry, dict):
            raise ValueError(f"manifest entry {index} is not an object: {manifest}")
        path_value = entry.get("path")
        expected = entry.get("sha256")
        if not isinstance(path_value, str) or not path_value.strip() or not isinstance(expected, str):
            raise ValueError(f"manifest entry {index} lacks path/sha256: {manifest}")
        if not SHA256_RE.fullmatch(expected):
            raise ValueError(f"manifest entry {index} has invalid sha256: {manifest}")
        relative = safe_relative(root, path_value)
        if relative in seen or root / relative == manifest_path:
            raise ValueError(f"duplicate or self-referencing manifest entry: {path_value}")
        seen.add(relative)
        origin = entry.get("url") or entry.get("source")
        if not isinstance(origin, str) or not origin.strip():
            raise ValueError(f"manifest entry {index} lacks url or source provenance: {manifest}")
        normalized.append({
            "path": path_value,
            "sha256": expected.lower(),
            "size": entry.get("size"),
            "manifest": str(manifest),
        })
    return normalized


def _registered_input(root: Path, relative: Path) -> dict:
    registry = root / "system/archives/input-versions.json"
    if not registry.is_file():
        return {}
    versions = json.loads(registry.read_text(encoding="utf-8"))
    record = versions.get(relative.as_posix()) if isinstance(versions, dict) else None
    return record if isinstance(record, dict) else {}


def _registered_path(root: Path, name: object) -> Path | None:
    if not isinstance(name, str) or not name.startswith("raw/"):
        return None
    snapshot = safe_relative(root, name)
    if snapshot.as_posix() != name or not (root / snapshot).is_file():
        return None
    return snapshot


def historical_input(root: Path, relative: Path, expected: str, current: str) -> Path | None:
    """Resolve a recorded revision only when both the path and successor digest match."""
    record = _registered_input(root, relative)
    if record.get("current_sha256") != current:
        return None
    snapshots = record.get("snapshots")
    return _registered_path(root, snapshots.get(expected)) if isinstance(snapshots, dict) else None


def _manifest_version(root, relative, expected, size, digest):
    """Return the path, computed digest and byte count of the declared version."""
    path = root / relative
    if not path.is_file():
        record = _registered_input(root, relative)
        if path.exists() or record.get("current_sha256") != expected:
            return None
        relocated = _registered_path(root, record.get("relocated_to"))
        if relocated is None:
            return None
        path = root / relocated
        return relocated, digest(path), path.stat().st_size

    actual = digest(path)
    if actual != expected:
        snapshot = historical_input(root, relative, expected, actual)
        if snapshot is not None:
            path = root / snapshot
            return snapshot, digest(path), path.stat().st_size
        # An append-only Markdown revision can retain the entire original byte
        # sequence. Verify both versions, never infer a prefix from size alone.
        record = _registered_input(root, relative)
        prefixes = record.get("prefix_bytes")
        prefix = prefixes.get(expected) if isinstance(prefixes, dict) else None
        if (relative.suffix == ".md" and record.get("current_sha256") == actual
                and type(prefix) is int and prefix == size and 0 < prefix < path.stat().st_size):
            content = path.read_bytes()
            if hashlib.sha256(content).hexdigest() != actual:
                raise ValueError("input changed during prefix verification")
            original = content[:prefix]
            return relative, hashlib.sha256(original).hexdigest(), len(original)
    return relative, actual, path.stat().st_size


def check_manifest(root: Path, manifest: Path, *, digest=sha256) -> list[dict[str, object]]:
    failures: list[dict[str, object]] = []
    try:
        entries = manifest_entries(root, manifest)
    except ValueError as exc:
        return [{"kind": "manifest", "manifest": str(manifest), "error": str(exc)}]
    for entry in entries:
        try:
            relative = safe_relative(root, str(entry["path"]))
        except ValueError as exc:
            failures.append({"kind": "path", "manifest": str(manifest), "error": str(exc)})
            continue
        if not relative.parts or relative.parts[0] != RAW_ROOT.name:
            failures.append(
                {
                    "kind": "path",
                    "manifest": str(manifest),
                    "path": str(relative),
                    "error": "archived manifest entry must be under raw/",
                }
            )
            continue
        expected_size = entry.get("size")
        try:
            version = _manifest_version(root, relative, entry["sha256"], expected_size, digest)
        except (OSError, ValueError) as exc:
            failures.append({"kind": "snapshot", "manifest": str(manifest),
                             "path": str(relative), "error": str(exc)})
            continue
        if version is None:
            failures.append(
                {
                    "kind": "missing",
                    "manifest": str(manifest),
                    "path": str(relative),
                    "error": "archived file is missing",
                }
            )
            continue
        relative, actual, actual_size = version
        if expected_size is not None and (
            type(expected_size) is not int or expected_size != actual_size
        ):
            failures.append({
                "kind": "size",
                "manifest": str(manifest),
                "path": str(relative),
                "error": "manifest size differs from archived file",
            })
        if actual != entry["sha256"]:
            failures.append(
                {
                    "kind": "hash",
                    "manifest": str(manifest),
                    "path": str(relative),
                    "expected": entry["sha256"],
                    "actual": actual,
                }
            )
    return failures


def source_pages(root: Path, paths: Iterable[str] | None = None) -> list[Path]:
    if paths is None:
        return sorted((root / SOURCE_ROOT).rglob("*.md"))
    result: list[Path] = []
    for value in paths:
        relative = safe_relative(root, value)
        path = root / relative
        if path.suffix == ".md" and relative.parts[:2] == SOURCE_ROOT.parts and path.is_file():
            result.append(path)
    return sorted(set(result))


def check_source_page(root: Path, page: Path, checked_manifests: set[Path] | None = None, *,
                      digest=sha256, collect_manifests=None) -> list[dict[str, object]]:
    try:
        metadata = frontmatter(page)
    except (OSError, ValueError) as exc:
        return [{"kind": "source-metadata", "source": str(page), "error": str(exc)}]
    def verify_manifest(path: Path):
        if collect_manifests is not None:
            collect_manifests.add(path)
            return []
        if checked_manifests is not None:
            if path in checked_manifests:
                return []
            checked_manifests.add(path)
        return check_manifest(root, path, digest=digest)

    raw_file = metadata.get("raw_file")
    if not isinstance(raw_file, str) or not raw_file.strip():
        return [{
            "kind": "source-unarchived",
            "source": str(page),
            "error": "source requires raw_file; archive available metadata when full text is inaccessible",
        }]
    try:
        relative = safe_relative(root, raw_file)
    except ValueError as exc:
        return [{"kind": "source-path", "source": str(page), "error": str(exc)}]
    raw_path = root / relative
    failures: list[dict[str, object]] = []
    if not relative.parts or relative.parts[0] != RAW_ROOT.name:
        return [
            {
                "kind": "source-path",
                "source": str(page),
                "raw_file": str(relative),
                "error": "source raw_file must be under raw/",
            }
        ]
    if not raw_path.is_file():
        failures.append(
            {
                "kind": "source-missing",
                "source": str(page),
                "raw_file": str(relative),
                "error": "source raw_file does not exist",
            }
        )
        return failures
    expected = metadata.get("raw_sha256")
    if not isinstance(expected, str) or not SHA256_RE.fullmatch(expected):
        failures.append({
            "kind": "source-hash-missing",
            "source": str(page),
            "raw_file": str(relative),
            "error": "source requires a 64-character raw_sha256 for its file or manifest",
        })
    elif expected:
        actual = digest(raw_path)
        if not isinstance(expected, str) or actual.lower() != expected.lower():
            failures.append(
                {
                    "kind": "source-hash",
                    "source": str(page),
                    "raw_file": str(relative),
                    "expected": expected,
                    "actual": actual,
                }
            )
    if raw_path.name == "manifest.json":
        failures.extend(verify_manifest(raw_path))
    for key, value in metadata.items():
        if key == "raw_file" or key in PROVENANCE_ONLY_FIELDS or not key.endswith("_file") or not value:
            continue
        if not isinstance(value, str):
            failures.append({"kind": "companion-path", "source": str(page), "field": key,
                             "error": "companion archive path must be a string"})
            continue
        try:
            companion = safe_relative(root, value)
            if not companion.parts or companion.parts[0] != "raw":
                raise ValueError("companion artifact must be under raw/")
            companion_path = root / companion
            if not companion_path.is_file():
                raise ValueError("companion artifact is missing")
            companion_hash = metadata.get(key[:-5] + "_sha256")
            if not isinstance(companion_hash, str) or not SHA256_RE.fullmatch(companion_hash):
                raise ValueError("companion artifact requires a SHA-256")
            if digest(companion_path) != companion_hash.lower():
                raise ValueError("companion artifact hash mismatch")
            if companion_path.name == "manifest.json":
                failures.extend(verify_manifest(companion_path))
        except (OSError, ValueError) as exc:
            failures.append({"kind": "companion-archive", "source": str(page), "field": key,
                             "path": value, "error": str(exc)})
    return failures


def all_manifests(root: Path) -> list[Path]:
    daily = (
        path
        for kind in ARCHIVE_TYPES
        for path in root.glob(f"raw/{kind}/gpt/learning-daily/**/manifest.json")
    )
    # Open research also archives works before a knowledge page refers to them.
    queries = (
        path
        for kind in (*ARCHIVE_TYPES, "books")
        for path in root.glob(f"raw/{kind}/gpt/query/**/manifest.json")
    )
    return sorted([*daily, *queries])


def _archived_receipt(root: Path, path: Path) -> bool:
    """Only a separately discovered archive can bind an old acquisition log."""
    successor = path.parent / "archive-v1/manifest.json"
    if not successor.is_file() or successor.resolve() != successor.absolute():
        return False
    try:
        entries = manifest_entries(root, successor)
    except ValueError:
        return False
    name = path.relative_to(root).as_posix()
    return any(entry["path"] == name and entry["sha256"] == sha256(path) for entry in entries)


def manifest_kind(path: Path, *, root: Path | None = None) -> str:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return "invalid"
    if not isinstance(payload, dict):
        return "invalid"
    if (root is not None and "files" not in payload and "entries" not in payload
            and any(isinstance(payload.get(key), list) for key in ("records", "items"))
            and _archived_receipt(root, path)):
        return "legacy-receipt"
    if "files" in payload or payload.get("archive_type") == "research-archive-v1":
        return "archive"
    if ("version" in payload and isinstance(payload.get("results"), list)) or "sources" in payload:
        return "legacy-receipt"
    if {"file", "sha256", "retrieved_at"}.issubset(payload):
        return "legacy-receipt"
    return "invalid"


def manifests(root: Path, *, receipts: list[str] | None = None) -> list[Path]:
    archives = []
    for path in all_manifests(root):
        if manifest_kind(path, root=root) != "legacy-receipt":
            archives.append(path)
        elif receipts is not None:
            receipts.append(str(path))
    return archives


def changed_paths(root: Path) -> list[str]:
    return git_changes(root, CHANGED_ARCHIVE_PATHSPECS)


def archive_paths(paths: Iterable[str]) -> list[str]:
    return [name for name in paths if (
        name.startswith("knowledge/sources/") and name.endswith(".md")
        or name.startswith("raw/") and Path(name).name == "manifest.json"
    )]


def changed_archive_scope(root: Path) -> list[str]:
    return archive_paths(changed_paths(root))


def _inspect_manifest(root, path, digest):
    try:
        if safe_relative(root, str(path)).parts[:1] != ("raw",):
            raise ValueError("archive manifest must be under raw/")
        return check_manifest(root, path, digest=digest)
    except ValueError as exc:
        return [{"kind": "manifest-path", "path": str(path), "error": str(exc)}]


def _full_archive(root, pages, digest):
    """Verify source bindings first, then expand each distinct manifest exactly once."""
    def inspect_page(page):
        found = set()
        issues = check_source_page(root, page, digest=digest, collect_manifests=found)
        return issues, found

    failures = []
    pending = set()
    receipts = []
    # Only the coordinator merges results, in stable path order.
    with ThreadPoolExecutor(max_workers=16) as pool:
        for issues, found in pool.map(inspect_page, pages):
            failures.extend(issues)
            pending.update(found)
        pending.update(path.resolve() for path in manifests(root, receipts=receipts))
        for issues in pool.map(lambda path: _inspect_manifest(root, path, digest), sorted(pending)):
            failures.extend(issues)
    return failures, pending, receipts


def run_check(root: Path, paths: list[str] | None, full: bool, *, digest=None) -> dict[str, object]:
    root = root.resolve()
    if not full and paths is None:
        raise ValueError("explicit paths are required for a bounded archive check")
    failures: list[dict[str, object]] = []
    for value in paths or []:
        try:
            relative = safe_relative(root, value)
        except ValueError as exc:
            failures.append({"kind": "requested-path", "path": value, "error": str(exc)})
            continue
        if not (root / relative).is_file():
            failures.append({"kind": "requested-missing", "path": value, "error": "requested file does not exist"})
    if failures:
        return {"ok": False, "scope": "paths", "checked_sources": [], "checked_manifests": [],
                "failure_count": len(failures), "failures": failures}
    pages = source_pages(root, None if full else paths)
    digest = digest or batch_digest()
    if full:
        failures, verified, receipts = _full_archive(root, pages, digest)
    else:
        verified = set()
        for page in pages:
            failures.extend(check_source_page(root, page, verified, digest=digest))

        requested = {(root / value).resolve() for value in paths if Path(value).name == "manifest.json"}
        for manifest in sorted(requested - verified):
            failures.extend(_inspect_manifest(root, manifest, digest))
        verified.update(requested)

    result = {
        "ok": not failures,
        "scope": "full" if full else "paths",
        "checked_sources": [str(page) for page in pages],
        "checked_manifests": [str(path) for path in sorted(verified)],
        "failure_count": len(failures),
        "failures": failures,
    }
    if full:
        result["legacy_receipts_not_archive_validated"] = receipts
    return result


def main(argv: list[str] | None = None) -> int:
    if argv is None:
        argv = sys.argv[1:]
    argv = [item for item in argv if item != "--"]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["check"])
    parser.add_argument("--root", default=None)
    scope = parser.add_mutually_exclusive_group()
    scope.add_argument("--full", action="store_true", help="check all sources and learning and query archives")
    scope.add_argument("--staged", action="store_true", help="check staged sources and manifests only")
    scope.add_argument("--changed", action="store_true", help="check changed sources and raw manifests only")
    parser.add_argument("paths", nargs="*")
    args = parser.parse_intermixed_args(argv)
    root = repo_root(args.root)
    if args.paths and (args.full or args.staged):
        parser.error("choose --full, --staged or explicit paths")
    if not args.full and not args.changed and not args.staged and not args.paths:
        parser.error("provide explicit files, --staged, --changed, or --full")
    try:
        selected = args.paths
        if args.staged:
            selected = archive_paths(git_changes(root, CHANGED_ARCHIVE_PATHSPECS, staged=True))
        if args.changed:
            selected = sorted(set(selected + changed_archive_scope(root)))
        result = run_check(root, selected or [], args.full)
        if args.changed:
            result["scope"] = "changed"
        if args.staged:
            result["scope"] = "staged"
    except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
        result = {"ok": False, "failure_count": 1, "failures": [{"kind": "archive-check", "error": str(exc)}]}
    print(json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
