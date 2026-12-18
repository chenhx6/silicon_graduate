"""Real Markdown, PDF and stale-index cases for the research entry point."""
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import local_literature_archive as archive
import wiki_lookup
from wiki_lookup import INDEX, discover, find, update_index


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

    def test_live_git_query_reuses_clean_pages_and_sees_reverts(self):
        git = ['git', '-C', str(self.root)]
        subprocess.run([*git, 'init', '-q'], check=True)
        method = self.write('knowledge/methods/one.md', 'Original signal')
        other = self.write('knowledge/methods/other.md', 'Unrelated evidence')
        subprocess.run([*git, 'add', 'knowledge'], check=True)
        update_index(self.root)
        method.write_text('Revised signal')
        with patch('wiki_lookup._files', side_effect=AssertionError('full enumeration')), \
                patch('wiki_lookup._signature', wraps=wiki_lookup._signature) as stat:
            self.assertTrue(discover(self.root, query='Revised')['pages'])
            method.write_text('Original signal')
            self.assertFalse(discover(self.root, query='Revised')['pages'])
            self.assertTrue(discover(self.root, query='Original')['pages'])
            self.assertNotIn(other, [call.args[0] for call in stat.call_args_list])
            method.unlink()
            self.assertFalse(discover(self.root, query='Original')['pages'])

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

    def test_exact_name_cache_upgrade_edit_and_removal(self):
        method = self.write('knowledge/methods/p.md', '---\ntitle: 效率\naliases: [Straße]\n---\n刻度\n')
        self.write('knowledge/research-notes/n.md', '---\naliases: [STRASSE]\n---\n笔记\n')
        update_index(self.root)
        with sqlite3.connect(self.root / INDEX) as db:
            db.execute('DROP TABLE page_names')
        self.assertEqual(update_index(self.root)['changed'], 2)
        self.assertEqual(update_index(self.root)['changed'], 0)
        for name in ['STRASSE', '效率']:
            pages = discover(self.root, query=name, cached=True)['pages']
            self.assertEqual([p['path'] for p in pages], ['knowledge/methods/p.md'])
            self.assertEqual(pages[0]['match_basis'], ['exact-name'])
        research = discover(self.root, query='STRASSE', mode='research')['pages']
        self.assertEqual([p['provisional'] for p in research], [False, True])
        method.write_text('---\naliases: [absolute efficiency]\n---\n刻度\n', encoding='utf-8')
        self.assertEqual(discover(self.root, query='STRASSE')['pages'], [])
        method.unlink()
        self.assertEqual(discover(self.root, query='absolute efficiency')['pages'], [])
        with sqlite3.connect(self.root / INDEX) as db:
            self.assertEqual(db.execute('SELECT path FROM page_names').fetchall(),
                             [('knowledge/research-notes/n.md',)])

    def test_review_history_cannot_supply_matches_links_or_rank(self):
        self.write('knowledge/methods/b.md', '另一种标定方案\n')
        snapshots = []
        for status, flag in [('unreviewed', 'true'), ('human-reviewed', 'false')]:
            self.write('knowledge/methods/a.md',
                       f'---\nreview_status: {status}\nhigh_confirmed_by: Sentinel\nconfidence: high\n---\n'
                       '## Human Review Record\nSentinel 勘误 [[b]]\n## Evidence\n'
                       '| claim_kind | needs_review | locator |\n| --- | --- | --- |\n'
                       f'| 标定方案 | {flag} | p.3 \\| p.4 |\n')
            result = discover(self.root, query='标定方案', cached=False)
            snapshots.append(result['pages'])
            self.assertEqual(discover(self.root, query='Sentinel')['pages'], [])
        self.assertEqual(*snapshots)
        page = next(p for p in snapshots[0] if p['path'].endswith('/a.md'))
        self.assertEqual(page['line'], 11)
        self.assertEqual(page['excerpt'], r'| 标定方案 | p.3 \| p.4 |')
        self.assertEqual(page['links'], [])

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

    def test_one_secondary_example_does_not_promote_an_unrelated_project(self):
        self.write('knowledge/methods/direct.md', '---\ntitle: Recoil lifetime\n---\nRecoil lifetime\n')
        self.write('knowledge/sources/sample.md', 'A measurement of a lifetime in a different experiment.\n')
        self.write('knowledge/projects/map.md', 'Shape evolution [[sample]]\n')
        result = discover(self.root, query='recoil lifetime measurement')
        names = [p['path'] for p in result['pages']]
        self.assertIn('knowledge/sources/sample.md', names)
        self.assertNotIn('knowledge/projects/map.md', names)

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

    def test_review_attachment_does_not_inherit_article_key(self):
        _, article = self.paper()
        original = article.read_text().replace('0029-554X(70)90578-1', 'volume_12')
        article.write_text(original)
        self.write('raw/zotero/wiki-auto-generated.bib', r'@article{pub,doi={10.1016/volume\_12}}')
        for scope in ['parent-research-article', 'related-research-article']:
            with self.subTest(scope=scope):
                self.write('knowledge/sources/attachment.md',
                           original.replace('type: source', f'type: source\ndoi_scope: {scope}'))
                work, = find(self.root, doi='10.1016/volume_12', mode='cite')['works']
                self.assertEqual(work['citation_key'], 'pub')
                attachment, = find(self.root, path='knowledge/sources/attachment.md', mode='cite')['works']
                self.assertEqual(attachment['citation_status'], 'missing-key')
