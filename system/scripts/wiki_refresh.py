#!/usr/bin/env python3
"""Durable, versioned updates for task files and explicit maintenance batches."""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3
import subprocess
import sys
import uuid

if __package__:
    from . import local_literature_archive as archive
else:
    import local_literature_archive as archive

COLLECTION = 'nuclear-knowledge'
CITATION_SCRIPT = str(Path(__file__).resolve().with_name('wiki_citation_key.py'))


def _home(root):
    home = root / archive.HOME
    if home.resolve() != home:
        raise ValueError('symlink in cache path')
    return home


@contextmanager
def _database(root, readonly=False):
    path = _home(root) / 'refresh.sqlite'
    if readonly and not path.exists():
        yield None
        return
    if not readonly:
        path.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(path.as_uri() + ('?mode=ro' if readonly else '?mode=rwc'), uri=True, timeout=10)
    try:
        if not readonly:
            db.executescript('''
                CREATE TABLE IF NOT EXISTS files(path TEXT PRIMARY KEY, stamp TEXT, version TEXT, token TEXT);
                CREATE TABLE IF NOT EXISTS tasks(path TEXT, kind TEXT, PRIMARY KEY(path,kind));
            ''')
            db.execute('BEGIN IMMEDIATE')
        yield db
        db.commit()
    finally:
        db.close()


def _roots(root):
    # Read only the catalogue header, even for a cold start on a large archive.
    path = _home(root) / 'catalog.json'
    roots = list(archive.DEFAULT_ROOTS)
    if path.exists():
        with path.open(encoding='utf-8-sig') as stream:
            header = stream.read(16384)
        match = re.search(r'"scan_roots"\s*:\s*', header)
        try:
            extra = json.JSONDecoder().raw_decode(header[match.end():])[0] if match else []
        except ValueError as exc:
            raise ValueError('incomplete catalogue header, run inventory') from exc
        roots.extend(extra)
    return list(dict.fromkeys(roots))


def _validate(root, name, roots):
    name = str(name).replace('\\', '/')
    path = Path(name)
    if (not path.parts or '..' in path.parts or path.is_absolute() or
            any(p.startswith('.') or p in archive.EXCLUDED for p in path.parts) or
            path.name.endswith(('~', '.part', '.tmp', '.crdownload', '.download'))):
        raise ValueError(f'invalid refresh path: {name}')
    if path.parts[0] == 'knowledge' and path.suffix == '.md':
        if (root / path).resolve() != root / path:
            raise ValueError('knowledge symlink')
    elif path.parts[0] == 'raw':
        archive.safe_path(root, path)
        if not any(path.is_relative_to(base) for base in roots):
            with _database(root, readonly=True) as db:
                if not db or not db.execute('SELECT 1 FROM files WHERE path=?', (path.as_posix(),)).fetchone():
                    raise ValueError(f'outside refresh scope: {name}')
    else:
        raise ValueError(f'outside refresh scope: {name}')
    if (root / path).is_dir():
        raise ValueError('file path required')
    return path.as_posix()


def _stamp(path):
    try:
        stat = path.lstat()
    except FileNotFoundError:
        return 'missing'
    return f'{stat.st_size}:{stat.st_mtime_ns}:{stat.st_ctime_ns}:{stat.st_ino}'


def _version(root, name, cached=None):
    path = root / name
    stamp = _stamp(path)
    if stamp == 'missing':
        return stamp, stamp
    if cached and cached.get('signature') == [int(s) for s in stamp.split(':')[:2]]:
        return stamp, cached['sha256']
    if path.resolve() != path or not path.is_file():
        raise ValueError(f'unsafe file: {name}')
    version = archive.digest(path)
    if stamp != _stamp(path):
        raise ValueError(f'unstable file: {name}')
    return stamp, version


def _kinds(name):
    if name.startswith('knowledge/'):
        yield 'lookup'
        yield 'qmd'
        yield 'embed'
    if name.startswith(('raw/', 'knowledge/sources/')):
        yield 'catalog'
    if name.startswith('knowledge/sources/') or Path(name).name == 'manifest.json':
        yield 'bib'


def _record(root, changes, baseline=None):
    queued = 0
    with _database(root) as db:
        for name, (stamp, version) in changes.items():
            row = db.execute('SELECT version,token FROM files WHERE path=?', (name,)).fetchone()
            if baseline is not None and (row and row[1]) != baseline.get(name):
                continue  # another notifier won during the scan
            if row and row[0] == version:
                db.execute('UPDATE files SET stamp=? WHERE path=?', (stamp, name))
                continue
            db.execute('INSERT OR REPLACE INTO files VALUES (?,?,?,?)',
                       (name, stamp, version, uuid.uuid4().hex))
            db.executemany('INSERT OR IGNORE INTO tasks VALUES (?,?)',
                           [(name, kind) for kind in _kinds(name)])
            queued += 1
    return queued


def notify(root, paths):
    """Queue the current bytes (or deletion) of repository-relative files."""
    root = Path(root).resolve()
    roots = _roots(root)
    if isinstance(paths, (str, Path)):
        paths = [paths]
    names = {_validate(root, path, roots) for path in paths}
    changes = {name: _version(root, name) for name in names}
    return {'queued': _record(root, changes)}


def _discover(root, dry_run):
    with _database(root, readonly=True) as db:
        rows = list(db.execute('SELECT path,stamp,token FROM files')) if db else []
    known = {name: stamp for name, stamp, token in rows}
    tokens = {name: token for name, stamp, token in rows}
    changes = {}
    with ThreadPoolExecutor(16) as pool:
        names = set(archive.scan_tree(root, ['knowledge', *_roots(root)], pool))
        paths = sorted(names | known.keys())
        stamps = pool.map(_stamp, (root / name for name in paths))
        modified = [name for name, stamp in zip(paths, stamps)
                    if not (stamp + ':').startswith(known.get(name, 'unknown') + ':')]
        if dry_run:
            return modified
        cached = {}
        if not known:
            catalog = archive.load_catalog(root) or {}
            cached = {a['path']: a for work in catalog.get('works', []) for a in work['artifacts']}
        def read(name):
            try:
                return _version(root, name, cached.get(name))
            except (FileNotFoundError, ValueError):
                return None  # moved, unsafe or still being written
        for name, version in zip(modified, pool.map(read, modified)):
            if version is not None:
                changes[name] = version
    if changes:
        _record(root, changes, tokens)
    return modified


def _pending(root, selected=None, kinds=None):
    tasks = {}
    with _database(root, readonly=True) as db:
        if db:
            sql = 'SELECT kind,path,token FROM tasks JOIN files USING(path) WHERE 1'
            params = []
            if selected is not None:
                sql += ' AND path IN (SELECT value FROM json_each(?))'
                params.append(json.dumps(sorted(selected)))
            if kinds is not None:
                sql += ' AND kind IN (SELECT value FROM json_each(?))'
                params.append(json.dumps(kinds))
            for kind, name, token in db.execute(sql, params):
                tasks.setdefault(kind, {})[name] = token
    return tasks


def _counts(root):
    with _database(root, readonly=True) as db:
        return dict(db.execute('SELECT kind,count(*) FROM tasks GROUP BY kind')) if db else {}


def _ack(root, kind, batch):
    with _database(root) as db:
        db.executemany('''DELETE FROM tasks WHERE kind=? AND path=?
            AND EXISTS(SELECT 1 FROM files WHERE path=tasks.path AND token=?)''',
                       [(kind, name, token) for name, token in batch.items()])


def _command(root, args, timeout=300):
    result = subprocess.run(args, cwd=root, text=True, capture_output=True, timeout=timeout)
    if result.returncode:
        raise RuntimeError(result.stderr[-500:] or f'{args[0]} failed ({result.returncode})')
    return result.stdout


def _collection(root):
    info = _command(root, ['qmd', 'collection', 'show', COLLECTION], 15)
    fields = {key.strip(): value.strip() for key, value in
              (line.split(':', 1) for line in info.splitlines() if ':' in line)}
    if fields.get('Path') != str(root / 'knowledge') or fields.get('Pattern') != '**/*.md':
        raise ValueError('QMD collection root or pattern mismatch')
    collections = _command(root, ['qmd', 'collection', 'list'], 15)
    if re.findall(r'qmd://([^/]+)/', collections) != [COLLECTION]:
        raise ValueError('qmd update would touch other collections')


def _qmd(root, batch):
    _collection(root)
    _command(root, ['qmd', 'update'])
    status = _command(root, ['qmd', 'status'], 15)
    path = Path(re.search(r'(?m)^Index:\s+(.+)$', status).group(1))
    db = sqlite3.connect(path.as_uri() + '?mode=ro', uri=True)
    try:
        with _database(root, readonly=True) as queue:
            for name, token in batch.items():
                version = queue.execute("SELECT version FROM files WHERE path=? AND token=?",
                                        (name, token)).fetchone()
                actual = db.execute("SELECT hash FROM documents WHERE collection=? AND path=? AND active=1",
                                    (COLLECTION, name.removeprefix('knowledge/'))).fetchone()
                if not version or (actual[0] if actual else 'missing') != version[0]:
                    raise ValueError(f'QMD hash mismatch: {name}')
    finally:
        db.close()


def _lookup(root, batch):
    if __package__:
        from . import wiki_lookup
    else:
        import wiki_lookup
    wiki_lookup.update_index(root, paths=batch)


def _track_members(root, catalogue):
    """Also observe previously unregistered attachments outside the scan roots."""
    with ThreadPoolExecutor(12) as pool:
        manifests = catalogue.get('source_manifests', [])
        versions = list(pool.map(lambda name: _version(root, name), manifests))

    def members():
        for name, (stamp, version) in zip(manifests, versions):
            yield name, stamp, version, catalogue['generation']
        for work in catalogue['works']:
            for item in work['artifacts']:
                version = stamp = 'missing'
                if item['exists']:
                    stamp = ':'.join(map(str, item['signature']))
                    version = item['sha256']
                yield item['path'], stamp, version, catalogue['generation']
    with _database(root) as db:
        db.executemany('INSERT OR IGNORE INTO files VALUES (?,?,?,?)', members())


def _catalog(root, batch, *, full=False):
    with _database(root, readonly=True) as db:
        versions = {}
        if db:
            for name, token in batch.items():
                row = db.execute('SELECT version FROM files WHERE path=? AND token=?', (name, token)).fetchone()
                if row:
                    versions[name] = row[0]
    if len(versions) != len(batch):
        raise ValueError('catalogue batch superseded during refresh')
    for name in batch:
        path = root / name
        if path.name == 'manifest.json' and path.exists():
            archive.load_json(archive.safe_path(root, name), {})
    def validate(old, catalogue):
        prior_bad = {item['path'] for work in old.get('works', []) for item in work['artifacts']
                     if item['readability'] == 'unreadable' and versions.get(item['path']) == item['sha256']}
        for warning in catalogue['warnings']:
            if warning.get('kind') == 'source-parse' and warning.get('source') in batch:
                raise ValueError(f"incomplete source: {warning['source']}")
        for work in catalogue['works']:
            for item in work['artifacts']:
                if item['path'] not in batch:
                    continue
                if versions[item['path']] != (item['sha256'] if item['exists'] else 'missing'):
                    raise ValueError(f"artifact changed during refresh: {item['path']}")
                if item['readability'] == 'unreadable' and item['path'] not in prior_bad:
                    raise ValueError(f"unreadable artifact: {item['path']}")

    if full:
        catalogue = archive.inventory(root, changed=versions, validate=validate)
    else:
        catalogue = archive.update_catalog(root, versions, validate=validate)
    _track_members(root, catalogue)
    return catalogue['generation']


def _maintain_bib(root, batch, *, full=False):
    args = [sys.executable, CITATION_SCRIPT, 'update', '--root', '.']
    flags = ('public', 'identity_verified', 'bibliography_verified')
    if full:
        args.append('--full')
    for name in sorted(batch):
        if name.startswith('knowledge/sources/') and (root / name).is_file() and not full:
            args.extend(['--source', name])
            continue
        if not name.startswith('raw/') or Path(name).name != 'manifest.json':
            continue
        path = archive.safe_path(root, name)
        payload = archive.load_json(path, {})
        rows = payload.get('files') if isinstance(payload, dict) else None
        if isinstance(rows, list) and any(
                isinstance(row, dict) and all(row.get(flag) is True for flag in flags)
                for row in rows):
            # The exporter rechecks each member, including mixed manifests.
            args.extend(['--catalog', name])
    if full or '--catalog' in args or '--source' in args:
        _command(root, args, 1800)


def _spawn(root, action):
    options = {'start_new_session': True} if os.name != 'nt' else {
        'creationflags': subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP}
    return subprocess.Popen([sys.executable, str(Path(__file__).resolve()), action, '--root', str(root)],
                            cwd=root, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                            stderr=subprocess.DEVNULL, **options)


def _batch_id(batch):
    return hashlib.sha256(json.dumps(batch, sort_keys=True).encode()).hexdigest()


def _vector_count(root):
    status = _command(root, ['qmd', 'status'], 60)
    match = re.search(r'Pending:\s+(\d+)', status)
    if match:
        return int(match[1])
    if re.search(r'Total:\s+\d+ files indexed', status) and 'Pending:' not in status:
        return 0
    raise ValueError('unrecognized QMD embedding status')


def _embedding_ready(root, batch, *, retry=False):
    status = archive.load_json(_home(root) / 'embed-status.json', {})
    if not retry and status.get('blocked_batch') == _batch_id(batch):
        return False
    try:
        with archive.process_lock(_home(root) / 'embed.lock'):
            return True
    except RuntimeError:
        return False


def _embed(root, *, retry=False):
    home = _home(root)
    status = home / 'embed-status.json'
    with archive.process_lock(home / 'embed.lock'):
        pending = _pending(root)
        batch = pending.get('embed')
        if not batch or pending.get('qmd'):
            return {'pending': len(batch or {})}
        batch_id = _batch_id(batch)
        if not retry and archive.load_json(status, {}).get('blocked_batch') == batch_id:
            return {'pending': len(batch), 'status': 'blocked'}
        report = {'batch': batch_id, 'rounds': 0}
        try:
            _collection(root)
            remaining = _vector_count(root)
            while remaining:
                report.update(rounds=report['rounds'] + 1, before=remaining, started=archive.now())
                archive.atomic_json(status, report)
                # QMD can exit successfully after its own model session expires.
                # A strictly decreasing count bounds retries even in that case.
                try:
                    _command(root, ['qmd', 'embed', '-c', COLLECTION], 86400)
                except RuntimeError as exc:
                    report['last_command_error'] = str(exc)
                after = _vector_count(root)
                report.update(after=after, checked=archive.now())
                if after >= remaining:
                    raise RuntimeError(f'no embedding progress ({remaining} -> {after})')
                remaining = after
                if remaining and _pending(root).get('qmd'):
                    archive.atomic_json(status, report)
                    return {'pending': len(batch), 'status': 'awaiting text index'}
            _ack(root, 'embed', batch)
            archive.atomic_json(status, dict(report, completed=archive.now()))
        except Exception as exc:
            archive.atomic_json(status, dict(report, blocked_batch=batch_id,
                                             error=str(exc), time=archive.now()))
            raise
    return {'pending': len(_pending(root).get('embed', {}))}


def _drain(root, maintain=False, *, retry=False, selected=None, full=False, qmd=False, qmd_only=False):
    # An explicit bibliography operation must survive a concurrent observer.
    with archive.process_lock(_home(root) / 'reconcile.lock', wait=maintain):
        pending = _pending(root, selected, ['qmd', 'embed'] if qmd_only else None)
        done = []
        errors = {}
        for kind in ('lookup', 'qmd', 'embed', 'catalog', 'bib'):
            batch = pending.get(kind, {})
            if not batch and not (full and kind in ('catalog', 'bib', 'lookup')):
                continue
            if kind in ('qmd', 'embed') and not (full or qmd):
                continue
            if kind == 'bib' and (not maintain or 'catalog' in errors):
                continue
            try:
                if kind == 'lookup':
                    _lookup(root, None if full else batch)
                elif kind == 'qmd':
                    _qmd(root, batch)
                elif kind == 'embed':
                    if 'qmd' not in errors and _embedding_ready(root, batch, retry=retry):
                        _spawn(root, '_retry_embed' if retry else '_embed')
                    continue  # only the vector worker acknowledges this batch
                elif kind == 'catalog':
                    _catalog(root, batch, full=full)
                else:
                    _maintain_bib(root, batch, full=full)
                _ack(root, kind, batch)
                done.append(kind)
            except Exception as exc:
                errors[kind] = str(exc)
        result = {'completed': done, 'errors': errors, 'pending': _counts(root)}
        archive.atomic_json(_home(root) / 'refresh-status.json', result)
        return result


def reconcile(root, *, dry_run=False, maintain=False, paths=(), full=False, qmd=False, pending=False):
    """Process a literal task batch, the notification queue, or an explicit inventory."""
    root = Path(root).resolve()
    selected = None
    if (full and paths) or (pending and (full or paths)):
        raise ValueError('choose task paths, --pending or --full')
    if full:
        changed = _discover(root, dry_run)
    elif paths:
        roots = _roots(root)
        selected = {_validate(root, path, roots) for path in paths}
        changes = {name: _version(root, name) for name in selected}
        with _database(root, readonly=True) as db:
            changed = [name for name, (_, version) in changes.items()
                       if not db or db.execute('SELECT version FROM files WHERE path=?',
                                               (name,)).fetchone() != (version,)]
        if not dry_run:
            _record(root, changes)
    else:
        changed = []
    if dry_run:
        return {'dry_run': True, 'changes': len(changed), 'paths': changed[:20],
                'embedding': archive.load_json(_home(root) / 'embed-status.json', {}),
                'pending': _counts(root)}
    if not (full or paths or pending or qmd):
        return {'changes': 0, 'completed': [], 'errors': {}, 'pending': _counts(root)}
    result = _drain(root, maintain, retry=True, selected=selected, full=full, qmd=qmd,
                    qmd_only=qmd and not (paths or full or pending))
    return {'changes': len(changed), **result}


def wake(root):
    """Wake pending local lookup tasks once, without polling the whole vault."""
    root = Path(root).resolve()
    if not _counts(root).get('lookup'):
        return {'queued': 0}
    return {'pid': _spawn(root, '_watch').pid}


def _watch(root):
    batch = _pending(root, kinds=['lookup']).get('lookup', {})
    if batch:
        _lookup(root, batch)
        _ack(root, 'lookup', batch)
    return {'lookup': len(batch)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['notify', 'reconcile', 'wake', '_watch', '_drain', '_embed', '_retry_embed'])
    parser.add_argument('--root', type=Path, default=Path.cwd())
    parser.add_argument('--dry-run', action='store_true', help='Report detected changes without writing')
    parser.add_argument('--maintain-bib', action='store_true',
                        help='Run the citation updater for an authorized maintenance batch')
    parser.add_argument('--full', action='store_true', help='discover all roots and rebuild the full catalogue')
    parser.add_argument('--pending', action='store_true', help='process the entire notification backlog')
    parser.add_argument('--qmd', action='store_true', help='flush queued QMD collection updates and embeddings')
    parser.add_argument('paths', nargs='*')
    args = parser.parse_intermixed_args()
    root = args.root.resolve()
    try:
        if args.action != 'reconcile' and (args.dry_run or args.maintain_bib or args.full or args.qmd or args.pending):
            raise ValueError('refresh options require reconcile')
        if args.maintain_bib and not (args.paths or args.pending or args.full or args.dry_run):
            raise ValueError('choose source paths, --pending or --full for bibliography maintenance')
        if args.action == 'notify' and not args.paths:
            raise ValueError('notify requires paths')
        if args.paths and args.action not in ('notify', 'reconcile'):
            raise ValueError('paths are only accepted for notify and reconcile')
        if args.action == 'notify':
            result = notify(root, args.paths)
        elif args.action == '_retry_embed':
            result = _embed(root, retry=True)
        elif args.action == 'reconcile':
            result = reconcile(root, dry_run=args.dry_run, maintain=args.maintain_bib,
                               paths=args.paths, full=args.full, qmd=args.qmd, pending=args.pending)
        else:
            result = {'wake': wake, '_watch': _watch, '_drain': _drain, '_embed': _embed}[args.action](root)
    except Exception as exc:
        result = {'errors': {args.action: str(exc)}}
    print(json.dumps(result, ensure_ascii=False))
    return int(bool(result.get('errors')))


if __name__ == '__main__':
    sys.exit(main())
