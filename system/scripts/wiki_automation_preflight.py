#!/usr/bin/env python3
"""Lightweight, cross-platform repository capability check.

The terminal Codex profile already grants full access.  This command keeps a
small auditable gate for scripts that want to verify the expected repository,
configuration, and protected BibTeX baseline before publishing.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import uuid
from pathlib import Path

import report_qa
from wiki_scope import git_changes, task_paths
from wiki_boundary_check import scan_boundary
from wiki_archive_gate import all_manifests, archive_paths, batch_digest, manifest_kind, run_check as check_archives
from wiki_lint import run_lint


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest().upper()


def config_default(path: Path) -> str | None:
    if not path.is_file():
        return None
    text = path.read_text(encoding="utf-8")
    match = re.search(r"(?m)^\s*default_permissions\s*=\s*[\"']([^\"']+)[\"']", text)
    return match.group(1) if match else None


def probe(directory: Path, token: str) -> dict[str, object]:
    name = f".codex-write-probe-{uuid.uuid4().hex}.tmp"
    target = directory / name
    try:
        target.write_text(token, encoding="utf-8")
        if target.read_text(encoding="utf-8") != token:
            raise OSError("probe read-back mismatch")
        return {"path": str(directory), "created": True, "read_back": True,
                "deleted": True, "error": None}
    except Exception as exc:
        return {"path": str(directory), "created": target.exists(),
                "read_back": False, "deleted": not target.exists(),
                "error": str(exc)}
    finally:
        try:
            target.unlink(missing_ok=True)
        except Exception:
            pass


def git_directories(root: Path) -> list[Path]:
    """Resolve native Git metadata for ordinary checkouts and linked worktrees."""
    directories: list[Path] = []
    for option in ("--absolute-git-dir", "--git-common-dir"):
        value = subprocess.run(
            ["git", "-C", str(root), "rev-parse", option],
            check=True, capture_output=True, text=True,
        ).stdout.strip()
        directory = Path(value)
        if not directory.is_absolute():
            directory = root / directory
        directory = directory.resolve()
        if not directory.is_dir():
            raise ValueError(f"Git metadata directory is absent: {directory}")
        if directory not in directories:
            directories.append(directory)
    return directories


def report_depends_on(root: Path, entry: dict, changed: set[str]) -> bool:
    contract = entry["contract"]
    receipt = entry["receipt"]
    if changed.intersection((contract, receipt)):
        return True
    try:
        spec = report_qa.load(report_qa.safe_path(root, contract))
        if any(a["path"] in changed for a in spec["artifacts"]):
            return True
        if not any(c.get("scope") == "visual" for c in spec["checks"]):
            return False
        if not any(Path(name).suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"} for name in changed):
            return False
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        # The last signed inventory can still identify inputs of a missing contract.
        pass
    try:
        prior = report_qa.load(report_qa.safe_path(root, receipt, output=True))
        return (any(a["path"] in changed for a in prior["artifacts"].values())
                or bool(changed.intersection(prior.get("attachments", {}))))
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        folder = Path(contract).parent
        return any(Path(name).is_relative_to(folder) for name in changed)


def report_checks(root: Path, paths: list[str] | None) -> dict:
    """Select reports from dependency metadata before touching any registered artifacts."""
    if paths is None:
        return report_qa.registry_gate(root)
    reports = []
    changed = set(paths)
    registry = root / report_qa.REGISTRY
    if report_qa.REGISTRY in changed and not registry.is_file():
        raise ValueError("report registry removed")
    if not changed or not registry.is_file():
        return {"ok": True, "reports": reports}
    data = report_qa.load(registry)
    if data.get("schema") != "wiki-report-registry-v1":
        raise ValueError("invalid report registry")
    previous = {}
    if report_qa.REGISTRY in changed:
        base = subprocess.run(["git", "-C", str(root), "show", "HEAD:" + report_qa.REGISTRY],
                              capture_output=True, check=False)
        if base.returncode == 0:
            previous = report_qa.records(json.loads(base.stdout), "reports")
    for entry in report_qa.records(data, "reports").values():
        if not isinstance(entry.get("active", True), bool):
            raise ValueError("invalid report active flag")
        if not entry.get("active", True):
            continue
        contract = entry["contract"]
        receipt = entry["receipt"]
        registered = report_qa.REGISTRY in changed and previous.get(entry["id"]) != entry
        if registered or report_depends_on(root, entry, changed):
            path = report_qa.safe_path(root, receipt, output=True)
            issues = report_qa.verify_receipt(root, report_qa.load(path) if path.is_file() else None,
                                              expected_manifest=contract)
            reports.append({"id": entry["id"], "issues": issues})
    return {"ok": not any(item["issues"] for item in reports), "reports": reports}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".")
    parser.add_argument("--lint", action="store_true", help="lint the same scope using the same verified hashes")
    parser.add_argument("--expected-profile", default="")
    parser.add_argument("--baseline-bib-hash")
    parser.add_argument("--protected-bib-hash", help="Deprecated compatibility option")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--full", action="store_true", help="audit the entire repository")
    modes.add_argument("--capabilities-only", action="store_true", help="check the environment before a task starts")
    modes.add_argument("--staged", action="store_true", help="check only staged paths")
    modes.add_argument("--changed", action="store_true", help="discover working changes (default)")
    parser.add_argument("paths", nargs="*", help="explicit task files, including ignored manifests")
    args = parser.parse_intermixed_args()
    if args.paths and (args.full or args.staged or args.changed or args.capabilities_only):
        parser.error("use one selection mode or an explicit list of task paths")
    if args.capabilities_only and args.lint:
        parser.error("--lint requires a content scope")

    result: dict[str, object] = {
        "schema_version": 1, "ok": False, "root": args.root,
        "expected_profile": args.expected_profile,
        "actual_profile": os.environ.get("CODEX_PERMISSION_PROFILE"),
        "warnings": [], "write_probes": [], "error": None,
        "path_boundary": None, "archive_gate": None,
    }
    try:
        root = Path(args.root).expanduser().resolve()
        result["root"] = str(root)
        if not (root / ".git").exists():
            raise ValueError(f"not a repository: {root}")
        paths = None
        if args.capabilities_only:
            paths = []
        elif not args.full:
            names = args.paths or git_changes(root, staged=args.staged, deleted=True)
            paths = task_paths(root, names)
        result["scope"] = ("capabilities" if args.capabilities_only else "full" if args.full else "paths" if args.paths
                           else "staged" if args.staged else "changed")
        result["selected_files"] = len(paths) if paths is not None else None
        boundary = scan_boundary(root, paths=paths, check_qmd_enabled=args.full)
        result["path_boundary"] = boundary
        result["warnings"].extend(boundary["warnings"])
        if not boundary["ok"]:
            details = "; ".join(
                f"{item['code']} {item['path']}: {item['message']}"
                for item in boundary["errors"]
            )
            raise ValueError(f"path contract failed: {details}")
        selected = archive_paths(paths or [])
        if not args.paths:
            selected = [name for name in selected if (root / name).exists()]
        digest = batch_digest()
        archive = check_archives(root, selected, full=args.full, digest=digest)
        if args.full:
            archive["legacy_receipts_not_archive_validated"] = [
                str(path) for path in all_manifests(root) if manifest_kind(path) == "legacy-receipt"
            ]
        result["archive_gate"] = archive
        if not archive["ok"]:
            raise ValueError(f"research archive gate failed: {archive['failure_count']} issue(s)")
        if args.lint:
            lint = run_lint(root, root / "system/lint-config.json", paths=paths, full=args.full, digest=digest)
            errors = [vars(issue) for issue in lint.issues if issue.severity == "error"]
            result["lint"] = {"pages": lint.pages, "counts": lint.counts, "errors": errors[:10]}
            if errors:
                raise ValueError(f"wiki lint failed: {len(errors)} error(s)")
        report_gate = report_checks(root, paths)
        result["report_gate"] = report_gate
        if not report_gate["ok"]:
            raise ValueError("registered report delivery gate failed; run report_qa check and inspect its receipt")
        default = config_default(root / ".codex" / "config.toml")
        result["config_default"] = default
        if args.expected_profile and default != args.expected_profile:
            raise ValueError(f"default_permissions is {default!r}, expected {args.expected_profile!r}")
        bib = root / "raw" / "zotero" / "wiki-inbox.bib"
        if bib.is_file():
            actual = sha256(bib)
            baseline = (args.baseline_bib_hash or actual).upper()
            result["protected_bib"] = {"path": str(bib), "baseline_sha256": baseline,
                                        "actual_sha256": actual,
                                        "status": "matched" if baseline == actual else "mismatch"}
            if baseline != actual:
                raise ValueError("protected BibTeX changed since the supplied baseline")
        elif args.baseline_bib_hash:
            raise FileNotFoundError("protected BibTeX baseline supplied but wiki-inbox.bib is absent")
        else:
            result["protected_bib"] = {"path": str(bib), "baseline_sha256": None,
                                        "actual_sha256": None, "status": "absent"}
        if args.protected_bib_hash:
            result["warnings"].append("--protected-bib-hash is deprecated and ignored")
        token = f"wiki-preflight-{uuid.uuid4().hex}"
        result["write_probes"] = [probe(directory, token) for directory in [root, *git_directories(root)]]
        if not all(item["created"] and item["read_back"] and item["deleted"]
                   for item in result["write_probes"]):
            raise PermissionError("repository write probe failed")
        result["ok"] = True
        result["exit_code"] = 0
        print(json.dumps(result, ensure_ascii=False, separators=(",", ":")))
        return 0
    except Exception as exc:
        result["error"] = {"code": "preflight_failed", "message": str(exc)}
        result["exit_code"] = 1
        print(json.dumps(result, ensure_ascii=False, separators=(",", ":")))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
