import json
from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import sqlite3
import sys
import tempfile
import unittest
from unittest.mock import patch

from system.scripts import wiki_refresh as refresh

archive = refresh.archive


class RefreshTests(unittest.TestCase):
    def setUp(self):
        base = Path(__file__).resolve().parents[2] / 'tmp'
        base.mkdir(exist_ok=True)
        temp = tempfile.TemporaryDirectory(dir=base)
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.home = self.root / archive.HOME
        self.paper = self.root / 'raw/papers/example.txt'
        self.paper.parent.mkdir(parents=True)
        self.source = self.root / 'knowledge/sources/example.md'
        self.source.parent.mkdir(parents=True)
        for method in ('_lookup', '_qmd', '_spawn'):
            mock = patch.object(refresh, method)
            setattr(self, method, mock.start())
            self.addCleanup(mock.stop)

    def source_page(self):
        self.source.write_text('---\ntitle: Example\ndoi: 10.1234/example\narxiv: 2101.00001\n'
                               'raw_file: raw/papers/example.txt\n---\nExample\n')

    def test_dry_run_and_path_boundaries(self):
        self.paper.write_text('one')
        self.assertEqual(refresh.reconcile(self.root, dry_run=True)['changes'], 1)
        self.assertFalse(self.home.exists())
        (self.root / 'knowledge/link.md').symlink_to(self.paper)
        for bad in ('../knowledge/x.md', 'raw/personal/x.pdf', '/raw/papers/x', 'system/x.md',
                    'knowledge/link.md', 'raw/papers/file.part', 'raw/zotero/wiki-inbox.bib'):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                refresh.notify(self.root, [bad])

    def test_versions_and_failed_components(self):
        self.source_page()
        self.paper.write_text('one')
        name = 'raw/papers/example.txt'
        self.assertEqual(refresh.notify(self.root, [name, name])['queued'], 1)
        self.assertEqual(refresh.notify(self.root, name)['queued'], 0)
        self._qmd.side_effect = RuntimeError('offline')
        status = refresh.reconcile(self.root)
        self.assertEqual(status['completed'], ['lookup', 'catalog'])
        self.assertEqual(status['pending'], {'qmd': 1, 'embed': 1, 'bib': 2})
        self._lookup.assert_called_once_with(self.root)
        self._qmd.side_effect = None
        self.assertEqual(refresh.reconcile(self.root)['completed'], ['qmd'])
        self._spawn.assert_called_once_with(self.root, '_retry_embed')
        with patch.object(refresh, '_command', return_value='') as command:
            refresh.reconcile(self.root, maintain=True)
            command.assert_called_once_with(self.root, [sys.executable, refresh.CITATION_SCRIPT,
                                                       'update', '--root', '.'], 1800)
        self.assertEqual(set(refresh._pending(self.root)), {'embed'})

    def test_event_during_update_and_two_writers(self):
        self.source_page()
        def edit(root):
            self.source.write_text(self.source.read_text() + 'change')
            refresh.notify(root, ['knowledge/sources/example.md'])
        self._lookup.side_effect = edit
        with archive.writer(self.root):
            first = refresh.reconcile(self.root)
        self.assertIn('catalog', first['errors'])
        self.assertIn('lookup', first['pending'])
        self._lookup.side_effect = None
        self.assertIn('catalog', refresh.reconcile(self.root)['completed'])
        with archive.process_lock(self.home / 'reconcile.lock'):
            with self.assertRaisesRegex(RuntimeError, 'locked'):
                refresh.reconcile(self.root)

    def test_two_simultaneous_notifiers_and_same_length_rewrite(self):
        self.paper.write_text('one')
        name = 'raw/papers/example.txt'
        with ThreadPoolExecutor(2) as pool:
            results = list(pool.map(lambda _: refresh.notify(self.root, name), range(2)))
        self.assertEqual(sum(result['queued'] for result in results), 1)
        refresh.reconcile(self.root)
        self.paper.write_text('two')
        self.assertEqual(refresh.notify(self.root, name)['queued'], 1)
        refresh.reconcile(self.root)
        self.assertEqual(archive.load_catalog(self.root)['works'][0]['artifacts'][0]['sha256'],
                         archive.digest(self.paper))

    def test_notify_wakes_only_new_project_events(self):
        name = 'raw/papers/example.txt'
        self.paper.write_text('isolated')
        with patch.object(refresh, 'wake') as wake:
            refresh.notify(self.root, name)
            wake.assert_not_called()
            with patch.object(refresh, 'PROJECT_ROOT', self.root):
                self.paper.write_text('new')
                self.assertEqual(refresh.notify(self.root, name)['queued'], 1)
                self.assertEqual(refresh.notify(self.root, name)['queued'], 0)
                wake.assert_called_once_with(self.root)

    def test_only_knowledge_and_vector_retry(self):
        page = self.root / 'knowledge/index.md'
        page.write_text('Knowledge')
        self.assertEqual(refresh.reconcile(self.root)['completed'], ['lookup', 'qmd'])
        self.assertFalse((self.home / 'catalog.json').exists())
        with patch.object(refresh, '_collection'), patch.object(refresh, '_command') as command:
            command.side_effect = ['Pending: 5', '', 'Pending: 3', '', 'Pending: 3']
            with self.assertRaisesRegex(RuntimeError, 'no embedding progress'):
                refresh._embed(self.root)
            self.assertIn('embed', refresh._pending(self.root))
            self.assertEqual(command.call_count, 5)
            self.assertEqual(refresh._embed(self.root)['status'], 'blocked')
            self.assertEqual(command.call_count, 5)
            self._spawn.reset_mock()
            refresh._drain(self.root)
            self._spawn.assert_not_called()
            with archive.process_lock(self.home / 'embed.lock'):
                refresh.reconcile(self.root)
                self._spawn.assert_not_called()
            command.side_effect = ['Pending: 3', '', 'Pending: 1', '', 'Total: 1 files indexed']
            self.assertEqual(refresh._embed(self.root, retry=True)['pending'], 0)

    def test_source_linked_member_outside_default_roots(self):
        attach = self.root / 'raw/extra/new.txt'
        attach.parent.mkdir()
        attach.write_text('first')
        self.source_page()
        self.source.write_text(self.source.read_text().replace('raw/papers/example.txt', 'raw/extra/new.txt'))
        refresh.reconcile(self.root)
        self.assertEqual(refresh.reconcile(self.root, dry_run=True)['changes'], 0)
        attach.write_text('different')
        self.assertEqual(refresh.reconcile(self.root)['completed'], ['catalog'])
        self.assertEqual(archive.load_catalog(self.root)['works'][0]['artifacts'][0]['sha256'],
                         archive.digest(attach))

    def test_verified_manifest_scope_and_opt_in(self):
        public = dict(public=True, identity_verified=True, bibliography_verified=True)
        changed = []
        for folder, rows in [('yes', [public, dict(public, public=False)]),
                             ('string', [dict(public, public='true')]),
                             ('missing', [{'public': True}]), ('outside', [public])]:
            name = f'raw/papers/{folder}/manifest.json'
            path = self.root / name
            path.parent.mkdir()
            path.write_text(json.dumps({'files': rows}))
            if folder != 'outside':
                changed.append(name)
        refresh.notify(self.root, changed)
        with patch.object(refresh, '_command') as command:
            refresh._drain(self.root)
            command.assert_not_called()
            refresh._drain(self.root, maintain=True)
            command.assert_called_once_with(self.root, [sys.executable, refresh.CITATION_SCRIPT,
                                            'update', '--root', '.', '--catalog', changed[0]], 1800)

    def test_collection_boundaries(self):
        info = f'  Path:     {self.root}/knowledge\n  Pattern:  **/*.md\n'
        with patch.object(refresh, '_command', side_effect=[info, '(qmd://nuclear-knowledge/)']):
            refresh._collection(self.root)
        with patch.object(refresh, '_command', return_value=info.replace('knowledge', 'raw')):
            with self.assertRaises(ValueError):
                refresh._collection(self.root)

    def test_incremental_matches_full_and_keeps_old_paths(self):
        custom = self.root / 'raw/extra'
        custom.mkdir()
        (custom / 'test.txt').write_text('custom')
        archive.inventory(self.root, ['raw/extra'])
        self.paper.write_text('one')
        self.source_page()
        refresh.reconcile(self.root)
        old = archive.load_catalog(self.root)
        self.assertIn('raw/extra', old['scan_roots'])
        self.assertTrue(set(archive.DEFAULT_ROOTS).issubset(old['scan_roots']))
        self.paper.rename(self.paper.with_name('renamed.txt'))
        refresh.reconcile(self.root)
        data = archive.load_catalog(self.root)
        self.assertEqual(data['works'], archive.inventory(self.root)['works'])
        self.assertEqual(data['refresh']['files_reextracted'], 1)
        work = next(w for w in data['works'] if w['sources'])
        self.assertEqual(work['id'], next(w['id'] for w in old['works'] if w['sources']))
        self.assertEqual({a['exists'] for a in work['artifacts']}, {True, False})

    def test_interrupted_manifest_and_failed_publish(self):
        self.paper.write_text('one')
        refresh.reconcile(self.root)
        old = archive.load_catalog(self.root)
        manifest = self.paper.with_name('manifest.json')
        manifest.write_text('{')
        self.assertIn('catalog', refresh.reconcile(self.root)['errors'])
        manifest.write_text('{"files": []}')
        with patch.object(archive, 'rebuild_sqlite', side_effect=sqlite3.Error('full')):
            self.assertIn('catalog', refresh.reconcile(self.root)['errors'])
        self.assertEqual(old, archive.load_catalog(self.root))
        self.assertIn('catalog', refresh.reconcile(self.root)['completed'])

    def test_json_switch_failure_rolls_back_index_and_managed_lock_recovers(self):
        self.paper.write_text('original')
        refresh.reconcile(self.root)
        old = archive.load_catalog(self.root)
        self.paper.write_text('revised')
        replace = os.replace

        def fail_commit(source, target):
            if Path(target) == self.home / 'catalog.json':
                raise OSError('interrupted')
            replace(source, target)

        with patch.object(archive.os, 'replace', side_effect=fail_commit):
            self.assertIn('catalog', refresh.reconcile(self.root)['errors'])
        self.assertEqual(old, archive.load_catalog(self.root))
        with sqlite3.connect(self.home / 'index.sqlite') as db:
            self.assertEqual((old['generation'],), db.execute('SELECT value FROM generation').fetchone())
        (self.home / 'write.lock').write_text(json.dumps({'guard': 'catalogue.guard'}))
        self.assertIn('catalog', refresh.reconcile(self.root)['completed'])

    def test_external_observation_and_expiration(self):
        refresh.wake(self.root)
        self._spawn.assert_called_once_with(self.root, '_watch')
        def copy_then_expire(delay):
            if not self.paper.exists():
                self.paper.write_text('external')
            else:
                archive.atomic_json(self.home / 'wake.json', {'expires': 0})
        with patch.object(refresh.time, 'sleep', side_effect=copy_then_expire):
            self.assertEqual(refresh._watch(self.root)['status'], 'expired')
        self.assertIn('raw/papers/example.txt', refresh._pending(self.root)['catalog'])
