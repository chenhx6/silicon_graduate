#!/usr/bin/env python3
"""Retrieve one declared public archival PDF with capped HTTP Range requests."""
import hashlib
import io
import json
import re
import tempfile
import zipfile
from contextlib import nullcontext
from pathlib import Path

import requests

if __package__:
    from . import paper_download
elif Path(__file__).with_name('paper_download.py').is_file():
    import paper_download
else:
    paper_download = None

ROOT = Path(__file__).resolve().parents[2]
RUN = ROOT / 'outputs/learning-daily/20261019-DAY17-linear-polarization-paq-compton-run-01'
DEST = ROOT / 'tmp/day17-bethge1966'
URL = 'https://edmond.mpg.de/api/access/datafile/200989'
SIZE = 50086033062
DOI = '10.1515/zna-1966-0727'
# Exact ZIP member recorded in knowledge/sources/bethge-1966-heavy-ion-stopping-charge-states.md.
MEMBER_SHA = '1b0d51590cd0341ac4fa3a496c81252572740d13ea66ee2612f6fbb6ac0ec6d6'


class PublicRangeReader(io.RawIOBase):
    def __init__(self):
        self.position = 0
        self.total = 0
        self.requests = []

    def seekable(self):
        return True

    def readable(self):
        return True

    def tell(self):
        return self.position

    def seek(self, offset, whence=0):
        self.position = offset + (0 if whence == 0 else self.position if whence == 1 else SIZE)
        if not 0 <= self.position <= SIZE:
            raise ValueError('invalid seek')
        return self.position

    def read(self, n=-1):
        if n < 0:
            n = SIZE - self.position
        n = min(n, SIZE - self.position)
        if n == 0:
            return b''
        if n > 8_000_000 or self.total + n > 32_000_000 or len(self.requests) >= 24:
            raise ValueError('bounded range budget exceeded')
        start, end = self.position, self.position + n - 1
        with requests.get(URL, headers={'Range': f'bytes={start}-{end}'},
                          stream=True, timeout=45) as response:
            # A server ignoring Range must be closed before its large body is read.
            if response.status_code != 206:
                raise ValueError(f'Range not honored: {response.status_code}')
            expected = f'bytes {start}-{end}/{SIZE}'
            if response.headers.get('Content-Range') != expected:
                raise ValueError('unexpected content range')
            data = response.raw.read(n + 1)
            if len(data) != n:
                raise ValueError('range length mismatch')
        self.position += n
        self.total += n
        self.requests.append({'range': expected, 'bytes': n,
                              'sha256': hashlib.sha256(data).hexdigest()})
        return data


def main():
    lock = paper_download.work_lock(ROOT, 'doi:' + DOI) if paper_download else nullcontext()
    with lock:
        retrieve_member()


def retrieve_member():
    out = DEST / 'bethge1966-archive.pdf'
    RUN.mkdir(parents=True, exist_ok=True)
    reader = PublicRangeReader()
    receipt = {'url': URL, 'dataset_doi': '10.17617/3.GRUJYR',
               'archive_size': SIZE, 'full_archive_downloaded_or_MD5_verified': False,
               'status': 'started', 'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    try:
        hit = paper_download.local_pdf(ROOT, doi=DOI, expected_sha256=MEMBER_SHA) if paper_download else None
        if hit or out.exists():
            local = ROOT / hit['path'] if hit else out
            if hashlib.sha256(local.read_bytes()).hexdigest() != MEMBER_SHA:
                raise ValueError('refusing to replace different evidence')
            receipt.update(status='reused', path=local.relative_to(ROOT).as_posix(),
                           member_sha256=MEMBER_SHA, member_bytes=local.stat().st_size)
            return
        with zipfile.ZipFile(reader) as archive:
            candidates = [x for x in archive.infolist()
                          if re.search(r'1966.*21a.*1052\.pdf$', x.filename, re.I)]
            receipt['archive_entries'] = len(archive.infolist())
            receipt['candidate_members'] = [x.filename for x in candidates]
            if len(candidates) != 1:
                raise ValueError('target archive member not unique')
            member = candidates[0]
            if member.file_size > 8_000_000:
                raise ValueError('unexpected PDF size')
            body = archive.read(member)  # ZIP CRC checked by stdlib.
            if hashlib.sha256(body).hexdigest() != MEMBER_SHA:
                raise ValueError('unexpected archive member digest')
            DEST.mkdir(parents=True, exist_ok=True)
            with tempfile.NamedTemporaryFile(dir=DEST, delete=False) as stream:
                temporary = Path(stream.name)
                stream.write(body)
            try:
                out.hardlink_to(temporary)
            finally:
                temporary.unlink()
            if paper_download:
                paper_download.notify_archive(ROOT, [out])
            receipt.update({'status': 'downloaded-PDF-identity-pending', 'member': member.filename,
                            'member_bytes': len(body), 'member_CRC32': f'{member.CRC:08x}',
                            'member_sha256': hashlib.sha256(body).hexdigest(),
                            'path': str(out.relative_to(ROOT)), 'zip_CRC_check': 'passed'})
    except Exception as exc:
        receipt.update({'status': 'failed', 'error': str(exc)})
    finally:
        receipt['ranges'] = reader.requests
        receipt['total_bytes_read'] = reader.total
        (RUN / 'bethge1966-archive-member-receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')
        print(json.dumps(receipt, indent=2), flush=True)
    if receipt['status'] == 'failed':
        raise SystemExit(1)


if __name__ == '__main__':
    main()
