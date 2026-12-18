import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import yaml

from system.scripts import wiki_citation_key as manager
from system.scripts import wiki_citation_io as bib


PUBLIC = dict(public=True, identity_verified=True, bibliography_verified=True,
              authors=['René Müller', 'A. Li'], year=2020, source_type='journal-article',
              title='Spectra & decay: 50% of #1_A', journal='A & B', volume='12',
              pages='17--23', doi='10.1234/test_1')


class CitationTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.sources = self.root / 'knowledge/sources'
        self.sources.mkdir(parents=True)
        self.path = self.root / 'raw/zotero/wiki-auto-generated.bib'
        self.path.parent.mkdir(parents=True)
        self.inbox = self.path.with_name('wiki-inbox.bib')
        self.inbox.write_bytes(b'private inbox')

    def source(self, name, **values):
        path = self.sources / (name + '.md')
        data = yaml.safe_dump({**PUBLIC, **values}, allow_unicode=True)
        path.write_text('---\n' + data + '---\n', encoding='utf-8')
        return path

    def update(self, **kwargs):
        return manager.maintain(self.root, self.path, True, **kwargs)

    def test_legacy_imprint_private_and_conflict(self):
        base = dict(PUBLIC, journal=None, volume=None, pages=None,
                    canonical_source='Journal of Tests 77 (2020), 10-12, published edition')
        self.source('legacy', **base)
        self.source('private', **dict(base, confidentiality='private', doi='10.1234/private'))
        self.source('conflict', **dict(base, volume='78', doi='10.1234/conflict'))
        result = self.update()
        self.assertEqual(len(result['added']), 1)
        fields = next(bib.parse_bib(self.path.read_text()))[2]
        self.assertEqual((fields['journal'], fields['volume'], fields['pages']),
                         ('Journal of Tests', '77', '10--12'))

    def test_cli_and_replay(self):
        source = self.source('a', citation_key='null', file='/home/user/private.pdf')
        before = source.read_bytes()
        self.source('b', doi='10.1234/test_2', title='Spectra & decay: 42% of #1_A')
        (self.root / 'draft.tex').write_text(r'\citep[see][2]{missing,local} % \cite{comment}')
        (self.root / 'draft.md').write_text('[@markdown]')
        (self.root / 'refs.bib').write_text('@misc{local,title={{Local}}}')

        def cli(action):
            return json.loads(subprocess.check_output([sys.executable, manager.__file__, action, '--root', self.root, '--full']))

        preview = cli('check')
        self.assertFalse(self.path.exists())
        self.assertEqual(preview['null_keys'], 1)
        self.assertEqual(preview['cited_unresolved_after'], ['markdown', 'missing'])
        self.assertEqual(len(preview['added']), 2)
        self.assertEqual(preview['added'], cli('update')['added'])
        first = self.path.read_bytes()
        self.assertFalse(cli('update')['written'])
        self.assertEqual(first, self.path.read_bytes())
        self.assertNotIn(b'/home', first)
        self.assertEqual(source.read_bytes(), before)
        self.assertEqual(self.inbox.read_bytes(), b'private inbox')

    def test_scoped_update_leaves_other_sources_and_manuscripts_out(self):
        self.source("one", citation_key="one")
        self.source("other", citation_key="two", doi="10.1234/other")
        (self.root / "draft.bib").write_text("broken")
        with patch.object(bib, "manuscript_keys", side_effect=AssertionError("unrelated manuscript")), \
                patch.object(bib, "read_sources", side_effect=AssertionError("all sources")):
            result = self.update(paths=["knowledge/sources/one.md"])
        self.assertEqual(result["added"], ["one"])
        self.assertNotIn("two", self.path.read_text())
        self.assertNotIn("historical_keys", result)
        self.assertFalse(self.update(paths=[])["written"])
        preview = manager.maintain(self.root, self.path)
        self.assertEqual(preview["added"], ["two"])
        self.assertEqual(preview["manuscript_errors"], {".bib": 1})

    def test_privacy_and_verification(self):
        for i, data in enumerate([dict(private=True), dict(public=False), dict(identity_verified=False),
                                  dict(source_type='internal-project'), dict(title='see /home/me/private.pdf'),
                                  dict(authors=['token=secret']), dict(year=None), dict(citation_key='../../bad'),
                                  dict(title=r'\input{secret}'), dict(bibliography_verified=False)]):
            self.source(str(i), **data)
        report = self.update()
        self.assertFalse(report['written'])
        self.assertNotIn('secret', json.dumps(report))

    def test_distinct_proceedings_chapters_and_verified_technical_title(self):
        for index in (1, 2):
            self.source(str(index), title=f'Chapter {index}', source_type='conference-proceedings-chapter',
                        booktitle='Conference volume', doi=f'10.1234/volume_{index}')
        self.source('spectrum', authors=['A. Author', 'et al.'], title='Internal conversion in nuclei')
        self.source('private', title='Internal conversion in private files', doi='10.1234/redacted')
        self.source('incomplete', source_type='conference-proceedings-chapter', doi='10.1234/no-volume')
        report = self.update()
        self.assertEqual(report['summary'], {'add': 3, 'unsafe-field': 1, 'missing-booktitle': 1})
        entries = list(bib.parse_bib(self.path.read_text()))
        chapters = [fields for _, kind, fields, _ in entries if kind == 'inproceedings']
        self.assertEqual([f['booktitle'] for f in chapters], ['Conference volume'] * 2)
        self.assertEqual(set.union(*(manager.identifiers(f) for f in chapters)),
                         {'doi:10.1234/volume_1', 'doi:10.1234/volume_2'})
        self.assertIn('A. Author and others', self.path.read_text())
        self.assertFalse(self.update()['written'])

    def test_legacy_and_conflicts(self):
        prior = '@book{legacy, title={{Old\n{nested}}}, year=1999}\n@article(other,doi="10.1234/test_1")\n'
        self.path.write_text(prior)
        self.source('a', citation_key='legacy')
        self.source('b', citation_key='alias')
        self.source('c', citation_key='bad', doi='10.1234/one')
        self.source('d', citation_key='bad', doi='10.1234/two')
        report = self.update()
        self.assertEqual(report['added'], ['alias'])
        self.assertIn(['alias', 'other'], report['aliases'])
        self.assertEqual(report['conflicts'], ['bad', 'legacy'])
        self.assertTrue(self.path.read_text().startswith(prior))
        self.assertFalse(self.update()['written'])

    def test_inline_citations_resolve_only_in_their_own_manuscript(self):
        manuscripts = self.root / 'manuscripts'
        section = manuscripts / 'section'
        section.mkdir(parents=True)
        (manuscripts / 'main.tex').write_text(
            r'\input{section/result}\input{refs.tex}\cite{shared,notDefined}')
        (section / 'result.tex').write_text(r'\cite{included}\input{../refs.tex}')
        (manuscripts / 'refs.tex').write_text(
            '\\bibitem[Example]{included}\n\\bibitem{shared}\n% \\bibitem{notDefined}\n')
        (manuscripts / 'other.tex').write_text(
            r'\newcommand{\sourcecite}[1]{\hyperref[bib-#1]{#1}}'
            r'\sourcecite{manual}\label{bib-manual}\cite{shared}')
        result = self.update()
        self.assertEqual(result['cited_in_local_bib'], ['included', 'manual'])
        self.assertEqual(result['cited_unresolved_after'], ['notDefined', 'shared'])
        self.assertFalse(result['written'])

    def test_catalog_and_published_version(self):
        catalog = self.root / 'catalog.json'
        catalog.write_text(json.dumps({'files': [dict(PUBLIC, source_type='preprint', doi=None,
                                                       arxiv='2101.12345v1', journal=None),
                                                 dict(PUBLIC, public=False), dict(PUBLIC, doi=None)]}))
        key, = self.update(catalog=[catalog])['added']
        self.assertFalse(self.update()['written'])
        self.source('article', arxiv='2101.12345v2', year=2022)
        self.assertEqual(self.update()['updated'], [key])
        self.assertIn('@article{' + key, self.path.read_text())
        self.assertFalse(self.update()['written'])

    def test_archive_validation(self):
        path = self.root / 'raw/article.xml'
        path.write_bytes(b'<article>10.1234/verified</article>')
        fields = {k: v for k, v in PUBLIC.items() if k not in ('identity_verified', 'bibliography_verified', 'public')}
        fields.update(title_original=fields['title'], raw_file='raw/article.xml', raw_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                      archive_required=True)
        for name in ('verified', 'mismatch', 'absent'):
            values = dict(fields, doi='10.1234/' + name)
            if name == 'mismatch':
                values['raw_sha256'] = '0' * 64
            data = yaml.safe_dump(values, allow_unicode=True)
            (self.sources / (name + '.md')).write_text('---\n' + data + '---\n')
        result = self.update()
        self.assertEqual(result['summary'], {'hash-mismatch': 1, 'unconfirmed-archive-identity': 1, 'add': 1})
        self.assertFalse(self.update()['written'])

    def test_ambiguous_publication(self):
        self.source('a', arxiv='2101.12345')
        self.source('b', arxiv='2101.12345v1', doi='10.1234/different')
        self.assertEqual(self.update()['summary'], {'identifier-conflict': 2})
        self.assertFalse(self.path.exists())

    def test_damage_and_concurrency(self):
        source = self.source('good')
        duplicate = '@misc{k, title={One}}\n@misc{k,title={Two}}'
        self.path.write_text(duplicate)
        self.assertEqual(self.update()['duplicate_bib_keys'], ['k'])
        self.assertEqual(self.path.read_text(), duplicate)
        self.path.write_text('@misc{bad,title={')
        with self.assertRaises(ValueError):
            self.update()
        self.path.write_text('% old')
        with bib.publication_lock(self.path), self.assertRaises(ValueError):
            self.update()
        with patch.object(bib.os, 'replace', side_effect=OSError), self.assertRaises(OSError):
            self.update()
        self.assertEqual(self.path.read_text(), '% old')
        with self.assertRaises(ValueError):
            bib.publish(self.path, b'% stale', b'new')
        self.assertEqual(self.path.read_text(), '% old')
        source.write_text('---\nauthors: [\n---\n')
        with self.assertRaises(ValueError):
            self.update()
        self.assertEqual(self.path.read_text(), '% old')
        self.assertEqual(set(self.path.parent.iterdir()), {self.inbox, self.path})

    @unittest.skipUnless(shutil.which('xelatex') and shutil.which('bibtex'), 'requires XeLaTeX and BibTeX')
    def test_compile(self):
        self.source('paper', citation_key='sample', source_type='preprint', doi=None, arxiv='2101.12345')
        self.update()
        self.source('paper', arxiv='2101.12345v2')
        self.assertEqual(self.update()['updated'], ['sample'])
        (self.root / 'paper.tex').write_text(r'''\documentclass{article}
\usepackage{fontspec}
\usepackage{natbib}
\begin{document}
\cite{sample}
\bibliographystyle{unsrtnat}
\bibliography{raw/zotero/wiki-auto-generated}
\end{document}
''')
        latex = ['xelatex', '-halt-on-error', '-no-shell-escape', 'paper.tex']
        for command in (latex, ['bibtex', 'paper'], latex, latex):
            result = subprocess.run(command, cwd=self.root, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stdout[-1000:])
        self.assertNotIn('undefined', (self.root / 'paper.log').read_text())
        bbl = (self.root / 'paper.bbl').read_text()
        for part in ('Müller', 'Spectra', r'50\%', '12', '17--23', r'10.1234/test\_1'):
            self.assertIn(part, bbl)
        self.assertIn(r'10.1234/test\_1', self.path.read_text())
