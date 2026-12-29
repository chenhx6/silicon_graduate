"""Lightweight V3.1 replay. Only synthetic fixtures in a temporary Wiki root."""

from __future__ import annotations

import io
import json
import subprocess
import sys
import unittest
from concurrent.futures import ThreadPoolExecutor
from contextlib import redirect_stderr, redirect_stdout
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from system.scripts import wiki_research_go as cli
from system.scripts.research_discovery import expertise, frontier
from system.scripts.wiki_research_cycle import (
    exploration_review,
    load_records,
    validate_record,
)
from system.tests.test_research_cycle import ROOT, planned


def card(hid="A", mechanism="alignment", method="scan", **fields):
    hypothesis = planned()["hypotheses"][0]
    hypothesis.update(
        id=hid,
        claim="改变取向宽度，考察混合比解的稳定性。",
        prediction="数值 > 0",
        minimum_check="扫描宽度",
        route={
            "mechanism": mechanism,
            "method": method,
            "observable": "δ",
            "context": "synthetic-v1",
            "assumptions": ["response"],
            **fields,
        },
    )
    return hypothesis


def observation(value):
    return {
        "label": "synthetic",
        "unit": "a.u.",
        "expected": [0, 1],
        "observed": value,
        "locator": "mock row 1",
    }


def replies(actor="B"):
    return [
        {
            "role": role,
            "actor": who,
            "locator": "mock row 1",
            "finding": "共同响应待核",
            "assumptions": ["response"],
            "lineages": ["same-run"],
            "exposure": "shared fixture",
            "next_check": "换独立参照",
        }
        for role, who in (("auditor", "A"), ("skeptic", actor))
    ]


class FrontierTests(unittest.TestCase):
    def test_expertise_recognizes_isotope_and_physics_not_substrings(self):
        for text in ("¹³⁵Pr", "Pr-135", "135 Pr"):
            hints = expertise(ROOT, text)
            self.assertIn("chirality-and-wobbling-atomic-nuclei", hints[0]["skills"])
            self.assertIn("knowledge/projects/135pr-wobbling-controversy.md", hints[0]["pages"])
        self.assertEqual(expertise(ROOT, "1135Pr length"), [])
        hints = expertise(ROOT, "研究gamma-soft与P–ADO的共同前提")
        self.assertEqual(len(hints), 2)
        self.assertIn("padoalign", hints[1]["analyzer"])

    def test_specialist_guide_points_to_real_wiki_material(self):
        guide = ROOT / ".agents/skills/research-go/resources.md"
        rows = [line for line in guide.read_text(encoding="utf-8").splitlines() if line.startswith("| ")]
        self.assertGreater(len(rows), 2)
        for row in rows[2:]:
            topic, cues = (cell.strip() for cell in row.split("|")[1:3])
            hints = expertise(ROOT, cues.split("、")[0])
            matches = [hint for hint in hints if hint["topic"] == topic]
            self.assertEqual(len(matches), 1, topic)
            hint = matches[0]
            self.assertTrue(hint["pages"] and hint["skills"] and hint["analyzer"] and hint["check"])
            for name in hint["skills"]:
                self.assertTrue((ROOT / ".agents/skills" / name / "SKILL.md").is_file(), name)
            for page in hint["pages"]:
                self.assertTrue((ROOT / page).is_file(), page)

    def test_open_only_preserves_lines_and_ignores_historical_review(self):
        text = """---
type: system-questions
---
## Open
- [ ] 符合门是否改变结论？旧结果
- [x] 已完成
```text
- [ ] example
```
## 人工审核记录
- [ ] 历史审核
## Resolved
- [ ] closed
## Next
- [ ] 符合门是否改变结论？新结果
"""
        report = frontier({"knowledge/questions.md": text})
        self.assertEqual(report["total"], 2)
        self.assertEqual(report["candidates"][0]["locators"], ["knowledge/questions.md:5"])
        self.assertEqual(len(report["same_question"]), 1)
        self.assertEqual({job["question"] for job in report["generation_tasks"]}, {"符合门是否改变结论？"})

    def test_cross_project_gap_and_transfer_lead(self):
        pages = {
            "knowledge/questions.md": "- [ ] 混合比无法区分两支？",
            "knowledge/projects/a.md": "## Evidence Gaps\n- mixing ratio 反演退化",
            "knowledge/projects/b.md": "## Earlier\n- 与选题无关",
        }
        report = frontier(pages, topic="混合比")
        self.assertEqual(report["total"], 2)
        self.assertEqual(len(report["cross_page_leads"]["mixing"]), 2)
        self.assertIn("identifiability", report["candidates"][1]["transfer"][0]["query"])
        self.assertEqual(frontier(pages, topic="unmatched")["generation_tasks"], [])

    def test_live_refresh_and_deduplication(self):
        pages = {"knowledge/questions.md": "- [ ] A\n- [ ] A\n- [ ] B"}
        report = frontier(pages, limit=1)
        self.assertEqual(len(report["candidates"][0]["locators"]), 2)
        self.assertEqual(frontier(pages, offset=1)["candidates"][0]["text"], "B")
        pages["knowledge/questions.md"] = "- [x] A\n- [ ] B"
        self.assertEqual(frontier(pages)["total"], 1)


class LoopTests(unittest.TestCase):
    def setUp(self):
        fixture = TemporaryDirectory()
        self.addCleanup(fixture.cleanup)
        self.root = Path(fixture.name).resolve()
        (self.root / "tmp").mkdir()
        (self.root / "knowledge/projects").mkdir(parents=True)
        self.path = "tmp/session.json"
        self.record = self.root / self.path
        self.artifact = self.bind("result", "synthetic fixture")

    def bind(self, name, contents):
        path = self.root / "tmp" / name
        data = contents.encode()
        path.write_bytes(data)
        return {"path": path.relative_to(self.root).as_posix(), "sha256": sha256(data).hexdigest()}

    def run_cli(self, *args, event=None, error=None):
        out, err = io.StringIO(), io.StringIO()
        before = self.record.read_bytes() if self.record.exists() else None
        with redirect_stdout(out), redirect_stderr(err), patch("sys.stdin", io.StringIO(json.dumps(event))):
            code = cli.main(["--root", str(self.root), *args])
        if error:
            self.assertEqual(code, 1, out.getvalue())
            self.assertIn(error, err.getvalue())
            self.assertEqual(before, self.record.read_bytes() if self.record.exists() else None)
            return
        self.assertEqual(code, 0, err.getvalue())
        return json.loads(out.getvalue())

    def begin(self, *cards, **config):
        return self.run_cli(
            "advance",
            self.path,
            "-",
            event={
                "kind": "start",
                "question": "synthetic",
                "hypotheses": list(cards or [card()]),
                "exploration": config,
            },
        )

    def update(self, report, kind, *, error=None, **fields):
        return self.run_cli(
            "advance", self.path, "-", error=error, event={"base": report["base"], "kind": kind, **fields}
        )

    def result_event(self, report):
        hid = report["pending"]["hypothesis_id"] if report.get("pending") else report["selected"]["id"]
        return {
            "id": f"check-{hid}",
            "hypothesis_id": hid,
            "artifact": self.artifact,
            "outcome": "no-material-change",
            "belief_revision": "same constraint",
            "next_action": "different control",
            "reviews": replies(),
            "verification": {"basis": "same-implementation", "scope": "synthetic only"},
            "evidence": [
                {"source_id": "S", "locator": "mock 1", "lineage": "same-run", "kind": "model-result"}
            ],
        }

    def result(self, report, **fields):
        data = {**self.result_event(report), **fields}
        return self.update(report, "result", **data)

    def test_competing_cli_collectors_charge_the_budget_once(self):
        ready = self.begin(budget=2)
        pending = self.update(ready, "begin", hypothesis_id="A", run_id="job", checkpoint="mock")
        event = {"kind": "result", "run_id": "job", "base": pending["base"], **self.result_event(pending)}
        script = [
            sys.executable,
            str(ROOT / "system/scripts/wiki_research_go.py"),
            "--root",
            str(self.root),
            "advance",
            self.path,
            "-",
        ]

        def collect():
            return subprocess.run(
                script, input=json.dumps(event), text=True, capture_output=True, timeout=20, check=False
            )

        with ThreadPoolExecutor(max_workers=2) as workers:
            jobs = [workers.submit(collect) for _ in range(2)]
            results = sorted((job.result() for job in jobs), key=lambda result: result.returncode)
        self.assertEqual([r.returncode for r in results], [0, 1])
        self.assertRegex(json.loads(results[1].stderr)["error"], "stale base|locked|changed during update")
        final = self.run_cli("plan", self.path)
        self.assertEqual(final["base"], json.loads(results[0].stdout)["base"])
        self.assertEqual(final["remaining"], 1)
        self.assertIsNone(final["pending"])
        self.assertEqual(len(final["review"]["rounds"]), 1)

    def test_default_entry_uses_scope_for_reading_without_leaking_the_historical_answer(self):
        guide = Path(".agents/skills/research-go/resources.md")
        (self.root / guide).parent.mkdir(parents=True)
        (self.root / guide).write_bytes((ROOT / guide).read_bytes())
        question = "两种状态标签能否解释原文差异？"
        context = "旧答案涉及 RIBLL。（opened 2026-10-10；scope: a130/chirality/selection-rule；sources: [[82Kr]]）"
        (self.root / "knowledge/questions.md").write_text("- [ ] " + question + context, encoding="utf-8")
        report = self.run_cli()
        topics = {h["topic"] for h in report["expertise"]}
        self.assertEqual(topics, {"基础与电磁算符", "手征与多重双带", "相邻核素与跨区迁移"})
        self.assertEqual({task["question"] for task in report["generation_tasks"]}, {question})
        self.assertEqual(report["candidates"][0]["text"], question + context)
        explicit = self.run_cli("frontier", "--topic", "状态标签")
        self.assertEqual(explicit["expertise"], [])

    def test_expertise_follows_current_route_without_overriding_the_queue(self):
        path = Path(".agents/skills/research-go/resources.md")
        (self.root / path).parent.mkdir(parents=True)
        (self.root / path).write_bytes((ROOT / path).read_bytes())
        (self.root / "knowledge/questions.md").write_text("- [ ] ⁸²Kr TW2？", encoding="utf-8")
        default = self.run_cli("frontier")
        self.assertIn(
            "knowledge/research-notes/kr82-wobbling-energy-audit.md", default["expertise"][0]["pages"]
        )
        direct = self.run_cli("frontier", "--topic", "RIBLL")
        self.assertEqual(direct["candidates"], [])
        self.assertIn("heavy-ion-nuclear-reactions", direct["expertise"][0]["skills"])
        report = self.begin(card(task="statistics"), card("B", "other", "control"))
        skills = report["dispatch"]["skills"]
        self.assertIn("statistical-analysis", skills)
        self.assertIn("hamilton-nuclear-spectroscopy", skills)
        self.assertEqual(skills.count("zhu-experimental-statistics"), 1)
        self.assertNotIn("heavy-ion-nuclear-reactions", skills)
        self.assertEqual(self.run_cli("plan", self.path)["dispatch"], report["dispatch"])
        (self.root / path).rename(self.root / "tmp/guide.md")
        bare = self.run_cli("plan", self.path)
        self.assertEqual(bare["expertise"], [])
        self.assertNotIn("hamilton-nuclear-spectroscopy", bare["dispatch"]["skills"])
        for key in ("base", "decision", "selected", "queue", "review_tasks"):
            self.assertEqual(bare[key], report[key])

    def test_real_cli_default_entry_and_pause_across_processes(self):
        (self.root / "knowledge/questions.md").write_text("- [ ] synthetic?", encoding="utf-8")
        script = [
            sys.executable,
            str(ROOT / "system/scripts/wiki_research_go.py"),
            "--root",
            str(self.root),
        ]
        report = json.loads(subprocess.check_output(script))
        self.assertEqual(len(report["generation_tasks"]), 3)
        self.assertFalse(self.record.exists())
        report = self.update(self.begin(), "pause", reason="user")
        again = json.loads(subprocess.check_output([*script, "plan", self.path]))
        self.assertEqual(again, {k: v for k, v in report.items() if k != "written"})
        self.assertNotIn("selected", again)
        self.update(again, "propose", error="pause", hypotheses=[card("other")])
        resumed = self.update(again, "resume")
        self.assertEqual(resumed["selected"]["id"], "A")
        stopped = self.update(resumed, "stop", reason="user")
        self.update(stopped, "resume", error="closed")

    def test_paraphrases_suggested_not_merged_and_blind_spots(self):
        other = card("B", "alternative", "profile")
        other.update(
            claim="扫描 sigma/I，研究 delta 反演结果的鲁棒性。",
            prediction="数值 < 0",
            minimum_check="改动取向参数",
        )
        report = self.begin(card(), other, methods=["independent"])
        old = exploration_review(load_records(self.record)[0])
        self.assertFalse(old["same_prediction_and_check"])
        self.assertEqual(len(report["queue"]), 2)
        self.assertIn("alignment", report["possible_overlap"][0]["concepts"])
        self.assertEqual(len([cell for cell in report["matrix"] if not cell["ids"]]), 4)

    def test_rotate_after_null_preserve_minority_and_regenerate(self):
        similar = card("B", value="discriminate")
        similar["minimum_check"] = "更换角组"
        minority = card("C", "response", "control", cost=3)
        report = self.begin(card(value="discriminate"), similar, minority, budget=5)
        self.assertEqual(report["selected"]["id"], "A")
        self.assertEqual(len(report["review_tasks"]), 2)
        self.assertNotIn("prediction", report["review_tasks"][0])
        report = self.result(report, observations=[observation(x) for x in (None, 2, 1)])
        self.assertEqual(report["decision"], "pivot")
        self.assertEqual(report["selected"]["id"], "C")
        self.assertEqual(
            [item["observation"]["flag"] for item in report["review"]["observations"]],
            ["missing", "outside", "within"],
        )
        report = self.result(
            report, outcome="refutes", failure_constraint="wrong sign", reviews=replies("A")
        )
        self.assertEqual(report["selected"]["id"], "B")
        review = report["review"]
        self.assertEqual([r["review_mode"] for r in review["rounds"]], ["distinct-actors", "self-audit"])
        self.assertEqual(review["recurring_objections"]["response"], ["check-A", "check-C"])
        self.assertEqual(review["shared_lineages"]["same-run"], ["check-A", "check-C"])
        self.assertIn("response", review["regeneration_tasks"][0]["question"])
        report = self.result(report)
        self.assertEqual((report["remaining"], report["decision"]), (0, "budget"))
        self.assertNotIn("selected", report)
        self.assertEqual(validate_record(load_records(self.record)[0]), [])

    def test_executed_equivalent_is_reused_but_different_context_is_not(self):
        second = card("B", "other")
        second["prediction"] = "数值 < 0"
        third = card("C", context="other-run")
        report = self.result(self.begin(card(), second, third))
        self.assertEqual(report["held"]["B"]["reason"], "reuse-result")
        self.assertEqual(report["held"]["B"]["prediction_to_assess"], "数值 < 0")
        self.assertEqual(report["selected"]["id"], "C")

    def test_deadline_and_no_implicit_fixed_round_limit(self):
        report = self.begin()
        for index in range(7):
            report = self.result(report)
            self.assertEqual(report["decision"], "regenerate")
            h = card(f"new-{index}")
            h.update(minimum_check=f"new check {index}", parent="A")
            report = self.update(report, "propose", hypotheses=[h])
        self.assertIsNone(report["remaining"])
        self.assertEqual(report["spent"], 7)
        self.path = "tmp/expired.json"
        self.record = self.root / self.path
        expired = self.begin(deadline="2001-01-01T01:00:00+08:00")
        self.assertEqual(expired["decision"], "deadline")
        self.update(expired, "propose", hypotheses=[card("B")], error="deadline")

    def test_failures_reopen_only_with_verified_version(self):
        failed = card("A", revive_on=["gate"])
        failed.update(
            disposition="rejected", rejection_reason="need input", revival_condition="gate available"
        )
        report = self.begin(failed, card("B", requires=["counts"]))
        self.assertEqual(report["decision"], "blocked")
        self.assertEqual(report["held"]["A"]["missing"], ["gate"])
        report = self.update(report, "propose", inputs={"gate": self.bind("gate", "A")})
        self.assertEqual(report["selected"]["mode"], "retest")
        self.bind("gate", "B")
        report = self.run_cli("plan", self.path)
        self.assertIn("gate", report["unverified_inputs"])
        self.assertEqual(report["decision"], "blocked")

    def test_history_and_transfer_checks(self):
        original = card("old", revive_on=["gate"])
        original.update(
            disposition="rejected", rejection_reason="missing gate", revival_condition="new gate"
        )
        self.begin(original)
        first = self.path
        self.path = "tmp/other.json"
        self.record = self.root / self.path
        trial = dict(
            observation(2), source="method A", mapping="parameter to nuisance", constraint="identity"
        )
        self.begin(card(transfer=trial), inputs={"gate": self.bind("gate", "x")})
        report = self.run_cli("plan", self.path, "--history", first)
        self.assertEqual(report["held"]["A"]["reason"], "transfer-boundary")
        self.assertTrue(report["prior_constraints"][0]["candidate"])
        self.assertIn(first, report["possible_overlap"][0]["ids"][1])

    def test_stale_retry_artifact_mismatch_and_end_state(self):
        active = self.begin()
        self.update(active, "finish", reason="premature", error="verified execution")
        self.result(active, artifact={**self.artifact, "sha256": "0" * 64}, error="changed artifact")
        updated = self.result(active)
        self.result(active, error="stale base")
        self.bind("result", "new bytes")
        self.assertEqual(self.run_cli("plan", self.path)["decision"], "recheck")
        self.update(updated, "finish", reason="too early", error="verified execution")
        self.bind("result", "synthetic fixture")
        final = self.update(updated, "finish", reason="verified target")
        self.assertEqual(final["decision"], "finish")

    def test_invalid_review_and_observation_fail_atomically(self):
        active = self.begin()
        self.result(active, reviews=replies() * 2, error="role")
        self.result(active, observations=[observation(False)], error="finite")
        self.result(active, observations=[dict(observation(2), expected=[2, 0])], error="bounds")
        self.result(active, outcome="refutes", error="failure_constraint")
        self.update(active, "propose", hypotheses=[card()], error="duplicate hypothesis")
        self.run_cli("advance", self.path, "-", event={"kind": "start"}, error="new tmp")

    def test_preserve_markdown_and_adjacent_record_and_preview(self):
        block = "```research-cycle\r\n" + json.dumps(planned()) + "\r\n```\r\n"
        prefix = "# synthetic\r\n" + block + "另一段\r\n"
        before = (prefix + block + "tail\r\n").encode()
        path = "knowledge/projects/test.md"
        page = self.root / path
        page.write_bytes(before)
        self.run_cli("plan", path, error="choose one")
        report = self.run_cli("plan", path, "--block", "2")
        event = {"kind": "propose", "base": report["base"], "hypotheses": [card()]}
        cmd = ["advance", path, "-", "--block", "2"]
        preview = self.run_cli(*cmd, "--preview", event=event)
        self.assertFalse(preview["written"])
        self.assertEqual(page.read_bytes(), before)
        result = self.run_cli(*cmd, event=event)
        self.assertEqual(preview["base"], result["base"])
        self.assertTrue(page.read_bytes().startswith(prefix.encode()))
        self.assertTrue(page.read_bytes().endswith(b"tail\r\n"))
        self.assertEqual(load_records(page)[0], planned())
        self.assertEqual(validate_record(load_records(page)[1]), [])

    def test_reject_protected_paths_symlinks_and_concurrent_lock(self):
        report = self.begin()
        self.run_cli("advance", "raw/sample.json", "-", event={}, error="permitted")
        self.run_cli("advance", "knowledge/sources/a.md", "-", event={}, error="scratch")
        self.run_cli("plan", "tmp/../raw/sample.json", error="permitted")
        (self.root / "tmp/link.json").symlink_to(self.record)
        self.run_cli("plan", "tmp/link.json", error="symlink")
        self.record.with_name("session.json.research.lock").touch()
        self.update(report, "pause", reason="test", error="locked")

    def test_preflight_reserves_one_shared_check_and_routes_other_conditions(self):
        shared = {"test_id": "gate-v2", "equivalence_basis": "相同输入、门序和响应"}
        second = card("B", "other", **shared)
        second.update(minimum_check="改写的同一检验", prediction="数值 < 0")
        other = card("C", "other", **shared)
        other["route"]["assumptions"] = ["different response"]
        report = self.begin(card(**shared), second, other)
        self.assertEqual([job["id"] for job in report["queue"]], ["A", "C"])
        self.assertEqual(report["selected"]["also_assess"][0]["id"], "B")
        self.assertEqual(report["held"]["B"]["reason"], "shared-test")
        assessment = {"revision": "opposite sign still possible", "locator": "row 2"}
        self.result(report, assessments={"C": assessment}, error="sharing")
        report = self.result(report, assessments={"B": assessment})
        self.assertEqual(report["held"]["B"]["assessment"], assessment)
        self.assertEqual(report["spent"], 1)
        self.assertEqual(report["held"]["B"]["reason"], "reuse-result")
        self.assertEqual(report["selected"]["id"], "C")

    def test_data_routing_budget_and_changed_inputs(self):
        report = self.begin(
            card(task="data"),
            card("B", cost=4),
            card("C", task="data", requires=["table"]),
            inputs={"table": self.bind("data", "v1")},
            budget=3,
        )
        self.assertEqual(report["held"]["A"]["reason"], "data-identity")
        self.assertEqual(report["held"]["B"]["reason"], "cost")
        self.assertEqual(report["selected"]["id"], "C")
        self.assertIn("analy", report["dispatch"]["skills"])
        self.result(report, spent=4, error="insufficient")
        report = self.result(report)
        self.bind("data", "v2")
        new = self.run_cli("plan", self.path)
        self.assertEqual(new["changed_artifacts"], ["check-C"])
        self.assertEqual(new["decision"], "recheck")
        self.update(report, "finish", reason="invalid", error="verified execution")

    def test_retirement_revival_and_no_repeated_reexecution(self):
        active = self.begin()
        after = self.result(active, outcome="refutes", failure_constraint="unusable")
        retired = self.update(
            after,
            "retire",
            hypothesis_id="A",
            reason="insensitive",
            condition="independent source",
            revive_on=["new-data"],
        )
        self.assertEqual(retired["decision"], "blocked")
        revived = self.update(retired, "propose", inputs={"new-data": self.bind("input", "v2")})
        self.assertEqual(revived["selected"]["mode"], "retest")
        done = self.result(revived, id="retest-A", outcome="limits")
        self.assertNotIn("selected", done)
        self.assertEqual(len(done["review"]["rounds"]), 2)

    def test_table_detects_missing_and_outside_in_place_and_rejects_display(self):
        header = "label,lower,upper,observed,unit,kind,locator,note\n"
        rows = "a,0,2,2.00,x,experiment,p1,ok\nb,0,2,,x,simulation,p2,absent\nc,0,2,-1,x,derived,p3,flag\n"
        path = self.bind("source.csv", header + rows)
        result = self.run_cli("screen", path["path"])
        self.assertEqual(result["sha256"], path["sha256"])
        self.assertEqual(result["counts"], {"within": 1, "outside": 1, "missing": 1})
        self.assertEqual(result["rows"][0]["original"]["observed"], "2.00")
        self.assertEqual([r["line"] for r in result["rows"]], [2, 3, 4])
        self.assertEqual((self.root / path["path"]).read_text(), header + rows)
        self.bind("source.csv", header + rows.replace("derived", "display"))
        self.run_cli("screen", path["path"], error="display")

    def test_invalid_card_input_or_nonfinite_never_committed(self):
        report = self.begin()
        for extra, message in (
            ({"route": None}, "route"),
            ({"route": {"task": []}}, "mechanism"),
            ({"id": []}, "id"),
            ({"route": "bad"}, "route"),
        ):
            self.update(report, "propose", error=message, hypotheses=[{**card("different"), **extra}])
        self.update(report, "propose", inputs={"file": {"path": "raw/x", "sha256": "abc"}}, error="sha256")
        self.result(report, observations=[observation(float("nan"))], error="invalid JSON")

    def test_pending_job_recovers_across_pause_and_does_not_dispatch_twice(self):
        active = self.begin()
        claim = {"hypothesis_id": "A", "run_id": "job-1", "checkpoint": "mock scheduler"}
        running = self.update(active, "begin", **claim)
        self.assertEqual(running["decision"], "recover")
        self.assertNotIn("selected", running)
        self.update(active, "begin", error="stale base", **claim)
        self.update(running, "begin", error="collect the result", **claim)
        paused = self.update(running, "pause", reason="quota")
        resumed = self.update(paused, "resume")
        self.assertEqual(resumed["pending"], running["pending"])
        self.update(resumed, "result", run_id="unknown", error="pending run_id")
        done = self.result(resumed, run_id="job-1")
        self.assertIsNone(done["pending"])
        self.assertEqual(done["spent"], 1)
        self.assertEqual(load_records(self.record)[0]["cycles"][-1]["run_id"], "job-1")

    def test_failed_launch_retains_attempt_without_evidence(self):
        active = self.begin()
        pending = self.update(active, "begin", hypothesis_id="A", run_id="r", checkpoint="worker receipt")
        report = self.update(pending, "release", run_id="r", reason="job absent", next_action="retry")
        self.assertEqual(report["spent"], 0)
        self.assertTrue(report["selected"]["previously_stalled"])
        self.assertEqual(report["recovery"]["routes"][0]["last_recorded"]["outcome"], "not-executed")
        self.update(report, "begin", hypothesis_id="A", run_id="r", checkpoint="mock", error="already used")

    def test_one_hop_only_and_no_promotion_of_absence(self):
        questions = self.root / "knowledge/questions.md"
        questions.write_text("- [ ] 门谱退化？[[active]]\n- [x] [[done]]", encoding="utf-8")
        for name in ("active", "done"):
            (self.root / f"knowledge/projects/{name}.md").write_text(
                "## 未解问题\n门谱缺失，关联 [[done]]", encoding="utf-8"
            )
        report = self.run_cli("frontier")
        self.assertEqual(report["scope"], ["knowledge/questions.md", "knowledge/projects/active.md"])
        active = self.begin()
        inputs = {
            "outcome": "refutes",
            "failure_constraint": "missing",
            "observations": [observation(None)],
        }
        self.result(active, **inputs, error="missing observation")
        self.result(active, **inputs, absent_companion={"used_as_falsifier": True}, error="sensitivity")

    def test_manual_example_blind_spot_and_durable_record_migration(self):
        guide = (ROOT / ".agents/skills/research-go/rounds.md").read_text(encoding="utf-8")
        event = json.loads(guide.split("```json\n", 1)[1].split("```", 1)[0])
        report = self.run_cli("advance", self.path, "-", event=event)
        gaps = [cell for cell in report["matrix"] if not cell["ids"]]
        self.assertEqual(len(gaps), 3)
        self.assertTrue(all(gap["question"] for gap in gaps))
        self.assertEqual(len(report["review"]["regeneration_tasks"]), 3)
        self.assertEqual(report["dispatch"]["task"], "evidence")
        page = "knowledge/projects/demo.md"
        (self.root / page).write_text(
            "```research-cycle\n" + self.record.read_text() + "```\n", encoding="utf-8"
        )
        restored = self.run_cli("plan", page)
        self.assertEqual(restored["queue"], report["queue"])
        self.assertEqual(restored["matrix"], report["matrix"])

    def test_a_hash_alias_does_not_restore_a_changed_source(self):
        first = self.bind("first", "v1")
        second = self.bind("second", "v1")
        active = self.begin(
            card(task="data", requires=["actual"]), inputs={"actual": first, "alias": second}
        )
        after = self.result(active)
        self.update(after, "finish", reason="verified")
        self.bind("first", "v2")
        restored = self.run_cli("plan", self.path)
        self.assertEqual(restored["decision"], "recheck")
        self.assertEqual(restored["changed_artifacts"], ["check-A"])

    def test_reject_self_reference_and_document_replacements(self):
        active = self.begin()
        binding = {"path": self.path, "sha256": sha256(self.record.read_bytes()).hexdigest()}
        self.result(active, artifact=binding, error="own mutable content")
        bad = {"path": "tmp/not-yet-obtained", "sha256": "0" * 64}
        self.update(active, "propose", inputs={"future": bad}, error="unverified new input")
        duplicate = self.bind("copy.json", self.record.read_text())
        self.assertNotEqual(self.run_cli("plan", duplicate["path"])["base"], active["base"])
        external = self.record.read_text().replace("synthetic-v1", "updated-v2")
        self.record.write_text(external)
        self.update(active, "pause", reason="old", error="stale base")

    def test_transfer_is_scoped_and_counterexamples_are_inherited(self):
        witness = dict(observation(0.1), source="model p1", mapping="comparison", constraint="zero noise")
        active = self.begin(card(task="transfer", transfer=witness))
        self.assertEqual(active["dispatch"]["task"], "transfer")
        after = self.result(active, outcome="refutes", failure_constraint="response not invertible")
        self.assertEqual(after["review"]["leads"][-1]["constraint"], "response not invertible")
        self.assertTrue(after["review"]["leads"][-1]["transfer"])
        self.update(after, "propose", hypotheses=[card("missing", task="transfer")], error="boundary test")
        self.assertEqual(self.update(after, "exhaust", reason="no control")["decision"], "exhaust")
