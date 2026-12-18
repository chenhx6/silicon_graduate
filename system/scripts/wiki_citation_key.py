#!/usr/bin/env python3
"""Generate and manage citation keys for Wiki source pages.

Actions:
  audit   - Report sources missing or having empty citation_key (dry-run).
  fill    - Generate citation_key for sources that lack one; write back to YAML.
  check   - Report the proposed bibliography delta as JSON.
  update  - Publish safe changes to the automatic bibliography only.
  export  - Compatibility alias for update.
  sync    - fill + export in sequence.

Key format: firstauthor_year_shortkeyword
  - firstauthor: last name of first author, lowercased, ASCII-transliterated
  - year: four-digit publication year
  - shortkeyword: 1-3 tokens auto-selected from nuclei, title, or tags

BibTeX output: raw/zotero/wiki-auto-generated.bib
"""

from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from contextlib import nullcontext
import hashlib
import re
import sys
import subprocess
from concurrent.futures import ThreadPoolExecutor
import unicodedata
from pathlib import Path

if __package__:
    from . import wiki_citation_io as bib
    from .wiki_scope import git_changes, task_paths
else:
    import wiki_citation_io as bib
    from wiki_scope import git_changes, task_paths

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _strip_yaml_block(text: str) -> tuple[dict, str]:
    """Minimal YAML frontmatter parser (no PyYAML dependency)."""
    if not text.lstrip("\ufeff").startswith("---"):
        return {}, text
    body = text.lstrip("\ufeff")
    end = body.find("\n---", 3)
    if end < 0:
        return {}, text
    header = body[4:end]
    rest = body[end + 4:]
    meta: dict = {}
    for line in header.split("\n"):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        m = re.match(r'^(\w[\w-]*)\s*:\s*(.*)', line)
        if m:
            key = m.group(1)
            val = m.group(2).strip()
            if key == 'citation_key' and val.strip("'\"").lower() in ('null', '~'):
                val = ''
            # Handle YAML lists on one line: [a, b, c]
            if val.startswith("[") and val.endswith("]"):
                items = [v.strip().strip('"').strip("'") for v in val[1:-1].split(",")]
                meta[key] = [i for i in items if i]
            else:
                meta[key] = val.strip('"').strip("'")
    return meta, rest


def _ascii_transliterate(s: str) -> str:
    """Transliterate to ASCII, keeping only letters/digits/hyphens."""
    # Normalize unicode
    s = unicodedata.normalize("NFKD", s)
    # Drop combining marks
    s = "".join(c for c in s if not unicodedata.combining(c))
    # Keep only ASCII letters, digits, spaces, hyphens
    s = re.sub(r'[^a-zA-Z0-9 -]', '', s)
    return s.strip()


# Pinyin table for common Chinese surnames (covers most nuclear physics authors)
_CHINESE_SURNAME_PINYIN = {
    "丁": "ding", "王": "wang", "李": "li", "张": "zhang", "刘": "liu",
    "陈": "chen", "杨": "yang", "黄": "huang", "赵": "zhao", "周": "zhou",
    "吴": "wu", "徐": "xu", "孙": "sun", "马": "ma", "朱": "zhu",
    "胡": "hu", "郭": "guo", "林": "lin", "何": "he", "高": "gao",
    "罗": "luo", "郑": "zheng", "梁": "liang", "宋": "song", "唐": "tang",
    "许": "xu", "韩": "han", "冯": "feng", "邓": "deng", "曹": "cao",
    "彭": "peng", "曾": "zeng", "肖": "xiao", "田": "tian", "董": "dong",
    "潘": "pan", "袁": "yuan", "蔡": "cai", "蒋": "jiang", "余": "yu",
    "于": "yu", "叶": "ye", "程": "cheng", "贺": "he", "柳": "liu",
    "龚": "gong", "石": "shi", "夏": "xia", "方": "fang", "车": "che",
    "强": "qiang", "穆": "mu", "闫": "yan", "岳": "yue", "卢": "lu",
    "滑": "hua",
    "吕": "lv", "谢": "xie", "苏": "su", "严": "yan", "邹": "zou",
    "汪": "wang", "邵": "shao", "江": "jiang", "孟": "meng",
    "华": "hua", "同": "tong", "雷": "lei", "鞠": "ju",
}


def _extract_first_author_surname(authors) -> str:
    """Extract and normalize the first author's surname."""
    if not authors:
        return "unknown"
    if isinstance(authors, list):
        first = authors[0]
    else:
        first = str(authors)

    first = first.strip().strip('"').strip("'")
    if not first:
        return "unknown"

    # Suffixes do not identify the first author.
    first = re.sub(r',?\s*et\s+al\.?.*', '', first, flags=re.IGNORECASE)
    first = re.sub(r',?\s+(?:Jr\.?|Sr\.?|II|III|IV)$', '', first)

    # Chinese name: try first character
    if any('\u4e00' <= c <= '\u9fff' for c in first):
        surname_char = first[0]
        if surname_char in _CHINESE_SURNAME_PINYIN:
            return _CHINESE_SURNAME_PINYIN[surname_char]
        # Two-char surnames
        if len(first) >= 2 and first[:2] in _CHINESE_SURNAME_PINYIN:
            return _CHINESE_SURNAME_PINYIN[first[:2]]
        # Fallback: transliterate
        return _ascii_transliterate(surname_char).lower() or "unknown"

    # Western name: "Surname, First" or "First Surname" or "F. Surname"
    if "," in first:
        surname = first.split(",")[0].strip()
    else:
        parts = first.strip().split()
        if not parts:
            surname = first
        elif len(parts) >= 2 and parts[0].isupper() and not parts[0].endswith(".") and len(parts[0]) > 1:
            # ALL-CAPS first token is likely East Asian surname: "WANG Hai-Xia"
            surname = parts[0]
        else:
            # Last token is surname: "J. T. Matta" -> "Matta"
            surname = parts[-1]

    surname = _ascii_transliterate(surname).lower()
    surname = re.sub(r'[^a-z]', '', surname)
    return surname or "unknown"


# Words to skip when building short keywords from titles
_STOP_WORDS = {
    "the", "a", "an", "of", "in", "for", "and", "on", "with", "to", "from",
    "by", "at", "via", "using", "its", "their", "new", "novel", "study",
    "investigation", "evidence", "structure", "states", "nuclear", "high",
    "spin", "low", "properties", "observation", "measurements", "results",
    "analysis", "spectroscopy", "experimental", "theoretical", "model",
    "based", "method", "approach", "first",
}


def _generate_short_keyword(meta: dict) -> str:
    """Auto-select 1-3 keyword tokens from nuclei, title, or tags."""
    parts: list[str] = []

    # Prefer nuclei field
    nuclei = meta.get("nuclei", [])
    if isinstance(nuclei, str):
        nuclei = [n.strip() for n in nuclei.strip("[]").split(",") if n.strip()]
    if nuclei:
        # Use first nucleus (e.g., "135pr")
        nuc = nuclei[0].strip().lower().replace('"', '').replace("'", "")
        parts.append(nuc)

    # Add 1-2 title-derived keywords
    title = meta.get("title_original", "") or meta.get("title", "")
    title = str(title).strip('"').strip("'")
    if title:
        words = re.findall(r'[a-zA-Z]{3,}', _ascii_transliterate(title))
        keywords = [w.lower() for w in words if w.lower() not in _STOP_WORDS]
        # Pick up to 2 distinctive words
        needed = 3 - len(parts)
        for kw in keywords[:needed]:
            if kw not in parts:
                parts.append(kw)

    # Fallback to tags
    if not parts:
        tags = meta.get("tags", [])
        if isinstance(tags, str):
            tags = [t.strip() for t in tags.strip("[]").split(",") if t.strip()]
        for tag in tags[:2]:
            tag_clean = tag.strip().lower().replace('"', '').replace("'", "")
            if tag_clean and tag_clean not in parts:
                parts.append(tag_clean)

    if not parts:
        parts.append("source")

    return "-".join(parts[:3])


def generate_citation_key(meta: dict) -> str:
    """Generate citation_key from source page YAML metadata."""
    surname = _extract_first_author_surname(meta.get("authors"))
    year = str(meta.get("year", "0000")).strip('"').strip("'")
    keyword = _generate_short_keyword(meta)
    return f"{surname}_{year}_{keyword}"


def _ensure_unique(key: str, existing: set[str]) -> str:
    """Append -a, -b, ... suffix if key collides."""
    if key not in existing:
        return key
    for suffix in "abcdefghijklmnopqrstuvwxyz":
        candidate = f"{key}-{suffix}"
        if candidate not in existing:
            return candidate
    # Extremely unlikely
    return f"{key}-{hashlib.sha1(key.encode()).hexdigest()[:4]}"


# ---------------------------------------------------------------------------
# YAML rewriting: update citation_key in frontmatter
# ---------------------------------------------------------------------------

def _rewrite_citation_key(filepath: Path, new_key: str) -> bool:
    """Set or replace citation_key in YAML frontmatter. Returns True if file changed."""
    text = filepath.read_text(encoding="utf-8")
    bom = ""
    if text.startswith("\ufeff"):
        bom = "\ufeff"
        text = text[1:]

    if not text.startswith("---"):
        return False

    end = text.find("\n---", 3)
    if end < 0:
        return False

    header = text[3:end]
    rest = text[end:]

    # Replace or insert citation_key
    # Match citation_key line precisely: colon, optional space, optional value (quoted or bare), to EOL
    pattern = re.compile(r'^citation_key\s*:.*$', re.MULTILINE)
    if pattern.search(header):
        new_header = pattern.sub(f'citation_key: "{new_key}"', header, count=1)
    else:
        # Insert after year or doi or before first blank line
        lines = header.split("\n")
        insert_idx = len(lines)
        for i, line in enumerate(lines):
            if line.strip().startswith("year:") or line.strip().startswith("doi:"):
                insert_idx = i + 1
        lines.insert(insert_idx, f'citation_key: "{new_key}"')
        new_header = "\n".join(lines)

    new_text = bom + "---" + new_header + rest
    if new_text == (bom + text):
        return False
    filepath.write_text(new_text, encoding="utf-8")
    return True


# ---------------------------------------------------------------------------
# BibTeX export
# ---------------------------------------------------------------------------

_BIBTEX_TYPE_MAP = {
    "journal-article": "article",
    "journal-article-experiment": "article",
    "journal-article-experiment-and-model": "article",
    "journal-article-theory": "article",
    "journal-article-theory-and-method": "article",
    "journal-paper": "article",
    "journal-review": "article",
    "statistics-journal-article": "article",
    "preprint-and-journal-article": "article",
    "theory-method": "article",
    "experiment-and-formalism": "article",
    "evaluated-data-review": "article",
    "tutorial-review": "article",
    "publisher-note": "article",
    "erratum": "article",
    "preprint-theory": "misc",
    "theory-preprint": "misc",
    "technical-report": "techreport",
    "habilitation": "phdthesis",
    "experiment-article": "article",
    "experimental-paper": "article",
    "experimental-paper-with-model-comparison": "article",
    "experimental-lifetime-paper": "article",
    "experiment": "article",
    "experiment-and-method": "article",
    "theory": "article",
    "theory-article": "article",
    "theoretical-paper": "article",
    "theory-method-and-applications": "article",
    "review": "article",
    "method": "article",
    "method-paper": "article",
    "phd-thesis": "phdthesis",
    "phd-thesis-experiment": "phdthesis",
    "phd-thesis-experiment-and-model": "phdthesis",
    "masters-thesis": "mastersthesis",
    "masters-thesis-experiment": "mastersthesis",
    "masters-thesis-experiment-and-method": "mastersthesis",
    "book": "book",
    "book-chapter": "incollection",
    "laboratory-report": "incollection",
    "conference-proceedings": "inproceedings",
    "conference-proceedings-chapter": "inproceedings",
    "conference-paper": "inproceedings",
    "conference-experiment-model-report": "inproceedings",
    "thesis-summary": "inproceedings",
    "evaluated-nuclear-data": "misc",
    "evaluated-nuclear-data-object": "misc",
    "software-code": "misc",
    "software-source-code": "misc",
    "bibliographic-metadata": "misc",
}


def _format_authors_bibtex(authors) -> str:
    """Format author list for BibTeX."""
    if not authors:
        return ""
    if isinstance(authors, str):
        return authors
    return " and ".join(str(a) for a in authors)


def _escape_bibtex(s: str) -> str:
    """Escape special LaTeX characters in BibTeX values."""
    if not s:
        return ""
    return re.sub(r"([&%#_$\{\}])", r"\\\1", s).replace("~", r"\textasciitilde{}").replace("^", r"\textasciicircum{}")



KEY = re.compile(r'[A-Za-z0-9_.$:-]+')
UNSAFE = re.compile(
    r'\\|://|@|(?:^|\s)(?:/|\.{1,2}/|[a-z]:/)|(?:raw|tmp|home|users|private|knowledge)/|'
    r'\b(?:bearer|token|password|passwd|secret|credential|api[_-]?key|authorization|private|unpublished|internal)\b|'
    r'(?:gh[pousr]_|sk-|AKIA)[\w-]{10,}|\.(?:pdf|docx?|sqlite)\b|[\x00-\x1f]|私有|内部稿|未发表', re.I)
DOI = re.compile(r'10\.\d{4,9}/[-._;()/:A-Z0-9]+', re.I)
ARXIV = re.compile(r'(?:\d{4}\.\d{4,5}|[a-z.-]+/\d{7})(?:v\d+)?', re.I)


def scalar(value):
    if type(value) not in (str, int):
        return ''
    value = str(value).strip()
    return '' if value.lower() in ('null', '~', 'none', 'unknown', 'n/a', '待核') else value


def identifiers(fields):
    doi = re.sub(r'^(?:https?://(?:dx\.)?doi.org/|doi:\s*)', '', scalar(fields.get('doi')).lower().replace(r'\_', '_'))
    arxiv = re.sub(r'^arxiv:\s*', '', scalar(fields.get('eprint')).lower())
    result = set()
    if DOI.fullmatch(doi):
        result.add('doi:' + doi)
    if ARXIV.fullmatch(arxiv):
        result.add('arxiv:' + re.sub(r'v\d+$', '', arxiv))
    return result


def title_id(fields):
    return re.sub(r'[\W_]', '', scalar(fields.get('title')).casefold())


def identity(fields):
    author = re.sub(r'[\W_]', '', scalar(fields.get('author')).casefold())
    return identifiers(fields) or {f"title:{title_id(fields)}:{fields.get('year', '')}:{author}"}


def safe_key(key):
    return bool(KEY.fullmatch(key) and scalar(key) and not UNSAFE.search(key))


def verified_public(meta):
    return (meta.get('public') is True and meta.get('identity_verified') is True
            and meta.get('bibliography_verified') is True)


def confirm_archive(root, meta, fields):
    path = (root / meta['raw_file']).resolve()
    if not path.is_relative_to(root.resolve() / 'raw') or path.suffix.lower() not in ('.pdf', '.tex', '.xml', '.json'):
        return 'unsupported-archive'
    try:
        data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() != meta['raw_sha256'].lower():
            return 'hash-mismatch'
        if path.suffix.lower() == '.pdf':
            data = subprocess.run(['pdftotext', '-f', '1', '-l', '3', '-', '-'], input=data,
                                  capture_output=True, timeout=30, check=True).stdout
    except (OSError, subprocess.SubprocessError):
        return 'archive-unavailable'

    def normalize(value):
        return re.sub(r'[^a-z0-9]', '', value.lower())

    content = normalize(data.decode('utf-8', errors='ignore'))
    title = normalize(fields['title'])
    if normalize(fields['doi']) in content or (len(title) >= 15 and title in content):
        return ''
    return 'unconfirmed-archive-identity'


def candidate(meta, catalog):
    source_type = scalar(meta.get('source_type') or meta.get('type')).lower()
    kind = _BIBTEX_TYPE_MAP.get(source_type)
    if source_type.startswith('journal-article') or source_type in (
            'article', 'review-article', 'experiment-and-model', 'commentary-article', 'method-article', 'comment-article'):
        kind = 'article'
    elif source_type.startswith('doctoral-thesis'):
        kind = 'phdthesis'
    elif source_type in ('preprint', 'dataset', 'evaluated-data', 'formal-data'):
        kind = 'misc'
    if (not kind or source_type.startswith(('software', 'bibliographic')) or
            meta.get('doi_scope') in ('parent-research-article', 'related-research-article') or
            re.search(r'private|internal|unpublished|draft|local|project', source_type) or
            any(meta.get(k) for k in ('private', 'internal', 'confidential', 'unpublished', 'is_private', 'draft')) or
            any(meta.get(k, True) is not True for k in ('public', 'allow_public', 'public_export', 'public_allowed', 'export_allowed')) or
            any(str(meta.get(k, 'public')).lower() not in ('public', 'open')
                for k in ('visibility', 'access', 'privacy', 'confidentiality'))):
        return 'private-or-out-of-scope', None
    authors = meta.get('authors') or meta.get('author')
    if isinstance(authors, list) and all(isinstance(a, str) and scalar(a) for a in authors):
        authors = _format_authors_bibtex(authors)
    author = re.sub(r',?\s+(?:and\s+)?et al\.?$', ' and others', scalar(authors), flags=re.I)
    fields = {'author': author, 'title': scalar(meta.get('title_original')) or scalar(meta.get('title')),
              'year': scalar(meta.get('year'))}
    if not author or not title_id(fields) or not re.fullmatch(r'[12]\d{3}', fields['year']):
        return 'incomplete-metadata', None
    for name in ('journal', 'volume', 'pages', 'doi', 'publisher', 'school', 'booktitle', 'isbn'):
        value = scalar(meta.get(name))
        if value:
            fields[name] = value
    # Older journal records sometimes carry the complete imprint in one field.
    imprint = re.fullmatch(r'([A-Za-z][A-Za-z .&:-]+) (\d+) \((\d{4})\), (\d+[-–]\d+), published edition',
                           scalar(meta.get('canonical_source')))
    if kind == 'article' and imprint and imprint[3] == fields['year'] and 'journal' not in fields:
        if fields.get('volume', imprint[2]) != imprint[2]:
            return 'conflicting-imprint', None
        fields.update(journal=imprint[1], volume=imprint[2])
        fields.setdefault('pages', re.sub('[-–]', '--', imprint[4]))
    if 'doi' in fields:
        fields['doi'] = re.sub(r'^(?:https?://(?:dx\.)?doi.org/|doi:\s*)', '', fields['doi'], flags=re.I)
        if not DOI.fullmatch(fields['doi']):
            return 'invalid-doi', None
    arxiv = scalar(meta.get('arxiv') or meta.get('eprint'))
    if arxiv:
        fields['eprint'] = re.sub(r'^arxiv:\s*', '', arxiv, flags=re.I)
        if not ARXIV.fullmatch(fields['eprint']):
            return 'invalid-arxiv', None
        fields['archiveprefix'] = 'arXiv'
    if kind.endswith('thesis'):
        if not fields.get('school') and scalar(meta.get('report_number')) and verified_public(meta):
            # Some theses were released as numbered reports by a different institution.
            kind = 'techreport'
        else:
            fields.setdefault('school', scalar(meta.get('institution')))
            if source_type == 'habilitation':
                fields['type'] = 'Habilitation à diriger des recherches'
    if kind == 'book' and scalar(meta.get('edition')):
        fields['edition'] = scalar(meta['edition'])
    if kind == 'techreport':
        fields['institution'] = scalar(meta.get('institution'))
        if number := scalar(meta.get('report_number')):
            fields['number'] = number
    if source_type == 'evaluated-nuclear-data' and fields.get('journal'):
        kind = 'article'
    required = {'book': 'publisher', 'phdthesis': 'school', 'mastersthesis': 'school',
                'incollection': 'booktitle', 'inproceedings': 'booktitle', 'article': 'journal',
                'techreport': 'institution'}
    if kind in required and not fields.get(required[kind]):
        if kind == 'article' and arxiv and 'doi' not in fields:
            kind = 'misc'
        else:
            return 'missing-' + required[kind], None
    explicit = verified_public(meta)
    for name, value in fields.items():
        if name == 'title' and explicit:
            # A spectroscopy term in an identified public work, not a visibility flag.
            value = re.sub(r'\binternal conversion\b', '', value, flags=re.I)
        if UNSAFE.search(value):
            return 'unsafe-field', None
    archived = (not catalog and kind == 'article' and 'doi' in fields and meta.get('archive_required') is True
                and scalar(meta.get('raw_file')) and re.fullmatch('[a-fA-F0-9]{64}', scalar(meta.get('raw_sha256')))
                and scalar(meta.get('title_original')) and meta.get('identity_verified', True) is True
                and meta.get('bibliography_verified', True) is True)
    if not explicit and not archived:
        return 'unverified', None
    if not identifiers(fields) and (catalog or kind == 'misc'):
        return 'missing-identifier', None
    return '', (kind, fields)


def render_entry(key, kind, fields):
    lines = [f'@{kind}{{{key},']
    for name, value in fields.items():
        escaped = _escape_bibtex(value)
        if name == 'title':
            escaped = '{' + escaped + '}'
        lines.append(f'  {name} = {{{escaped}}},')
    return '\n'.join(lines + ['}'])


def catalog_records(root, paths):
    for name in paths:
        payload = json.loads((root / name).read_text(encoding='utf-8-sig'))
        if isinstance(payload, dict):
            payload = payload.get('files', payload.get('works'))
        if not isinstance(payload, list) or not all(isinstance(m, dict) for m in payload):
            raise ValueError('invalid catalog manifest')
        yield from payload


def changes(root, text, catalog, manuscripts, *, paths=None):
    entries = list(bib.parse_bib(text))
    counts = Counter(key.casefold() for key, *_ in entries)
    old = {key: fields for key, _, fields, _ in entries}
    old_by_id = defaultdict(set)
    for key, fields in old.items():
        for token in identity(fields):
            old_by_id[token].add(key)
    if paths is None:
        sources = bib.read_sources(root / 'knowledge/sources')
    else:
        sources = [bib.source_metadata(root / path) for path in paths
                   if Path(path).parent == Path('knowledge/sources') and path.endswith('.md')]
    source_keys = {scalar(m.get('citation_key')) for m, _ in sources} - {''}
    if paths is None or manuscripts:
        cited, local, errors = bib.manuscript_keys(root, manuscripts, full=paths is None)
    else:
        cited, local, errors = set(), set(), {}
    report = {
        'scope': 'full' if paths is None else 'paths',
        'sources': len(sources), 'source_keys': len(source_keys), 'bib_entries': len(entries),
        'missing_key': sum(not scalar(m.get('citation_key')) for m, _ in sources),
        'null_keys': sum(null for _, null in sources),
        'duplicate_bib_keys': sorted(k for k, n in counts.items() if n > 1 and safe_key(k)),
        'invalid_bib_keys': sum(not safe_key(k) for k, *_ in entries),
        'bib_only': sorted(k for k in old.keys() - source_keys if safe_key(k)),
        'source_only': sorted(k for k in source_keys - old.keys() if safe_key(k)),
        'cited_missing_from_auto': sorted(k for k in cited - old.keys() if safe_key(k)),
        'cited_in_local_bib': sorted(k for k in cited & local if safe_key(k)),
        'manuscript_errors': errors,
    }
    rows = [(m, null, False) for m, null in sources]
    rows.extend((m, False, True) for m in catalog_records(root, catalog))
    reserved = {key.casefold() for key in old.keys() | source_keys | cited | local}
    claims = defaultdict(list)
    eligible = []
    decisions = []
    archives = []
    for index, (meta, null, catalog_row) in enumerate(rows, 1):
        key = scalar(meta.get('citation_key'))
        decision = {'row': index, 'input': 'catalog' if catalog_row else 'source'}
        if null:
            decision['null'] = True
        decisions.append(decision)
        reason, record = candidate(meta, catalog_row)
        if key and not safe_key(key):
            decision['status'] = 'invalid-key'
            continue
        if key:
            decision['key'] = key
            claims[key.casefold()].append(meta)
            reserved.add(key.casefold())
        if reason:
            decision['status'] = reason
            continue
        kind, fields = record
        if not verified_public(meta) and (key not in old or not old[key].get('doi')):
            if key or not any(old_by_id[t] for t in identity(fields)):
                archives.append((meta, fields, decision))
        eligible.append((key, kind, fields, decision))

    with ThreadPoolExecutor(max_workers=5) as workers:
        jobs = [(workers.submit(confirm_archive, root, meta, fields), decision)
                for meta, fields, decision in archives]
        for job, decision in jobs:
            reason = job.result()
            if reason:
                decision['status'] = reason

    conflicts = {key for key, values in claims.items() if len(values) > 1 and
                 len({(scalar(m.get('doi')).lower(), scalar(m.get('title_original') or m.get('title'))) for m in values}) > 1}
    # A single arXiv identity cannot choose between incompatible publication DOIs.
    publications = defaultdict(set)
    for fields in list(old.values()) + [fields for _, _, fields, d in eligible if 'status' not in d]:
        tokens = identifiers(fields)
        for token in tokens:
            if token.startswith('arxiv:'):
                publications[token].update(t for t in tokens if t.startswith('doi:'))
    ambiguous = {token for token, dois in publications.items() if len(dois) > 1}
    additions = {}
    assigned = []
    kinds = {}
    replacements = {}
    spans = {key: span for key, _, _, span in entries}
    mapping = defaultdict(set)
    for token, keys in old_by_id.items():
        mapping[token].update(keys)
    # Explicit keys take precedence. Prefer a publication over its preprint.
    eligible.sort(key=lambda row: (not row[0], 'doi' not in row[2], row[0], sorted(identity(row[2])), row[2]['title']))
    for key, kind, fields, decision in eligible:
        if 'status' in decision:
            continue
        tokens = identity(fields)
        if tokens & ambiguous:
            decision['status'] = 'identifier-conflict'
            continue
        matches = set().union(*(mapping[t] for t in tokens))
        if key and (key.casefold() in conflicts or (key in old and key not in matches)
                    or (key.casefold() in counts and key not in old)):
            conflicts.add(key.casefold())
            decision['status'] = 'key-conflict'
            continue
        if not key and matches:
            key = sorted(matches)[0]
        if key in matches:
            prior = old.get(key, additions.get(key))
            if ('doi' in fields and 'doi' in prior and fields['doi'].lower() != prior['doi'].lower().replace(r'\_', '_')):
                decision['status'] = 'identifier-conflict'
                continue
            decision.update(key=key, status='reuse')
            if 'eprint' in prior and not prior.get('doi') and 'doi' in fields and kind == 'article':
                if key in old:
                    replacements[spans[key]] = render_entry(key, kind, fields)
                else:
                    additions[key] = fields
                    kinds[key] = kind
                for token in tokens:
                    mapping[token].add(key)
                decision['status'] = 'published-version'
            continue
        generated = not key
        if generated:
            base = generate_citation_key({'authors': fields['author'].split(' and '), 'year': fields['year'],
                                          'title': fields['title']})
            key = _ensure_unique(base, reserved)
            if key in reserved:
                key = base + '-' + hashlib.sha256(str(sorted(tokens)).encode()).hexdigest()[:12]
        if not safe_key(key) or key.casefold() in counts or key.casefold() in {k.lower() for k in additions}:
            decision['status'] = 'key-conflict'
            continue
        reserved.add(key.casefold())
        additions[key] = fields
        for token in tokens:
            mapping[token].add(key)
        decision.update(key=key, status='add')
        kinds[key] = kind
        if generated:
            assigned.append(key)

    report['conflicts'] = sorted(conflicts)
    report['historical_keys'] = sorted(old.keys() - source_keys - {
        d['key'] for d in decisions if d['status'] in ('reuse', 'published-version')
    })
    report['historical_keys'] = [k for k in report['historical_keys'] if safe_key(k)]
    report['assigned'] = sorted(assigned)
    report['aliases'] = sorted({tuple(sorted(keys)) for keys in mapping.values()
                                if len(keys) > 1 and all(safe_key(k) for k in keys)})
    report['aliases'] = [list(keys) for keys in report['aliases']]
    if paths is not None:
        # Out-of-scope sources cannot establish that a key has become obsolete.
        report.pop('historical_keys')
        report.pop('bib_only')
        report['aliases'] = [row for row in report['aliases'] if set(row) & source_keys]
    report['decisions'] = decisions
    report['summary'] = Counter(d['status'] for d in decisions)
    report['added'] = sorted(additions)
    report['updated'] = sorted(k for k in spans if spans[k] in replacements)
    report['cited_unresolved_after'] = sorted(k for k in cited - local - old.keys() - additions.keys() if safe_key(k))
    if report['duplicate_bib_keys'] or report['invalid_bib_keys'] or not (additions or replacements):
        return report, text
    for (start, end), replacement in sorted(replacements.items(), reverse=True):
        text = text[:start] + replacement + text[end:]
    if not text:
        text = '% Auto-generated by system/scripts/wiki_citation_key.py\n'
    text = re.sub(r'(?m)^% Do not edit manually; regenerate with: .*$',
                  '% Maintain with python3 system/scripts/wiki_citation_key.py update --root .', text)
    text = re.sub(r'(?m)^% \d+ entries.*$', f'% {len(entries) + len(additions)} entries', text)
    if additions:
        rendered = [render_entry(key, kinds[key], fields) for key, fields in sorted(additions.items())]
        text = text.rstrip() + '\n\n' + '\n\n'.join(rendered) + '\n'
    if Counter(k for k, *_ in bib.parse_bib(text)) != Counter(list(old) + list(additions)):
        raise ValueError('unexpected bibliography key change')
    return report, text


def maintain(root, path, write=False, catalog=(), manuscripts=(), *, paths=None):
    if path.resolve() != root.resolve() / 'raw/zotero/wiki-auto-generated.bib':
        raise ValueError('unexpected bibliography destination')
    with bib.publication_lock(path) if write else nullcontext():
        before = bib.snapshot(path)
        text = (before or b'').decode('utf-8')
        report, result = changes(root, text, catalog, manuscripts, paths=paths)
        report['written'] = False
        if write and result != text and not (report['duplicate_bib_keys'] or report['invalid_bib_keys']):
            bib.publish(path, before, result.encode('utf-8'))
            report['written'] = True
        return report


def export_bibtex(sources_dir: Path, output_path: Path) -> int:
    report = maintain(sources_dir.resolve().parents[1], output_path, True)
    return report['bib_entries'] + len(report['added'])


# ---------------------------------------------------------------------------
# Main actions
# ---------------------------------------------------------------------------

def run_audit(sources_dir: Path) -> int:
    missing = 0
    for md in sorted(sources_dir.glob("*.md")):
        text = md.read_text(encoding="utf-8")
        meta, _ = _strip_yaml_block(text)
        key = scalar(meta.get("citation_key"))
        if not key:
            missing += 1
    print(f"Sources total: {len(list(sources_dir.glob('*.md')))}")
    print(f"Missing/empty citation_key: {missing}")
    return missing


def run_fill(sources_dir: Path, dry_run: bool = False) -> int:
    existing_keys: set[str] = set()
    # First pass: collect existing keys
    for md in sources_dir.glob("*.md"):
        text = md.read_text(encoding="utf-8")
        meta, _ = _strip_yaml_block(text)
        key = meta.get("citation_key", "")
        if key:
            existing_keys.add(key)

    # Second pass: generate missing keys
    filled = 0
    for md in sorted(sources_dir.glob("*.md")):
        text = md.read_text(encoding="utf-8")
        meta, _ = _strip_yaml_block(text)
        key = meta.get("citation_key", "")
        if key:
            continue

        new_key = generate_citation_key(meta)
        new_key = _ensure_unique(new_key, existing_keys)

        if dry_run:
            print(f"  [dry-run] {md.name} -> {new_key}")
        else:
            if _rewrite_citation_key(md, new_key):
                filled += 1
            else:
                print(f"  [skip] {md.name}: could not rewrite frontmatter")
                continue
        existing_keys.add(new_key)

    action = "would fill" if dry_run else "filled"
    count = len([1 for md in sources_dir.glob("*.md")
                 if not _strip_yaml_block(md.read_text(encoding="utf-8"))[0].get("citation_key", "")]) if dry_run else 0
    print(f"{action}: {filled if not dry_run else len(existing_keys)} keys")
    return filled


def main():
    parser = argparse.ArgumentParser(description="Wiki citation_key manager")
    parser.add_argument("action", choices=["audit", "fill", "export", "sync", "check", "update"],
                        help="Action to perform")
    parser.add_argument("--root", default=".", help="Wiki root directory")
    parser.add_argument("--dry-run", action="store_true",
                        help="Preview changes without writing ")
    parser.add_argument('--catalog', action='append', default=[], help='Verified JSON manifest relative to root')
    parser.add_argument('--manuscript', action='append', default=[], help='Additional manuscript directory or file')
    scope = parser.add_mutually_exclusive_group()
    scope.add_argument('--full', action='store_true', help='audit all source pages and manuscripts')
    scope.add_argument('--changed', action='store_true', help='Git source changes only (default)')
    scope.add_argument('--staged', action='store_true', help='staged sources only')
    parser.add_argument('--source', action='append', default=[], help='literal source page, repeatable')
    args = parser.parse_args()
    if args.source and (args.full or args.staged or args.changed):
        parser.error('choose --source or one selection mode')
    if args.action in ('audit', 'fill', 'sync') and not args.full:
        parser.error('repository-wide key maintenance requires --full')

    root = Path(args.root).resolve()
    sources_dir = root / "knowledge" / "sources"
    bib_path = root / "raw" / "zotero" / "wiki-auto-generated.bib"

    if not sources_dir.is_dir():
        print(f"ERROR: {sources_dir} not found", file=sys.stderr)
        sys.exit(1)

    if args.action == "audit":
        run_audit(sources_dir)

    elif args.action == "fill":
        run_fill(sources_dir, dry_run=args.dry_run)

    else:
        if args.action == 'sync':
            run_fill(sources_dir, dry_run=args.dry_run)
            if args.dry_run:
                return
        try:
            paths = None
            if not args.full:
                names = args.source
                if args.changed or args.staged or (not names and not args.catalog and not args.manuscript):
                    names = git_changes(root, ['knowledge/sources'], staged=args.staged)
                paths = task_paths(root, names)
                if any(Path(p).parent != Path('knowledge/sources') or not p.endswith('.md') for p in paths):
                    raise ValueError('expected a knowledge/sources/*.md file')
            result = maintain(root, bib_path, args.action != 'check' and not args.dry_run,
                              args.catalog, args.manuscript, paths=paths)
        except (ValueError, OSError) as error:
            message = str(error) if type(error) is ValueError else type(error).__name__
            if isinstance(error, OSError):
                message += f' (errno {error.errno})'
            print(json.dumps({'error': message}), file=sys.stderr)
            sys.exit(1)
        print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
        if result['invalid_bib_keys'] or result['duplicate_bib_keys'] or result['conflicts']:
            sys.exit(1)


if __name__ == "__main__":
    main()
