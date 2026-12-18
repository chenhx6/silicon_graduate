"""Read bibliography inputs and publish a checked snapshot atomically."""
from __future__ import annotations

import os
import re
import tempfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from pathlib import Path

import yaml


class MetadataLoader(getattr(yaml, 'CSafeLoader', yaml.SafeLoader)):
    def construct_mapping(self, node, deep=False):
        mapping = super().construct_mapping(node, deep)
        if len(mapping) != len(node.value):
            raise ValueError('duplicate YAML field')
        return mapping


def source_metadata(path):
    text = path.read_text(encoding='utf-8-sig')
    match = re.match(r'---[ \t]*\n(.*?)\n---[ \t]*(?:\n|$)', text, re.S)
    if not match:
        raise ValueError('missing source frontmatter')
    header = match[1]
    try:
        meta = yaml.load(header, Loader=MetadataLoader)
    except yaml.YAMLError:
        raise ValueError('invalid YAML in source frontmatter') from None
    if not isinstance(meta, dict):
        raise ValueError('invalid source metadata')
    return meta, bool(re.search(r'''^citation_key:\s*['"]?(?:null|~)['"]?\s*(?:#.*)?$''', header, re.I | re.M))


def read_sources(directory):
    with ThreadPoolExecutor(max_workers=8) as workers:
        return list(workers.map(source_metadata, sorted(directory.glob('*.md'))))


def _value(text, start):
    opener = text[start]
    if opener not in '{"(':
        token = re.compile(r'[^\s,})#]+').match(text, start)
        if not token:
            raise ValueError('missing BibTeX value')
        return token[0], token.end()
    closer = {'{': '}', '(': ')', '"': '"'}[opener]
    depth = 0
    escaped = False
    for pos in range(start + 1, len(text)):
        char = text[pos]
        if escaped:
            escaped = False
        elif char == '\\':
            escaped = True
        elif not depth and char == closer:
            return text[start + 1:pos], pos + 1
        elif char == '{':
            depth += 1
        elif char == '}':
            depth -= 1
    raise ValueError('unterminated BibTeX value')


def parse_bib(text):
    """Keep duplicate entries and spans for lossless edits to the original text."""
    start = re.compile(r'@(\w+)\s*([{(])')
    field = re.compile(r'([\w-]+)\s*=\s*')
    space = re.compile(r'(?:\s|%[^\n]*)*')
    pos = 0
    while pos < len(text):
        pos = space.match(text, pos).end()
        if pos == len(text):
            return
        match = start.match(text, pos)
        if not match:
            raise ValueError('invalid BibTeX entry')
        kind = match[1].lower()
        if kind in ('string', 'preamble', 'comment'):
            _, pos = _value(text, match.end() - 1)
            continue
        end = '}' if match[2] == '{' else ')'
        key = re.compile(r'\s*([^\s,{}()]*)\s*,').match(text, match.end())
        if not key:
            raise ValueError('invalid BibTeX key')
        pos = key.end()
        fields = {}
        while True:
            pos = space.match(text, pos).end()
            if text.startswith(end, pos):
                pos += 1
                break
            name = field.match(text, pos)
            if not name or name[1].lower() in fields:
                raise ValueError('invalid or duplicate BibTeX field')
            pos = name.end()
            parts = []
            while True:
                if pos >= len(text):
                    raise ValueError('truncated BibTeX')
                part, pos = _value(text, pos)
                parts.append(part)
                pos = space.match(text, pos).end()
                if not text.startswith('#', pos):
                    break
                pos = space.match(text, pos + 1).end()
            fields[name[1].lower()] = ''.join(parts)
            if text.startswith(',', pos):
                pos += 1
            elif not text.startswith(end, pos):
                raise ValueError('missing BibTeX delimiter')
        yield key[1], kind, fields, (match.start(), pos)


CITE = re.compile(r'\\(?:\w*cite\w*|Cite\w*)\*?\s*(?:\[[^\]]*\]\s*)*\{([^{}]+)\}')
MARKDOWN = re.compile(r'(?<![\w.])@([\w:.-]+[\w])')
BIBITEM = re.compile(r'\\bibitem\s*(?:\[[^\]]*\]\s*)?\{([^{}]+)\}')
INCLUDE = re.compile(r'\\(?:input|include)\s*\{([^{}]+)\}')

def inline_references(documents):
    """Resolve inline references within each TeX document and its scanned inputs."""
    children = set().union(*(links for _, _, links in documents.values()))
    roots = documents.keys() - children
    visited = set()
    resolved, missing = set(), set()
    for root in roots:
        pending = [root]
        seen, used, defined = set(), set(), set()
        while pending:
            path = pending.pop()
            if path in seen or path not in documents:
                continue
            seen.add(path)
            cites, items, links = documents[path]
            used.update(cites)
            defined.update(items)
            pending.extend(links)
        visited.update(seen)
        resolved.update(used & defined)
        missing.update(used - defined)
    # An input cycle with no entry point cannot establish a bibliography.
    for path in documents.keys() - visited:
        missing.update(documents[path][0])
    return resolved - missing


def read_manuscript(path):
    try:
        if path.is_symlink():
            return ''
        data = path.read_bytes()
        try:
            return data.decode('utf-8-sig')
        except UnicodeDecodeError:
            # Legacy TeX templates can contain non-UTF-8 quotes around ASCII citations.
            if path.suffix.lower() == '.tex':
                return data.decode('latin-1')
            raise
    except (OSError, UnicodeError):
        return None


def read_manuscripts(files):
    with ThreadPoolExecutor(max_workers=8) as workers:
        yield from zip(files, workers.map(read_manuscript, files))


def manuscript_keys(root, extra, *, full=True):
    cited, local = set(), set()
    documents = {}
    errors = Counter()
    paths = []
    files = set()
    if full:
        paths = [root / name for name in ('raw/writing', 'raw/proposal', 'outputs/reports', 'manuscripts')]
        files.update(root.glob('*.tex'))
        files.update(root.glob('*.md'))
        files.update(root.glob('*.bib'))
    paths.extend(root / name for name in extra)
    for path in paths:
        if path.is_file():
            files.add(path)
        elif path.is_dir():
            files.update(p for p in path.rglob('*') if p.suffix.lower() in ('.tex', '.md', '.bib'))
    files = sorted(p for p in files if p.name not in ('wiki-inbox.bib', 'wiki-auto-generated.bib'))
    for path, text in read_manuscripts(files):
        if text is None:
            errors[path.suffix] += 1
            continue
        try:
            if path.suffix.lower() == '.bib':
                local.update(key for key, *_ in parse_bib(text))
                continue
            if path.suffix.lower() == '.md':
                text = re.sub(r'```.*?```|`[^`]*`', '', text, flags=re.S)
                cited.update(MARKDOWN.findall(text))
            else:
                text = re.sub(r'(?<!\\)%[^\n]*', '', text)
            keys = {key.strip() for group in CITE.findall(text) for key in group.split(',')
                    if key.strip() not in ('', '*', '...')}
            if path.suffix.lower() == '.tex':
                items = set(BIBITEM.findall(text))
                if r'\hyperref[bib-#1]' in text:
                    labels = set(re.findall(r'\\label\{bib-([^{}]+)\}', text))
                    items.update(labels.intersection(re.findall(r'\\sourcecite\{([^{}]+)\}', text)))
                inputs = set()
                for name in INCLUDE.findall(text):
                    target = Path(os.path.normpath(path.parent / name))
                    inputs.add(target if target.suffix else target.with_suffix('.tex'))
                documents[path] = keys, items, inputs
            else:
                cited.update(keys)
        except ValueError:
            errors[path.suffix] += 1
            # Recover later well-formed entries in damaged manuscript bibliographies.
            for chunk in re.split(r'(?m)(?=^@)', text):
                try:
                    local.update(key for key, *_ in parse_bib(chunk))
                except ValueError:
                    continue
    local.update(inline_references(documents) - cited)
    for keys, _, _ in documents.values():
        cited.update(keys)
    return cited, local, errors


@contextmanager
def publication_lock(path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    lock = path.with_suffix('.bib.lock')
    try:
        lock.touch(exist_ok=False)
    except FileExistsError:
        raise ValueError('bibliography locked') from None
    try:
        yield
    finally:
        lock.unlink()


def snapshot(path):
    if path.is_symlink():
        raise ValueError('refusing symlinked bibliography')
    return path.read_bytes() if path.exists() else None


def publish(path, before, data):
    stream = tempfile.NamedTemporaryFile(dir=path.parent, delete=False)
    temporary = Path(stream.name)
    try:
        with stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        temporary.chmod(path.stat().st_mode & 0o777 if before is not None else 0o644)
        if snapshot(path) != before:
            raise ValueError('bibliography changed during update')
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)
