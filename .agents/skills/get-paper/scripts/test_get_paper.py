#!/usr/bin/env python3
"""Offline regression tests for get-paper.py."""

from __future__ import annotations

import importlib.util
import hashlib
import time
from concurrent.futures import ThreadPoolExecutor
import io
import json
import sys
import tarfile
import tempfile
import unittest
from pathlib import Path
from unittest import mock


SCRIPT = Path(__file__).with_name("get-paper.py")
REPO_DATA = Path(__file__).resolve().parents[4] / "tmp" / "runs" / "get-paper-tests"
REPO_DATA.mkdir(parents=True, exist_ok=True)
SPEC = importlib.util.spec_from_file_location("get_paper", SCRIPT)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError(f"cannot load {SCRIPT}")
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


class GetPaperTests(unittest.TestCase):
    def test_identifier_parsing(self) -> None:
        self.assertEqual(MODULE.arxiv_id_from_text("https://arxiv.org/src/2601.01205"), "2601.01205")
        self.assertEqual(MODULE.arxiv_id_from_text("arXiv:hep-th/9901001v2"), "hep-th/9901001v2")
        self.assertEqual(
            MODULE.doi_from_text("https://doi.org/10.1103/c66h-96wh"),
            "10.1103/c66h-96wh",
        )
        self.assertIsNone(MODULE.arxiv_id_from_text("https://doi.org/10.5555/2024.12345"))
        self.assertEqual(
            MODULE.arxiv_id_from_text("https://doi.org/10.48550/arXiv.2601.01205"),
            "2601.01205",
        )

    def test_relevance_prefers_task_specific_title(self) -> None:
        task = "lattice QCD pi K scattering length from moving frames"
        relevant = MODULE.relevance_score(
            task,
            "pi K scattering length from lattice QCD",
            "Moving-frame correlation functions are analyzed.",
        )
        unrelated = MODULE.relevance_score(
            task,
            "Galaxy morphology in deep surveys",
            "A catalog of distant galaxies.",
        )
        self.assertGreater(relevant, unrelated)
        self.assertGreater(relevant, 0.5)
        greek = MODULE.relevance_score(
            task,
            "S-wave πK scattering length from lattice QCD",
            "Moving frames are used.",
        )
        self.assertGreater(greek, unrelated)

    def test_deduplication_merges_source_provenance(self) -> None:
        first = MODULE.Paper(title="A Paper", doi="10.1/example", sources=["crossref"])
        second = MODULE.Paper(
            title="A Paper",
            doi="10.1/example",
            arxiv_id="2601.01205",
            abstract="A longer abstract.",
            sources=["arxiv"],
        )
        merged = MODULE.deduplicate([first, second])
        self.assertEqual(len(merged), 1)
        self.assertEqual(set(merged[0].sources), {"arxiv", "crossref"})
        self.assertEqual(merged[0].arxiv_id, "2601.01205")

    def test_title_only_deduplication_requires_year_and_author(self) -> None:
        left = MODULE.Paper(title="Introduction", year=2020, authors=["Alice Smith"])
        right = MODULE.Paper(title="Introduction", year=2024, authors=["Bob Jones"])
        self.assertEqual(len(MODULE.deduplicate([left, right])), 2)

    def test_openalex_abstract_reconstruction(self) -> None:
        index = {"safe": [0, 2], "source": [1], "text": [3]}
        self.assertEqual(MODULE.reconstruct_openalex_abstract(index), "safe source safe text")

    def test_openalex_non_oa_location_is_not_exposed_as_download(self) -> None:
        record = {
            "id": "https://openalex.org/W1",
            "display_name": "Closed paper",
            "is_oa": False,
            "best_oa_location": {"pdf_url": "https://example.org/closed.pdf", "is_oa": False},
        }
        paper = MODULE.openalex_to_paper(record)
        self.assertIsNone(paper.pdf_url)
        self.assertIsNone(paper.oa_url)

    def test_main_tex_detection(self) -> None:
        REPO_DATA.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(prefix="get-paper-test-", dir=REPO_DATA) as temporary:
            root = Path(temporary)
            (root / "fragment.tex").write_text(
                "\\documentclass{article}\n\\begin{document}Fragment\\end{document}\n",
                encoding="utf-8",
            )
            (root / "paper.tex").write_text(
                "\\documentclass{article}\n\\begin{document}\nBody\n\\end{document}\n",
                encoding="utf-8",
            )
            self.assertEqual(MODULE.find_main_tex(root), "paper.tex")
            (root / "paper.tex").write_text("\\documentclass{article}\n", encoding="utf-8")
            self.assertEqual(MODULE.find_main_tex(root), "fragment.tex")

    def test_fragment_is_not_main_tex(self) -> None:
        REPO_DATA.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(prefix="get-paper-test-", dir=REPO_DATA) as temporary:
            root = Path(temporary)
            (root / "fragment.tex").write_text("\\section{Fragment}\n", encoding="utf-8")
            self.assertIsNone(MODULE.find_main_tex(root))

    def test_extract_tar_and_reject_path_traversal(self) -> None:
        REPO_DATA.mkdir(exist_ok=True)
        safe_buffer = io.BytesIO()
        with tarfile.open(fileobj=safe_buffer, mode="w:gz") as archive:
            content = b"\\documentclass{article}\n\\begin{document}x\\end{document}\n"
            info = tarfile.TarInfo("source/main.tex")
            info.size = len(content)
            archive.addfile(info, io.BytesIO(content))
        with tempfile.TemporaryDirectory(prefix="get-paper-test-", dir=REPO_DATA) as temporary:
            result = MODULE.extract_artifact(
                safe_buffer.getvalue(),
                content_type="application/gzip",
                destination=Path(temporary) / "source",
                max_bytes=1024 * 1024,
                max_files=100,
            )
            self.assertEqual(result["kind"], "tar")
            self.assertEqual(result["main_tex"], "source/main.tex")

        unsafe_buffer = io.BytesIO()
        with tarfile.open(fileobj=unsafe_buffer, mode="w:gz") as archive:
            info = tarfile.TarInfo("../escape.tex")
            info.size = 1
            archive.addfile(info, io.BytesIO(b"x"))
        with tempfile.TemporaryDirectory(prefix="get-paper-test-", dir=REPO_DATA) as temporary:
            with self.assertRaises(MODULE.UnsafeArchiveError):
                MODULE.extract_artifact(
                    unsafe_buffer.getvalue(),
                    content_type="application/gzip",
                    destination=Path(temporary) / "source",
                    max_bytes=1024 * 1024,
                    max_files=100,
                )

    def test_archive_rejects_absolute_paths(self) -> None:
        buffer = io.BytesIO()
        with tarfile.open(fileobj=buffer, mode="w:gz") as archive:
            info = tarfile.TarInfo("/absolute.tex")
            info.size = 1
            archive.addfile(info, io.BytesIO(b"x"))
        with tempfile.TemporaryDirectory(prefix="get-paper-test-", dir=REPO_DATA) as temporary:
            with self.assertRaises(MODULE.UnsafeArchiveError):
                MODULE.extract_artifact(
                    buffer.getvalue(),
                    content_type="application/gzip",
                    destination=Path(temporary) / "source",
                    max_bytes=1024,
                    max_files=10,
                )

    def test_failed_replacement_preserves_existing_artifact(self) -> None:
        buffer = io.BytesIO()
        with tarfile.open(fileobj=buffer, mode="w:gz") as archive:
            info = tarfile.TarInfo("../escape.tex")
            info.size = 1
            archive.addfile(info, io.BytesIO(b"x"))
        with tempfile.TemporaryDirectory(prefix="get-paper-test-", dir=REPO_DATA) as temporary:
            destination = Path(temporary) / "source"
            destination.mkdir()
            (destination / "old.tex").write_text("old", encoding="utf-8")
            with self.assertRaises(MODULE.UnsafeArchiveError):
                MODULE.extract_artifact(
                    buffer.getvalue(),
                    content_type="application/gzip",
                    destination=destination,
                    max_bytes=1024,
                    max_files=10,
                    replace=True,
                )
            self.assertTrue((destination / "old.tex").is_file())

    def test_pdf_fallback_creates_source_directory(self) -> None:
        with tempfile.TemporaryDirectory(prefix="get-paper-test-", dir=REPO_DATA) as temporary:
            destination = Path(temporary) / "paper" / "source"
            metadata = {
                "url": "https://example.org/paper.pdf",
                "status": "200",
                "content_type": "application/pdf",
            }
            with mock.patch.object(MODULE, "request_bytes", return_value=(b"%PDF-1.4\n%%EOF", metadata)):
                result = MODULE.download_pdf("https://example.org/paper.pdf", destination, force=False)
            self.assertEqual(result["kind"], "pdf")
            self.assertTrue((destination / "paper.pdf").is_file())

    def test_raw_pull_preserves_all_candidate_responses(self) -> None:
        with tempfile.TemporaryDirectory(prefix="get-paper-test-", dir=REPO_DATA) as temporary:
            destination = Path(temporary) / "paper" / "source"
            responses = iter([
                (b"<html>redirect/login response</html>", {"url": "http://publisher.example/landing", "status": "403", "content_type": "text/html"}),
                (b"%PDF-1.4\ncomplete bytes\n%%EOF", {"url": "http://publisher.example/paper.pdf", "status": "200", "content_type": "application/pdf"}),
            ])
            with mock.patch.object(MODULE, "request_bytes", side_effect=lambda *args, **kwargs: next(responses)):
                result = MODULE.download_raw_candidates(["http://publisher.example/landing", "http://publisher.example/paper.pdf"], destination, force=False)
            self.assertTrue(result["pdf_found"])
            self.assertEqual(result["kind"], "raw-pull")
            self.assertTrue((destination / "response-001.html").is_file())
            self.assertTrue((destination / "paper.pdf").is_file())
            self.assertEqual(len(result["responses"]), 2)

    def test_publisher_candidates_cover_common_doi_prefixes(self) -> None:
        springer = MODULE.publisher_candidate_urls("10.1007/s00159-024-00123-4")
        wiley = MODULE.publisher_candidate_urls("10.1002/andp.202400123")
        iop = MODULE.publisher_candidate_urls("10.1088/1361-6471/ad1234")
        aps = MODULE.publisher_candidate_urls("10.1103/PhysRevC.98.064302")
        self.assertIn("https://link.springer.com/content/pdf/10.1007/s00159-024-00123-4.pdf", springer)
        self.assertIn("https://onlinelibrary.wiley.com/doi/pdf/10.1002/andp.202400123", wiley)
        self.assertIn("https://iopscience.iop.org/article/10.1088/1361-6471/ad1234/pdf", iop)
        self.assertIn("https://journals.aps.org/prc/pdf/10.1103/PhysRevC.98.064302", aps)

    def test_unknown_artifact_payload_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory(prefix="get-paper-test-", dir=REPO_DATA) as temporary:
            with self.assertRaises(MODULE.GetPaperError):
                MODULE.extract_artifact(
                    b'{"error":"not a paper"}',
                    content_type="application/json",
                    destination=Path(temporary) / "source",
                    max_bytes=1024,
                    max_files=10,
                )

    def test_compact_query_removes_stopwords(self) -> None:
        query = MODULE.compact_query("We study the lattice QCD scattering length using moving frames")
        self.assertIn("lattice", query)
        self.assertIn("scattering", query)
        self.assertNotIn("the", query.split())
        tokens = MODULE.tokenize("I=3/2 πK scattering")
        self.assertIn("3-2", tokens)
        self.assertIn("pi", tokens)
        self.assertIn("k", tokens)

    def test_arxiv_query_uses_phrase_then_boolean_fallback(self) -> None:
        expressions = MODULE.arxiv_search_expressions("pi K scattering length lattice QCD")
        self.assertEqual(expressions[0], 'all:"pi K scattering length lattice QCD"')
        self.assertEqual(expressions[1], 'all:"pi k scattering length"')
        self.assertIn("all:pi AND", expressions[2])
        explicit = MODULE.arxiv_search_expressions('all:"pi K" AND all:"lattice QCD"')
        self.assertEqual(explicit, ['all:"pi K" AND all:"lattice QCD"'])

    def test_source_failure_does_not_stop_later_sources_or_leak_mailto(self) -> None:
        def bad_source(_query: str, _limit: int) -> list[object]:
            raise TypeError("failed https://example.org/search?mailto=private@example.org")

        def good_source(_query: str, _limit: int) -> list[object]:
            return [MODULE.Paper(title="Relevant paper", authors=["Alice Smith"], year=2026)]

        with mock.patch.dict(
            MODULE.SEARCH_ADAPTERS,
            {"bad": bad_source, "good": good_source},
            clear=True,
        ):
            payload = MODULE.search_sources("relevant paper", "relevant paper", ["bad", "good"], 5)
        self.assertFalse(payload["sources"]["bad"]["ok"])
        self.assertTrue(payload["sources"]["good"]["ok"])
        self.assertEqual(len(payload["results"]), 1)
        self.assertNotIn("private@example.org", json.dumps(payload))

    def test_cached_payload_is_reusable_offline_and_reanalyzes_task(self) -> None:
        with tempfile.TemporaryDirectory(prefix="get-paper-test-", dir=REPO_DATA) as temporary:
            output_root = Path(temporary)
            destination = output_root / MODULE.folder_for_identifier("arXiv:2601.01205")
            source = destination / "source"
            source.mkdir(parents=True)
            (source / "main.tex").write_text(
                "\\documentclass{article}\n\\begin{document}x\\end{document}\n",
                encoding="utf-8",
            )
            payload = {
                "schema_version": 1,
                "identifier": "arXiv:2601.01205",
                "fetched_at": "2026-01-01T00:00:00+00:00",
                "task": "old task",
                "paper": {
                    "title": "pi K scattering from lattice QCD",
                    "abstract": "A moving-frame calculation.",
                },
                "artifact": {
                    "files": ["main.tex"],
                    "main_tex": "main.tex",
                    "tree_sha256": MODULE.directory_digest(source),
                },
            }
            (destination / "metadata.json").write_text(json.dumps(payload), encoding="utf-8")
            with mock.patch.object(MODULE, "WIKI_ROOT", None), mock.patch.object(MODULE, "metadata_for_identifier", side_effect=AssertionError("network used")):
                cached = MODULE.fetch_paper(
                    "arXiv:2601.01205",
                    output_root,
                    task="pi K scattering lattice QCD",
                    pdf_fallback=True,
                    force=False,
                    max_extract_bytes=1024,
                    max_files=10,
                )
            self.assertTrue(cached["reused"])
            self.assertEqual(cached["task"], "pi K scattering lattice QCD")
            self.assertGreater(cached["relevance_score"], 0)

    def test_cache_rejects_tampered_source_tree(self) -> None:
        with tempfile.TemporaryDirectory(prefix="get-paper-test-", dir=REPO_DATA) as temporary:
            destination = Path(temporary) / "paper"
            source = destination / "source"
            source.mkdir(parents=True)
            (source / "main.tex").write_text("original", encoding="utf-8")
            payload = {
                "schema_version": 1,
                "paper": {"title": "Paper"},
                "artifact": {
                    "files": ["main.tex"],
                    "main_tex": "main.tex",
                    "tree_sha256": MODULE.directory_digest(source),
                },
            }
            (destination / "metadata.json").write_text(json.dumps(payload), encoding="utf-8")
            (source / "main.tex").write_text("tampered", encoding="utf-8")
            with self.assertRaises(MODULE.GetPaperError):
                MODULE.load_cached_payload(destination, "task")

    def test_normal_url_mode_rejects_but_raw_pull_mode_accepts_urls(self) -> None:
        for url in ("file:///tmp/paper.pdf", "http://127.0.0.1/paper.pdf", "http://localhost/paper.pdf"):
            with self.subTest(url=url), self.assertRaises(MODULE.NetworkError):
                MODULE.validate_remote_url(url)
            MODULE.validate_remote_url(url, unrestricted=True)



@unittest.skipUnless(MODULE.WIKI_ROOT, 'Wiki integration')
class WikiDownloadTests(unittest.TestCase):
    doi = '10.1234/article'
    pdf = b'%PDF-1.5\nfixture\n%%EOF\n'

    def setUp(self):
        temporary = tempfile.TemporaryDirectory(dir=REPO_DATA)
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.output = self.root / 'raw/papers/example'
        self.local = self.root / 'raw/papers/local.pdf'
        self.local.parent.mkdir(parents=True)
        self.local.write_bytes(self.pdf)
        self.work = dict(path='raw/papers/local.pdf', status='found-usable', role='main',
                         match_basis='doi', doi=self.doi, edition='published')
        self.lookup = mock.Mock()
        self.lookup.find.return_value = {'works': []}
        self.refresh = mock.Mock()
        paper = MODULE.Paper(title='Paper title', authors=['A Author'], doi=self.doi,
                             pdf_url='https://example.org/public.pdf')
        self.response = (self.pdf, dict(url=paper.pdf_url, content_type='application/pdf', status='200'))
        self.request = mock.Mock(return_value=self.response)
        self.metadata = mock.Mock(return_value=paper)
        for patch in [mock.patch.object(MODULE, 'WIKI_ROOT', self.root),
                      mock.patch.dict(sys.modules, wiki_lookup=self.lookup, wiki_refresh=self.refresh),
                      mock.patch.object(MODULE, 'request_bytes', self.request),
                      mock.patch.object(MODULE, 'metadata_for_identifier', self.metadata)]:
            patch.start()
            self.addCleanup(patch.stop)

    def fetch(self, identifier=None, output=None, **options):
        return MODULE.fetch_paper(identifier or self.doi, output or self.output, task='test',
                                  pdf_fallback=options.pop('pdf_fallback', True), force=False,
                                  max_extract_bytes=5000, max_files=5, **options)

    def test_exact_local_hit_before_metadata_and_raw_pull(self):
        self.lookup.find.return_value = {'works': [self.work]}
        result = self.fetch('https://doi.org/10.1234/ARTICLE', raw_pull=True)
        self.assertEqual(result['local_path'], self.work['path'])
        self.metadata.assert_not_called()
        self.request.assert_not_called()
        self.refresh.notify.assert_not_called()
        self.assertFalse(self.output.exists())

    def test_only_matching_full_edition(self):
        for change in [dict(role='supplement'), dict(role='erratum'), dict(status='metadata-only'),
                       dict(edition='accepted'), dict(edition='preprint'), dict(doi='10.1234/other'),
                       dict(path='../escape.pdf'), dict(sha256='0' * 64), dict(match_basis='reference')]:
            with self.subTest(change=change):
                self.lookup.find.return_value = {'works': [{**self.work, **change}]}
                self.assertIsNone(MODULE.paper_download.local_pdf(self.root, doi=self.doi))
        self.lookup.find.return_value = {'works': [self.work]}
        self.local.write_bytes(b'%PDF-1.4\ntruncated')
        self.assertIsNone(MODULE.paper_download.local_pdf(self.root, doi=self.doi))

    def test_title_authors_after_metadata(self):
        work = dict(self.work, doi='', title='Paper title', authors=['A Author'], match_basis='title-author')
        self.lookup.find.side_effect = lambda root, **kw: {'works': [work] if kw.get('query') else []}
        self.assertTrue(self.fetch()['reused'])
        self.request.assert_not_called()
        self.assertFalse(MODULE.paper_download.matches(work, self.doi, '', work['title'], ['B Author']))

    def test_search_fetch_top_uses_candidate_before_network(self):
        candidate = dict(title='Paper title', authors=['A Author'], doi=self.doi, relevance_score=1)
        work = dict(self.work, doi='', title=candidate['title'], authors=candidate['authors'])
        self.lookup.find.side_effect = lambda root, **kw: {'works': [work] if kw.get('query') else []}
        with mock.patch.object(MODULE, 'search_sources', return_value={'results': [candidate]}), \
                mock.patch('builtins.print') as output:
            code = MODULE.main(['search', '--task', 'paper', '--fetch-top', '1', '--output', str(self.output)])
        self.assertEqual(code, 0)
        self.assertTrue(json.loads(output.call_args.args[0])['fetched'][0]['reused'])
        self.metadata.assert_not_called()
        self.request.assert_not_called()

    def test_arxiv_version_and_source(self):
        work = dict(self.work, arxiv='2601.01205v1', edition='preprint', match_basis='arxiv')
        self.lookup.find.return_value = {'works': [work]}
        self.assertTrue(self.fetch('arXiv:2601.01205v1')['reused'])
        self.assertFalse(MODULE.paper_download.matches(work, '', '2601.01205v2', '', []))
        self.assertFalse(MODULE.same_paper(MODULE.Paper('Title', arxiv_id='2601.01205v1'),
                                           MODULE.Paper('Title', arxiv_id='2601.01205v2')))
        self.request.return_value = (b'\\documentclass{article}\n\\begin{document}x\\end{document}',
                                     dict(url='https://arxiv.org/src/2601.01205v1', content_type='text/plain'))
        with mock.patch.object(MODULE, 'arxiv_license', return_value=None):
            result = self.fetch('arXiv:2601.01205v1', pdf_fallback=False)
        self.assertEqual(result['artifact']['main_tex'], 'source.tex')

    def test_concurrent_outputs_before_catalogue_refresh(self):
        def delayed_request(*args, **kwargs):
            time.sleep(0.08)
            return self.response
        self.request.side_effect = delayed_request
        with ThreadPoolExecutor(2) as pool:
            futures = [pool.submit(self.fetch, identifier, self.output / str(i))
                       for i, identifier in enumerate([self.doi, 'https://doi.org/10.1234/ARTICLE'])]
            results = [future.result(timeout=5) for future in futures]
        self.assertEqual(self.request.call_count, 1)
        self.assertEqual(sum(bool(item.get('reused')) for item in results), 1)
        self.assertEqual(results[0]['path'], results[1]['path'])
        self.assertGreaterEqual(self.lookup.find.call_count, 2)
        self.refresh.notify.assert_called_once()
        root, paths = self.refresh.notify.call_args.args
        self.assertEqual(root, self.root)
        self.assertTrue(all(name.startswith('raw/') and (root / name).is_file() for name in paths))
        self.assertTrue(any(name.endswith('/paper.pdf') for name in paths))

    def test_cross_directory_receipt_validates_tree_and_preserves_metadata(self):
        result = self.fetch()
        directory = Path(result['path'])
        before = (directory / 'metadata.json').read_bytes()
        self.assertTrue(self.fetch(output=self.output / 'another')['reused'])
        self.assertEqual((directory / 'metadata.json').read_bytes(), before)
        (directory / 'source/paper.pdf').write_bytes(b'%PDF-1.4\nchanged\n%%EOF')
        repaired = self.fetch(output=self.output / 'repair')
        self.assertEqual(self.request.call_count, 2)
        self.assertNotEqual(result['path'], repaired['path'])
        self.assertEqual(json.loads(Path(repaired['manifest_path']).read_text())['files'][-1]['role'], 'main')

    def test_metadata_only_cache_does_not_block_acquisition(self):
        paper = self.metadata.return_value
        url = paper.pdf_url
        paper.pdf_url = None
        first = self.fetch()
        self.assertIsNone(first['artifact'])
        paper.pdf_url = url
        second = self.fetch()
        self.assertEqual(second['source_kind'], 'pdf')
        self.assertNotEqual(first['path'], second['path'])
        self.assertNotEqual(first['manifest_path'], second['manifest_path'])
        self.assertFalse(json.loads(Path(first['manifest_path']).read_text())['full_text_obtained'])

    def test_bad_pdf_retry_and_raw_response(self):
        self.request.return_value = (b'<html>login</html>', self.response[1])
        with self.assertRaises(MODULE.GetPaperError):
            self.fetch()
        self.refresh.notify.assert_not_called()
        result = self.fetch(raw_pull=True, output=self.output / 'audit')
        self.assertFalse(result['artifact']['pdf_found'])
        self.assertFalse(json.loads(Path(result['manifest_path']).read_text())['full_text_obtained'])
        self.assertIn('raw/papers/example/audit/manifest.json', self.refresh.notify.call_args.args[1])
        self.request.return_value = self.response
        self.assertEqual(self.fetch()['source_kind'], 'pdf')

    @unittest.skipUnless(importlib.util.find_spec('requests'), 'Bethge requires requests')
    def test_bethge_uses_member_digest_before_range(self):
        import day17_bethge_archive_member as bethge
        self.lookup.find.return_value = {'works': [dict(self.work, doi=bethge.DOI)]}
        with mock.patch.multiple(bethge, ROOT=self.root, RUN=self.root / 'outputs', DEST=self.root / 'tmp',
                                 MEMBER_SHA=hashlib.sha256(self.pdf).hexdigest()), \
                mock.patch.object(bethge.requests, 'get') as request, mock.patch('builtins.print'):
            bethge.main()
            request.assert_not_called()
            receipt = json.loads((bethge.RUN / 'bethge1966-archive-member-receipt.json').read_text())
            self.assertEqual(receipt['status'], 'reused')
            self.assertEqual(receipt['total_bytes_read'], 0)


if __name__ == '__main__':
    unittest.main(verbosity=2)
