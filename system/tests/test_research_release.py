"""Release drift and portability checks for the open-research entry points."""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import yaml

from system.scripts import wiki_lint

ROOT = Path(__file__).resolve().parents[2]
ARCHITECTURE = ROOT / "system/architecture-updates"


class ResearchReleaseTests(unittest.TestCase):
    def test_current_release_matches_index_and_entry_points(self):
        citation = yaml.safe_load((ROOT / "CITATION.cff").read_text(encoding="utf-8"))
        version = citation["version"]
        label = f"V{version}"
        tag = f"continuous-research-learning-v{version}"
        index = (ARCHITECTURE / "README.md").read_text(encoding="utf-8")
        rows = [line for line in index.splitlines() if line.startswith("| 20")]
        self.assertIn(label, rows[0])
        self.assertIn(f"`{tag}`", rows[0])
        record = ARCHITECTURE / re.search(r"\]\(([^)#]+\.md)", rows[0])[1]
        meta, body, errors = wiki_lint.parse_frontmatter_text(record.read_text(encoding="utf-8"))
        self.assertFalse(errors)
        self.assertEqual(meta["version"], version)
        self.assertEqual(meta["date"], str(citation["date-released"]))
        self.assertEqual(meta["tag"], tag)
        self.assertEqual(meta["status"], "released")
        self.assertIn("$research-go", body)
        for target in re.findall(r"\]\(([^)#]+\.md)", index + "\n" + body):
            with self.subTest(target=target):
                self.assertTrue((ARCHITECTURE / target).is_file())
        for name in (
            "README.md", "USER_GUIDE.md", "USER_GUIDE_DETAIL.md", "AGENTS.md",
            "system/memory.md", "system/agent-capability-adoption.md", "system/scripts/README.md",
            "system/schema.md", "system/nuclear-structure-expert-protocol.md",
            "system/workflows/autonomous-research.md", "knowledge/overview.md", "knowledge/index.md",
            "knowledge/methods/evidence-driven-research-cycle.md", ".agents/skills/AGENTS.md",
            ".agents/skills/research-go/SKILL.md", ".agents/skills/research-go/agents/openai.yaml",
        ):
            with self.subTest(entry=name):
                text = (ROOT / name).read_text(encoding="utf-8")
                self.assertIn(label, text)
        interface = yaml.safe_load((ROOT / ".agents/skills/research-go/agents/openai.yaml").read_text())
        self.assertEqual(interface["interface"]["default_prompt"], "$research-go")
        self.assertIs(interface["policy"]["allow_implicit_invocation"], False)

    def test_cli_distinguishes_wiki_release_from_record_schema(self):
        citation = yaml.safe_load((ROOT / "CITATION.cff").read_text(encoding="utf-8"))
        result = subprocess.check_output(
            [sys.executable, "-S", str(ROOT / "system/scripts/wiki_research_go.py"), "--version"],
            text=True,
        )
        self.assertEqual(result.strip(), f"Research Go V{citation['version']} (wiki-research-cycle-v1)")

    def test_staged_release_cannot_borrow_an_unstaged_architecture_record(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()

            def git(*args):
                subprocess.run(["git", *args], cwd=root, check=True, capture_output=True)

            def failures(*, staged=False, name="CITATION.cff"):
                report = wiki_lint.run_lint(root, ROOT / "system/lint-config.json", check_git=False,
                                            paths=[name], staged=staged)
                return [issue.code for issue in report.issues if issue.severity == "error"]

            index = wiki_lint.RELEASE_INDEX
            row = next(line for line in (ROOT / index).read_text(encoding="utf-8").splitlines()
                       if line.startswith("| 20"))
            record = Path(index).parent / re.search(r"\]\(([^)#]+\.md)", row)[1]
            entries = ["CITATION.cff", index, *wiki_lint.RELEASE_ENTRIES]
            for name in [*entries, record]:
                (root / name).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / name, root / name)
            git("init", "-q")
            git("add", "--", *entries)
            self.assertEqual(failures(), [])
            self.assertEqual(failures(staged=True), ["RELEASE_RECORD"])
            git("add", "--", record.as_posix())
            self.assertEqual(failures(staged=True), [])
            (root / "README.md").write_text("硅基研究生 V0.1", encoding="utf-8")
            self.assertEqual(failures(name="README.md"), ["RELEASE_ENTRY"])
            self.assertEqual(failures(staged=True), [])
            (root / index).write_text("", encoding="utf-8")
            self.assertIn("RELEASE_INDEX", failures())
            self.assertEqual(failures(name="unrelated.txt"), [])

    def test_invalid_or_ambiguous_release_metadata_is_rejected(self):
        valid = 'version: "3.2"\ndate-released: 2026-12-29\n'
        for text in ("", valid + "version: 3.1", valid.replace("12-29", "13-29"),
                     valid.replace("3.2", "3.two")):
            with self.subTest(text=text), self.assertRaises(ValueError):
                wiki_lint.release_metadata(text)

    def test_current_routes_point_to_one_authorization_workflow(self):
        for name in ("query", "reflect", "ingest", "scheduled-continuation"):
            with self.subTest(workflow=name):
                body = (ROOT / f"system/workflows/{name}.md").read_text(encoding="utf-8")
                self.assertIn("autonomous-research.md", body)
                self.assertIn("research-go", body)
        paths = json.loads((ROOT / "system/lint-config.json").read_text())["required_paths"]
        for name in ("wiki_research_go", "wiki_research_cycle", "research_loop",
                     "research_review", "research_discovery"):
            self.assertIn(f"system/scripts/{name}.py", paths)
        for name in ("SKILL.md", "resources.md", "rounds.md", "agents/openai.yaml"):
            self.assertIn(f".agents/skills/research-go/{name}", paths)

    def test_acquisition_uses_the_active_archive_root_without_launching_a_provider(self):
        with patch.object(sys, "path", [str(ROOT / "system/scripts"), *sys.path]):
            from system.scripts import run_paper_search_mcp as launcher
        with (
            patch.dict(os.environ, {"WOS_API_KEY": "fixture"}, clear=True),
            patch.object(sys, "argv", ["wrapper", __file__]),
            patch.object(launcher, "apply_personal_env"),
            patch.object(launcher.os, "execve") as execute,
        ):
            self.assertEqual(launcher.main(), 0)
        env = execute.call_args.args[2]
        self.assertEqual(Path(env["WIKI_PAPER_SEARCH_WORKDIR"]), ROOT / "raw/papers/gpt/query")
