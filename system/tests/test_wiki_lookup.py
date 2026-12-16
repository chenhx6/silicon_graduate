"""Real Markdown, PDF and stale-index cases for the research entry point."""
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import local_literature_archive as archive
from wiki_lookup import find, update_index


class LookupTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        (self.root / 'knowledge/sources').mkdir(parents=True)
        (self.root / 'raw/papers').mkdir(parents=True)

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='utf-8')
        return path

    def paper(self):
        import pymupdf
        pdf = self.root / 'raw/papers/Verified.pdf'
        with pymupdf.open() as doc:
            doc.new_page().insert_text((30, 50), 'Author Example: A real reference')
            doc.save(pdf)
        source = self.write('knowledge/sources/a.md',
                            '---\ntype: source\ntitle: Author Example\ndoi: 10.1016/0029-554X(70)90578-1\n'
                            f'raw_file: raw/papers/Verified.pdf\nraw_sha256: {archive.digest(pdf)}\n'
                            'citation_key: null\n---\n# Author Example\nPages 3-4\n')
        return pdf, source

    def test_stale_catalogue_and_hash_conflict(self):
        archive.inventory(self.root)
        pdf, _ = self.paper()
        def lookup():
            return find(self.root, doi='10.1016/0029-554X(70)90578-1', mode='cite')['works'][0]
        work = lookup()
        self.assertEqual(work['status'], 'found-usable')
        self.assertEqual(work['match_basis'], 'live-source-doi')
        self.assertEqual(work['citation_status'], 'missing-key')
        pdf.write_bytes(pdf.read_bytes() + b'\nmodified')
        self.assertNotEqual(lookup()['status'], 'found-usable')

    def test_live_edits_links_filter_and_evidence_line(self):
        self.paper()
        update_index(self.root)
        self.write('knowledge/methods/notes.md', '---\ntype: research-note\n---\n混合比双根\n')
        self.write('knowledge/research-notes/p.md', '混合比双根')
        self.write('knowledge/index.md', '混合比双根')
        method = self.write('knowledge/methods/m.md', '---\ntype: method\n---\n# 观测量\n混合比双根见 [[a]]\n')
        result = find(self.root, query='混合比双根')
        self.assertEqual(result['pages'][0]['line'], 5)
        self.assertEqual([p['path'] for p in result['pages']], ['knowledge/methods/m.md','knowledge/sources/a.md'])
        self.assertEqual(result['works'][0]['path'], 'raw/papers/Verified.pdf')
        method.unlink()
        self.assertEqual(find(self.root, query='混合比双根')['pages'], [])
        self.assertTrue(find(self.root, query='混合比双根', mode='research')['pages'])

    def test_expansion_exact_path_and_alias(self):
        self.write('system/vocabulary.md', '### calibration\n- canonical: `calibration`\n- zh: `刻度`\n')
        self.write('knowledge/methods/t.md', '---\naliases: [alignment]\n---\nCalibration\n')
        for query in ('刻度', 'alignment'):
            self.assertEqual(find(self.root, query=query)['pages'][0]['path'], 'knowledge/methods/t.md')
        self.paper()
        self.assertEqual(find(self.root, path='knowledge/sources/a.md')['works'][0]['status'], 'found-usable')
        with self.assertRaises(ValueError):
            find(self.root, path='raw/../system/vocabulary.md')

    def test_citation_and_manifest_identity(self):
        pdf, source = self.paper()
        manifest = self.write('raw/papers/manifest.json', json.dumps({'files': [
            {'path': 'raw/papers/Verified.pdf', 'sha256': archive.digest(pdf), 'role':'main'},
            {'path': 'raw/papers/s.pdf', 'role':'supplement'}]}))
        text = source.read_text().replace('Verified.pdf', 'manifest.json').replace(archive.digest(pdf), archive.digest(manifest))
        source.write_text(text.replace('citation_key: null', 'citation_key: test_1970'))
        self.write('raw/zotero/wiki-auto-generated.bib', '@article{test_1970,\n title={A}}')
        work = find(self.root, query='test_1970')['works'][0]
        self.assertEqual(work['citation_status'], 'exported')
        self.assertEqual(work['path'], 'raw/papers/Verified.pdf')
        self.assertEqual(work['attachments'][0]['role'], 'supplement')
        manifest.write_text('{}')
        self.assertNotEqual(find(self.root, query='test_1970')['works'][0]['status'], 'found-usable')

    def test_long_catalogue_header_and_live_correction(self):
        _, source = self.paper()
        source.write_text(source.read_text() + '\n勘误见 [[correction]]\n')
        self.write('knowledge/sources/correction.md', '---\ntype: source\n---\n复核符号\n')
        catalogue = archive.inventory(self.root)
        catalogue['source_manifests'] = ['raw/reports/manifest.json'] * 1000
        catalog_path = self.root / archive.HOME / 'catalog.json'
        archive.atomic_json(catalog_path, catalogue)
        with patch.object(archive, 'load_catalog', side_effect=AssertionError('loaded all works')):
            result = find(self.root, mode='cite', doi='10.1016/0029-554X(70)90578-1')
        self.assertEqual(result['pages'][1]['path'], 'knowledge/sources/correction.md')
        self.assertEqual(len(result['works']), 1)
        self.assertEqual(result['freshness']['catalogue'], catalogue['updated_at'])

    def test_negative_and_new_topic(self):
        self.assertEqual(find(self.root, query='改写这段开场白')['route'], 'skip')
        self.write('knowledge/methods/line.md', '# 谱线\n线偏振勘误需要重新核对\n')
        self.assertTrue(find(self.root, query='改写关于线偏振勘误的论文')['pages'])

    def test_ordinary_question_discovers_counterevidence_via_project(self):
        self.write('knowledge/methods/polar.md', '# 线偏振和两组角度的计数比\n')
        self.write('knowledge/projects/map.md', '# 关联\n[[polar]] 与 [[opposite]]\n')
        self.write('knowledge/sources/opposite.md', '---\ntype: source\n---\n# 计算\n异号双根反例\n')
        self.write('knowledge/projects/scratch.md', '---\ntype: research-note\n---\n[[polar]]\n')
        pages = find(self.root, query='线偏振和两组角度的计数比足够准能唯一确定吗')['pages']
        self.assertNotIn('knowledge/projects/scratch.md', [page['path'] for page in pages])
        self.assertIn('knowledge/sources/opposite.md', [page['path'] for page in pages[:5]])

    def test_unstudied_original_and_bad_bibliography(self):
        pdf, source = self.paper()
        source.unlink()
        self.write('raw/zotero/wiki-auto-generated.bib', '@article{broken,')
        archive.inventory(self.root)
        result = find(self.root, path=pdf.relative_to(self.root).as_posix())
        self.assertEqual(result['works'][0]['status'], 'found-usable')
        self.assertEqual(result['works'][0]['reading_depth'], 'unknown')
        self.assertIn({'status': 'bibliography-unavailable'}, result['gaps'])

    def test_foreign_doi_in_reference_is_not_automatically_reused(self):
        import pymupdf
        path = self.root / 'raw/papers/other.pdf'
        with pymupdf.open() as doc:
            doc.new_page().insert_text((30, 50), 'An unrelated paper. See reference 10.1000/elsewhere')
            doc.save(path)
        archive.inventory(self.root)
        result = find(self.root, doi='10.1000/elsewhere', mode='cite')
        self.assertEqual(result['works'][0]['match_basis'], 'unverified-identifier-mention')
        self.assertNotEqual(result['works'][0]['status'], 'found-usable')
