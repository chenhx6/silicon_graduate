from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "system" / "scripts"))

import wiki_lint  # noqa: E402


class TableEscapesTest(unittest.TestCase):
    def test_preserves_escaped_pipes_and_wikilink_target(self):
        self.assertEqual(wiki_lint.markdown_table_cells(r"| `x\|y` | [[page\|name]] |"), [r"`x\|y`", r"[[page\|name]]"])
        self.assertEqual(wiki_lint.wikilinks(r"[[page\|name]]"), ["page"])


class FrontmatterTests(unittest.TestCase):
    def test_parses_scalars_and_inline_lists(self) -> None:
        meta, body, errors = wiki_lint.parse_frontmatter_text(
            "---\n"
            "type: nucleus\n"
            "A: 131\n"
            "aliases: [Ba-131, barium-131]\n"
            "active: true\n"
            "---\n"
            "# Body\n"
        )
        self.assertEqual(errors, [])
        self.assertEqual(meta["type"], "nucleus")
        self.assertEqual(meta["A"], 131)
        self.assertEqual(meta["aliases"], ["Ba-131", "barium-131"])
        self.assertIs(meta["active"], True)
        self.assertIn("# Body", body)

    def test_rejects_missing_frontmatter_fence(self) -> None:
        meta, _, errors = wiki_lint.parse_frontmatter_text("# No frontmatter\n")
        self.assertEqual(meta, {})
        self.assertIn("missing opening ---", errors)


class LinkTests(unittest.TestCase):
    def test_task_resolves_existing_targets_without_linting_their_contents(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            sources = root / "knowledge/sources"
            sources.mkdir(parents=True)
            (sources / "broken.md").write_text("# Old failure\n[[another-missing]]\n")
            index = root / "knowledge/index.md"
            index.write_text("[[broken]]\n")
            config = REPO_ROOT / "system/lint-config.json"
            def check():
                return wiki_lint.run_lint(root, config, check_git=False, paths=["knowledge/index.md"])
            report = check()
            self.assertEqual((report.pages, report.source_hashes_checked, report.wikilinks), (0, 0, 1))
            self.assertEqual(report.counts["error"], 0)
            index.write_text("[[missing-target]]\n")
            self.assertEqual([i.code for i in check().issues], ["WIKILINK_BROKEN"])
            full = wiki_lint.run_lint(root, config, check_git=False, full=True)
            self.assertEqual(full.pages, 1)
            self.assertTrue(any(i.path == "knowledge/sources/broken.md" for i in full.issues))

    def test_ignores_wikilinks_in_fenced_code(self) -> None:
        text = "[[real-page]]\n```markdown\n[[example-only]]\n```\n"
        self.assertEqual(wiki_lint.wikilinks(text), ["real-page"])


class ScientificGuardrailTests(unittest.TestCase):
    def test_shared_proceedings_pdf_requires_distinct_chapters(self) -> None:
        def chapter(name: str, span: str, sha: str = "a" * 64) -> wiki_lint.Page:
            return wiki_lint.Page(Path(name), name, name, "source", {
                "source_type": "conference-proceedings-chapter",
                "raw_file": "raw/books/proceedings.pdf",
                "raw_sha256": sha,
                "raw_pdf_pages": span,
                "canonical_source": name,
            }, "")

        first = chapter("first", "52-73")
        issues: list[wiki_lint.Issue] = []
        wiki_lint.validate_unique_sources([first, chapter("second", "74-98")], issues)
        self.assertEqual(issues, [])
        for second in (
            chapter("second", "73-98"),
            chapter("second", "98-74"),
            chapter("second", ""),
            chapter("second", "74-98", "b" * 64),
            chapter("first", "74-98"),
        ):
            issues = []
            wiki_lint.validate_unique_sources([first, second], issues)
            self.assertIn("SOURCE_DUPLICATE", {issue.code for issue in issues})

    def test_research_note_state_and_promotion_target(self) -> None:
        config = wiki_lint.load_config(REPO_ROOT / "system" / "lint-config.json")
        base_meta = {
            "type": "research-note",
            "title": "Example reasoning",
            "aliases": [],
            "created": "2026-07-15",
            "updated": "2026-07-15",
            "status": "ai-draft",
            "review_status": "unreviewed",
            "tags": [],
            "evidence_sources": ["example-source"],
            "created_from": "reflect",
        }
        page = wiki_lint.Page(
            path=Path("knowledge/research-notes/example.md"),
            relative="knowledge/research-notes/example.md",
            slug="example",
            expected_type="research-note",
            meta={**base_meta, "reasoning_status": "unreviewed"},
            body="",
        )
        issues: list[wiki_lint.Issue] = []
        wiki_lint.validate_page(page, config, issues)
        self.assertIn("REASONING_STATUS_VALUE", {issue.code for issue in issues})

        page.meta = {**base_meta, "reasoning_status": "promoted", "promotion_target": ""}
        issues = []
        wiki_lint.validate_page(page, config, issues)
        self.assertIn("PROMOTION_TARGET_MISSING", {issue.code for issue in issues})
        self.assertNotIn("PROMOTED_WITHOUT_REVIEW", {issue.code for issue in issues})

        # Review annotations cannot change promotion errors or publication eligibility.
        error_sets = []
        for review_status in config["allowed_review_status"]:
            page.meta = {
                **base_meta,
                "review_status": review_status,
                "reasoning_status": "promoted",
                "promotion_target": "example-target",
            }
            issues = []
            wiki_lint.validate_page(page, config, issues)
            error_sets.append({issue.code for issue in issues if issue.severity == "error"})
            self.assertNotIn("PROMOTED_WITHOUT_REVIEW", {issue.code for issue in issues})
        self.assertTrue(all(errors == error_sets[0] for errors in error_sets))
        self.assertNotIn("PROMOTION_TARGET_MISSING", error_sets[0])

        page.meta = {
            **base_meta,
            "reasoning_status": "provisional",
            "evidence_sources": [],
        }
        issues = []
        wiki_lint.validate_page(page, config, issues)
        self.assertIn("EVIDENCE_SOURCES_EMPTY", {issue.code for issue in issues})

    def test_ordinary_query_research_note_candidate_is_excluded_by_contract(self) -> None:
        query_workflow = (REPO_ROOT / "system" / "workflows" / "query.md").read_text(
            encoding="utf-8-sig"
        )
        skill = (
            REPO_ROOT / ".agents" / "skills" / "wiki-evidence-query" / "SKILL.md"
        ).read_text(encoding="utf-8-sig")
        self.assertIn("ordinary Q&A 的候选过滤必须默认排除", query_workflow)
        self.assertIn("knowledge/research-notes/", query_workflow)
        self.assertIn("discard paths under `knowledge/research-notes/`", skill)
        self.assertIn("grounded sources", skill)

    def test_gate2a_workflow_contracts(self) -> None:
        agents = (REPO_ROOT / "AGENTS.md").read_text(encoding="utf-8-sig")
        ingest_workflow = (REPO_ROOT / "system" / "workflows" / "ingest.md").read_text(
            encoding="utf-8-sig"
        )
        query_workflow = (REPO_ROOT / "system" / "workflows" / "query.md").read_text(
            encoding="utf-8-sig"
        )
        user_guide = (REPO_ROOT / "USER_GUIDE.md").read_text(encoding="utf-8-sig")
        check_text = (REPO_ROOT / "check.md").read_text(encoding="utf-8-sig")

        explicit_push = "commit/push \u6388\u6743"
        old_push_opt_out = "\u9664\u975e\u7528\u6237\u660e\u786e\u8bf4\u201c\u4e0d\u8981 push\u201d"
        self.assertIn(explicit_push, agents)
        self.assertIn(explicit_push, ingest_workflow)
        for text in (agents, ingest_workflow, user_guide):
            self.assertNotIn(old_push_opt_out, text)

        self.assertIn("通过发布门", ingest_workflow)
        self.assertIn("push", ingest_workflow)
        self.assertNotIn("默认执行 `git push origin main`", ingest_workflow)
        self.assertIn("不要 push", agents)
        self.assertIn("不要 push", ingest_workflow)
        self.assertIn("不要 push", user_guide)
        self.assertIn("overview update deferred", ingest_workflow)
        self.assertIn("普通 Q&A 保持 read-only", query_workflow)
        self.assertIn("最小 on-touch migration", query_workflow)
        self.assertIn("未触及的历史页面不批量升级", query_workflow)
        self.assertIn("Agent self-audit triage", ingest_workflow)
        self.assertIn("可选历史信息", ingest_workflow)
        self.assertNotIn("ready-for-push", check_text)

    def test_post_commit_reconciliation_contract(self) -> None:
        agents = (REPO_ROOT / "AGENTS.md").read_text(encoding="utf-8-sig")
        check_text = (REPO_ROOT / "check.md").read_text(encoding="utf-8-sig")
        autonomous = (
            REPO_ROOT / "system" / "workflows" / "autonomous-research.md"
        ).read_text(encoding="utf-8-sig")

        for text in (agents, check_text, autonomous):
            self.assertIn("post-commit reconciliation", text)
            self.assertIn("branch + subject", text)
        self.assertIn("最终精确 hash 只写入任务回执", agents)
        self.assertIn("Safe suspend 会暂停本轮自动 commit/push", check_text)
        self.assertIn("最终 hash 只在任务回执中报告", autonomous)

    def test_high_confidence_is_independent_of_review_history(self) -> None:
        page = wiki_lint.Page(
            path=Path("knowledge/concepts/example.md"),
            relative="knowledge/concepts/example.md",
            slug="example",
            expected_type="concept",
            meta={
                "type": "concept",
                "title": "Example",
                "aliases": [],
                "created": "2026-07-02",
                "updated": "2026-07-02",
                "status": "active",
                "review_status": "unreviewed",
                "tags": [],
                "confidence": "high",
            },
            body="",
        )
        config = wiki_lint.load_config(REPO_ROOT / "system" / "lint-config.json")
        page.body = "\n".join("## " + h for h in config["required_sections"]["concept"])
        page.meta["concept_type"] = "test"
        for status in [None, *config["allowed_review_status"], "historical"]:
            with self.subTest(status=status):
                page.meta.pop("review_status", None)
                if status:
                    page.meta["review_status"] = status
                issues = []
                wiki_lint.validate_page(page, config, issues)
                self.assertFalse([issue for issue in issues if issue.severity != "info"])
                self.assertEqual(page.meta["confidence"], "high")

    def test_optional_review_column_never_controls_locator_checks(self) -> None:
        config = wiki_lint.load_config(REPO_ROOT / "system" / "lint-config.json")
        for review in [None, "true", "false"]:
            header = "claim_kind | locator" + (" | needs_review" if review else "")
            row = "model-result | " + ("| " + review if review else "")
            page = wiki_lint.Page(Path("test.md"), "test.md", "test", "source",
                                  {"raw_file": "raw/a.pdf", "citation_key": "null"},
                                  f"| {header} |\n| --- | --- |\n| {row} |")
            issues = []
            stats = wiki_lint.audit_governance([page], config, issues)
            self.assertEqual(stats.claim_missing_locator, 1)
            self.assertEqual(stats.source_missing_citation_key, 1)
            self.assertEqual(stats.claim_needs_review, int(review == "true"))

    def test_claim_table_missing_scientific_columns_is_still_audited(self) -> None:
        config = wiki_lint.load_config(REPO_ROOT / "system" / "lint-config.json")
        body = "| ID | 陈述 | evidence_level |\n| --- | --- | --- |\n| C1 | observation | direct |\n"
        page = wiki_lint.Page(Path("a.md"), "a.md", "a", "source",
                              {"raw_file": "raw/a.pdf", "citation_key": "a"}, body)
        issues = []
        metrics = wiki_lint.audit_governance([page], config, issues)
        self.assertEqual(metrics.claims_total, 1)
        self.assertEqual({i.code for i in issues}, {"CLAIM_KIND_MISSING", "CLAIM_LOCATOR_MISSING"})

    def test_explicit_branches_check_each_product(self) -> None:
        config = wiki_lint.load_config(REPO_ROOT / "system" / "lint-config.json")
        meta = {"beam": "28Si", "target": "110Pd", "reaction": "110Pd(28Si,xnyalpha)",
                "reaction_channels": ["110Pd(28Si,4n)134Nd", "110Pd(28Si,alpha3n)131Ce"],
                "residual_nuclei": ["134nd", "131ce"]}
        page = wiki_lint.Page(Path("test.md"), "test.md", "test", "experiment", meta, "")
        issues = []
        wiki_lint.validate_experiment(page, config, issues)
        self.assertEqual(issues, [])
        meta["reaction_channels"][1] = "110Pd(28Si,alpha2n)131Ce"
        wiki_lint.validate_experiment(page, config, issues)
        self.assertIn("REACTION_BALANCE", {i.code for i in issues})
        meta["reaction_channels"].pop()
        issues = []
        wiki_lint.validate_experiment(page, config, issues)
        self.assertIn("REACTION_CHANNELS", {i.code for i in issues})

    def test_nucleus_mass_number_must_equal_z_plus_n(self) -> None:
        page = wiki_lint.Page(
            path=Path("knowledge/nuclei/131ba.md"),
            relative="knowledge/nuclei/131ba.md",
            slug="131ba",
            expected_type="nucleus",
            meta={"nuclide": "131ba", "element": "Ba", "A": 132, "Z": 56, "N": 75},
            body="",
        )
        config = wiki_lint.load_config(REPO_ROOT / "system" / "lint-config.json")
        issues: list[wiki_lint.Issue] = []
        wiki_lint.validate_nucleus(page, config, issues)
        self.assertIn("NUCLIDE_SUM", {issue.code for issue in issues})

    def test_exact_particle_evaporation_channels_check_mass_and_charge(self) -> None:
        config = wiki_lint.load_config(REPO_ROOT / "system" / "lint-config.json")
        for reaction in ("116Sn(19F,p3n)131Ce", "106Cd(35Cl,2pn)138Eu", "74Ge(4He,1p3n)74As"):
            with self.subTest(reaction=reaction):
                page = wiki_lint.Page(Path("example.md"), "example.md", "example", "experiment", {"reaction": reaction}, "")
                issues: list[wiki_lint.Issue] = []
                wiki_lint.validate_experiment(page, config, issues)
                self.assertEqual(issues, [])

        page = wiki_lint.Page(Path("example.md"), "example.md", "example", "experiment", {"reaction": "116Sn(19F,p3n)132Ce"}, "")
        issues = []
        wiki_lint.validate_experiment(page, config, issues)
        self.assertIn("REACTION_BALANCE", {issue.code for issue in issues})

    def test_unresolved_channel_is_not_treated_as_balanced(self) -> None:
        config = wiki_lint.load_config(REPO_ROOT / "system" / "lint-config.json")
        page = wiki_lint.Page(Path("example.md"), "example.md", "example", "experiment", {"reaction": "11B(96Zr,xn)103,104Rh"}, "")
        issues: list[wiki_lint.Issue] = []
        wiki_lint.validate_experiment(page, config, issues)
        self.assertIn("REACTION_PARSE", {issue.code for issue in issues})

        page.meta["reaction"] = "252Cf spontaneous fission"
        issues = []
        wiki_lint.validate_experiment(page, config, issues)
        self.assertEqual(issues, [])

    def test_claim_level_governance_metrics_and_issues(self) -> None:
        page = wiki_lint.Page(
            path=Path("knowledge/sources/example.md"),
            relative="knowledge/sources/example.md",
            slug="example",
            expected_type="source",
            meta={
                "review_status": "unreviewed",
                "raw_file": "",
                "citation_key": "",
            },
            body=(
                "## Key Results\n\n"
                "| ID | 陈述 | claim_kind | evidence_level | locator | needs_review |\n"
                "|---|---|---|---|---|---|\n"
                "| C1 | observed | experimental-fact | direct | PDF p.1 | true |\n"
                "| C2 | incomplete | | direct | | false |\n"
            ),
        )
        config = wiki_lint.load_config(REPO_ROOT / "system" / "lint-config.json")
        issues: list[wiki_lint.Issue] = []
        metrics = wiki_lint.audit_governance([page], config, issues)
        self.assertEqual(metrics.page_unreviewed, 1)
        self.assertEqual(metrics.source_unreviewed, 1)
        self.assertEqual(metrics.claims_total, 2)
        self.assertEqual(metrics.claim_needs_review, 1)
        self.assertEqual(metrics.claim_missing_locator, 1)
        self.assertEqual(metrics.claim_missing_kind, 1)
        self.assertEqual(metrics.source_missing_raw_file, 1)
        self.assertEqual(metrics.source_missing_citation_key, 1)
        self.assertEqual(
            {
                "CLAIM_NEEDS_REVIEW",
                "CLAIM_LOCATOR_MISSING",
                "CLAIM_KIND_MISSING",
                "CITATION_KEY_MISSING",
            },
            {issue.code for issue in issues},
        )


class RepositoryIntegrationTests(unittest.TestCase):
    def test_repository_has_no_lint_errors(self) -> None:
        report = wiki_lint.run_lint(
            REPO_ROOT,
            REPO_ROOT / "system" / "lint-config.json",
            check_git=False,
        )
        errors = [issue for issue in report.issues if issue.severity == "error"]
        self.assertEqual(
            errors,
            [],
            "\n" + "\n".join(f"{issue.code} {issue.path}: {issue.message}" for issue in errors),
        )
        self.assertEqual(
            sum(issue.code == "CLAIM_NEEDS_REVIEW" for issue in report.issues),
            report.governance.claim_needs_review,
        )
        self.assertIn("GOVERNANCE page_unreviewed=", wiki_lint.report_as_text(report))
        payload = json.loads(wiki_lint.report_as_json(report))
        self.assertEqual(
            payload["governance"]["claim_needs_review"],
            report.governance.claim_needs_review,
        )


if __name__ == "__main__":
    unittest.main()
