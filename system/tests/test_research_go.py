"""Lightweight skill contracts and in-memory route comparisons, without starting research."""
import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

from system.scripts.wiki_research_cycle import exploration_review, main, validate_record
from system.tests.test_research_cycle import ROOT, executed, planned


class EntryTests(unittest.TestCase):
    def test_explicit_one_click_entry(self):
        directory = ROOT / ".agents/skills/research-go"
        interface = (directory / "agents/openai.yaml").read_text(encoding="utf-8")
        self.assertIn('default_prompt: "$research-go"', interface)
        self.assertIn("allow_implicit_invocation: false", interface)
        skill = (directory / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("name: research-go", skill.split("---")[1].splitlines())
        for term in ("无参数时", "auto", "all", "brainstorm", "wiki-research", "--explore"):
            self.assertIn(term, skill)
        self.assertIn("research-go/SKILL.md", (ROOT / "AGENTS.md").read_text(encoding="utf-8"))

    def test_workflow_distinguishes_authorization_from_execution(self):
        workflow = (ROOT / "system/workflows/autonomous-research.md").read_text(encoding="utf-8")
        entry = workflow.split("## 开放探索入口\n")[1].split("\n## ")[0]
        for term in ("手动发起本次 L4", "candidate-L4", "无默认百分比", "无默认固定轮数",
                     "转向", "暂停", "恢复", "用户停止"):
            self.assertIn(term, entry)


class RouteTests(unittest.TestCase):
    def test_renaming_does_not_hide_overlap_or_merge_opposite_predictions(self):
        record = planned()
        first = record["hypotheses"][0]
        first["prediction"] = "Δ > 0"
        record["hypotheses"].extend([
            dict(first, id="copy", prediction=" Δ  > 0 "),
            dict(first, id="opposite", prediction="Δ < 0"),
            dict(first, id="other", minimum_check="另一项检验"),
        ])
        self.assertEqual(validate_record(record), [])
        review = exploration_review(record)
        matching = [first["id"], "copy"]
        self.assertEqual(review["same_prediction_and_check"], [matching])
        self.assertEqual(review["shared_check_distinct_predictions"], [[matching, ["opposite"]]])
        self.assertIsNone(review["routes"][1]["last_recorded"])

    def test_resume_preserves_pending_action_and_revival_condition(self):
        record = executed()
        pending = planned()["cycles"][0]
        pending["id"] = "later"
        record["cycles"].append(pending)
        first = record["hypotheses"][0]
        record["hypotheses"].append(dict(first, id="closed", disposition="rejected",
                                         rejection_reason="缺输入", revival_condition="取得门谱"))
        self.assertEqual(validate_record(record), [])
        current, closed = exploration_review(record)["routes"]
        self.assertEqual(current["last_recorded"]["state"], "planned")
        self.assertEqual(closed["reopen_only_if"], "取得门谱")

    def test_cli_only_reviews_valid_blocks_without_editing(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "knowledge" / "sample.md"
            path.parent.mkdir()
            contents = "".join("```research-cycle\n" + json.dumps(value) + "\n```\n"
                               for value in (None, planned()))
            path.write_text(contents, encoding="utf-8")
            with contextlib.redirect_stdout(io.StringIO()) as output:
                code = main(["--root", directory, "--explore", str(path)])
            self.assertEqual(code, 1)
            reviews = json.loads(output.getvalue())["reports"][0]["exploration"]
            self.assertEqual([item["record"] for item in reviews], [2])
            self.assertEqual(path.read_text(encoding="utf-8"), contents)
