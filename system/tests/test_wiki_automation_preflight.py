from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "system" / "scripts" / "wiki_automation_preflight.py"


class WikiAutomationPreflightTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp(prefix="wiki-preflight-", dir=ROOT / "tmp"))
        subprocess.run(["git", "init", "-q", str(self.tmp)], check=True, capture_output=True)
        (self.tmp / ".codex").mkdir()
        for directory in ("raw", "knowledge", "outputs", "system", "tools", "tmp"):
            (self.tmp / directory).mkdir()
        (self.tmp / "knowledge" / "projects").mkdir()
        (self.tmp / "knowledge" / "projects" / "a130-thesis-evidence-matrix.md").write_text(
            "---\ntype: project\n---\n# matrix\n", encoding="utf-8"
        )
        (self.tmp / ".codex" / "config.toml").write_text(
            '# Docker supplies sandboxing\n', encoding="utf-8"
        )
        bib = self.tmp / "raw" / "zotero"
        bib.mkdir(parents=True)
        self.bib = bib / "wiki-inbox.bib"
        self.bib.write_text("@article{probe}\n", encoding="utf-8")

    def tearDown(self) -> None:
        import shutil
        shutil.rmtree(self.tmp, ignore_errors=True)

    def invoke(self, *extra: str):
        env = os.environ.copy()
        env.pop("CODEX_PERMISSION_PROFILE", None)
        p = subprocess.run([sys.executable, str(SCRIPT), "--root", str(self.tmp), *extra],
                           text=True, capture_output=True, env=env, check=False)
        return p, json.loads(p.stdout)

    def test_success_and_probes_are_cleaned(self) -> None:
        p, payload = self.invoke()
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertTrue(payload["ok"])
        self.assertIsNone(payload["config_default"])
        self.assertTrue(all(x["deleted"] for x in payload["write_probes"]))
        self.assertFalse(list(self.tmp.glob(".codex-write-probe-*.tmp")))
        self.assertFalse(list((self.tmp / ".git").glob(".codex-write-probe-*.tmp")))

    def test_baseline_mismatch_fails(self) -> None:
        p, payload = self.invoke("--baseline-bib-hash", "0" * 64)
        self.assertEqual(p.returncode, 1)
        self.assertFalse(payload["ok"])
        self.assertEqual(payload["protected_bib"]["status"], "mismatch")

    def test_missing_bib_is_allowed_for_public_clone(self) -> None:
        self.bib.unlink()
        p, payload = self.invoke()
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(payload["protected_bib"]["status"], "absent")

    def test_unarchived_new_source_fails_before_write_probes(self) -> None:
        source = self.tmp / "knowledge/sources/new.md"
        source.parent.mkdir()
        source.write_text("---\ntype: source\n---\n", encoding="utf-8")
        result, payload = self.invoke()
        self.assertEqual(result.returncode, 1)
        self.assertFalse(payload["archive_gate"]["ok"])
        self.assertEqual(payload["write_probes"], [])

    def test_history_and_other_work_are_outside_the_task(self):
        source = self.tmp / "knowledge/sources/old.md"
        source.parent.mkdir()
        source.write_text("---\ntype: source\narchive_required: true\nraw_file: raw/missing.pdf\n---\n")
        def git(*args):
            subprocess.run(["git", "-C", str(self.tmp), *args], check=True, capture_output=True)
        git("add", "knowledge")
        git("-c", "user.name=Test", "-c", "user.email=test@example.org", "commit", "-qm", "base")
        self.assertTrue(self.invoke()[1]["ok"])
        self.assertFalse(self.invoke("--full")[1]["archive_gate"]["ok"])
        source.write_text(source.read_text() + "other task\n")
        page = "knowledge/projects/a130-thesis-evidence-matrix.md"
        (self.tmp / page).write_text("# changed\n")
        git("add", page)
        for args in [("--", page), ("--staged",)]:
            result, payload = self.invoke(*args)
            self.assertEqual(result.returncode, 0, payload)
            self.assertEqual(payload["selected_files"], 1)
            self.assertEqual(payload["archive_gate"]["checked_sources"], [])
        self.assertFalse(self.invoke("--changed")[1]["ok"])
        (self.tmp / page).write_text("# further edit\n")
        self.assertIn("staged files differ", self.invoke("--staged")[1]["error"]["message"])

    def test_only_a_related_broken_receipt_blocks_publication(self):
        registry = self.tmp / "system/report-contracts/registry.json"
        registry.parent.mkdir()
        contract = "system/report-contracts/sample.json"
        receipt = "tmp/sample.json"
        page = "knowledge/projects/a130-thesis-evidence-matrix.md"
        entry = {"id": "sample", "contract": contract, "receipt": receipt}
        registry.write_text(json.dumps({"schema": "wiki-report-registry-v1", "reports": [entry]}))
        (self.tmp / contract).write_text(json.dumps({"artifacts": [{"path": page}], "checks": []}))
        (self.tmp / receipt).write_text("{}")
        self.assertEqual(self.invoke("--", "system/other.py")[1]["report_gate"]["reports"], [])
        for name in (page, receipt, contract, "system/report-contracts/registry.json"):
            self.assertFalse(self.invoke("--", name)[1]["report_gate"]["ok"], name)
        (self.tmp / contract).unlink()
        (self.tmp / receipt).write_text(json.dumps({"artifacts": {"source": {"path": page}}}))
        self.assertFalse(self.invoke("--", page)[1]["report_gate"]["ok"])


if __name__ == "__main__":
    unittest.main()
