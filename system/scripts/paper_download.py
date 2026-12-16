"""Shared preflight for Wiki paper downloaders. Import catalogue APIs only on use."""
from __future__ import annotations

import hashlib
import os
import re
import time
from contextlib import contextmanager
from importlib import import_module
from pathlib import Path


def wiki_module(name):
    return import_module('.' + name, __package__) if __package__ else import_module(name)


@contextmanager
def work_lock(root: Path, identity: str):
    # Keep the inode stable. Closing the handle releases the lock even after a crash.
    directory = root / 'tmp/runs/paper-download'
    directory.mkdir(parents=True, exist_ok=True)
    key = re.sub(r'v\d+$', '', identity) if identity.startswith('arxiv:') else identity
    path = directory / hashlib.sha256(key.encode()).hexdigest()
    with path.with_suffix('.lock').open('a+b') as stream:
        if os.name == 'nt':
            import msvcrt
            import errno
            while True:
                try:
                    msvcrt.locking(stream.fileno(), msvcrt.LK_NBLCK, 1)
                    break
                except OSError as exc:
                    if exc.errno != errno.EACCES:
                        raise
                    time.sleep(0.1)
        else:
            import fcntl
            fcntl.flock(stream, fcntl.LOCK_EX)
        yield directory / (hashlib.sha256(identity.encode()).hexdigest() + '.json')


def normalized(value):
    return ' '.join(re.findall(r'\w+', str(value or '').casefold()))


def matches(work, doi, arxiv, title, authors):
    if work.get('status') != 'found-usable' or work.get('role') != 'main':
        return False
    basis = str(work.get('match_basis', '')).lower()
    if re.search('reference|mention|lead|candidate|conflict|unverified', basis):
        return False
    edition = str(work.get('actual_edition') or work.get('edition') or '').lower()
    version = str(work.get('arxiv_version') or work.get('version') or '').lower()
    if not edition or edition == 'unknown':
        edition = version
    local_doi = re.sub(r'^(?:https?://(?:dx\.)?doi.org/|doi:\s*)', '', str(work.get('doi') or '').lower())
    if arxiv:
        local = str(work.get('arxiv') or work.get('arxiv_id') or '').lower().removeprefix('arxiv:')
        if re.fullmatch(r'v?\d+', version):
            suffix = 'v' + version.removeprefix('v')
            if not re.search(r'v\d+$', local):
                local += suffix
            elif not local.endswith(suffix):
                return False
        return local == arxiv and edition not in ('published', 'version-of-record', 'accepted')
    if re.search(r'preprint|accepted|arxiv|manuscript|^v\d+$', edition):
        return False
    if local_doi and local_doi != 'unknown':
        return local_doi == doi
    # A title-only search can also return papers that cite the target.
    local_authors = work.get('authors')
    return bool(normalized(title) and authors and isinstance(local_authors, list)
                and normalized(title) == normalized(work.get('title'))
                and list(map(normalized, authors)) == list(map(normalized, local_authors))
                and edition in ('published', 'version-of-record'))


def source_details(root, work):
    # The index normalizes away arXiv revisions and may omit the author list.
    source = (root / (work.get('source') or '')).resolve()
    if not source.is_relative_to(root / 'knowledge/sources') or not source.is_file():
        return work
    metadata, _ = wiki_module('local_literature_archive').source_metadata(source)
    details = dict(work)
    if not work.get('authors'):
        details['authors'] = metadata.get('authors')
    original = str(metadata.get('arxiv') or '').lower().removeprefix('arxiv:')
    if original and re.sub(r'v\d+$', '', original) == work.get('arxiv'):
        details['arxiv'] = original
    return details


def local_pdf(root, *, doi='', arxiv='', title='', authors=(), expected_sha256=''):
    wiki_lookup = wiki_module('wiki_lookup')
    archive = wiki_module('local_literature_archive')
    searches = []
    if arxiv or doi:
        searches.append({'arxiv': arxiv} if arxiv else {'doi': doi})
    if title and authors:
        searches.append({'query': title + ' ' + authors[0]})
    for params in searches:
        for work in wiki_lookup.find(root, **params)['works']:
            if work.get('status') == 'candidate-not-checked' and work.get('source'):
                if normalized(title) != normalized(work.get('title')):
                    continue
                checked = wiki_lookup.find(root, path=work['source'], mode='cite')['works']
                if not checked:
                    continue
                work = checked[0]
            if arxiv or (authors and not work.get('doi')):
                work = source_details(root, work)
            if not matches(work, doi, arxiv, title, authors):
                continue
            try:
                path = archive.safe_path(root, work.get('path') or '')
            except ValueError:
                continue
            if path.suffix.lower() != '.pdf' or not path.is_file():
                continue
            with path.open('rb') as stream:
                if stream.read(5) != b'%PDF-':
                    continue
                stream.seek(max(0, path.stat().st_size - 1024))
                if b'%%EOF' not in stream.read():
                    continue
            sha = archive.digest(path)
            if expected_sha256 and sha != expected_sha256:
                continue
            if work.get('sha256') not in (None, '', 'unknown', sha):
                continue
            return {**work, 'path': path.relative_to(root).as_posix(), 'sha256': sha}
    return None


def notify_archive(root, paths):
    archived = [path.relative_to(root).as_posix() for path in paths if path.is_relative_to(root / 'raw')]
    if archived:
        wiki_module('wiki_refresh').notify(root, archived)
