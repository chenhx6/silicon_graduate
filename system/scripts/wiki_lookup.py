#!/usr/bin/env python3
"""Discover current Wiki passages and trace their original local documents."""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
import json
import os
from pathlib import Path
import re
import signal
import sqlite3
import subprocess
import sys
from urllib.parse import unquote, urlsplit

if __package__:
    from . import local_literature_archive as archive
    from .literature_learning import terms
    from .wiki_lint import markdown_table_cells, parse_frontmatter_text, wikilinks
    from .wiki_knowledge_writeback import knowledge_blobs
else:
    import local_literature_archive as archive
    from literature_learning import terms
    from wiki_lint import markdown_table_cells, parse_frontmatter_text, wikilinks
    from wiki_knowledge_writeback import knowledge_blobs

INDEX = archive.HOME / 'knowledge.sqlite'
SKIP = {'knowledge/index.md', 'knowledge/overview.md'}
FIELDS = ('title', 'title_original', 'aliases', 'authors', 'year', 'citation_key', 'nuclei')
MODES = ('qa', 'research', 'cite')


RESEARCH = re.compile(
    r'文献|论文|引文|引用|查新|原文|馆藏|学位|书目|混合比|角分布|角关联|偏振|能级|能带|核素|跃迁|'
    r'核物理|核结构|手征|摆动|转子|形变|壳模型|寿命|实验|谱学|探测器|符合|门谱|反冲|同位素|'
    r'粒子|准粒子|衰变|伽马|质子|中子|取向|核子|四极|八极|对称性|γ|δ|β|三轴|调研|研究|'
    r'\b(?:doi|arxiv|bibtex|paper|wobbling|mixing ratio|chirality|dco|ado|pado|pdm|'
    r'polarization|angular distribution|nuclear|lifetime|spectroscopy|hpge|dsam|rdds)\b|'
    r'10\.\d{4,}/|\d{2,3}[A-Za-z]{1,2}\b|[A-Z][a-z]+ 19\d\d', re.I)


def _files(root):
    base = root / 'knowledge'
    if base.is_symlink() or not base.is_dir():
        raise ValueError('Missing or unsafe knowledge directory')
    try:
        paths = subprocess.check_output(['rg', '--files', '-0', '--no-ignore', '-g', '*.md', 'knowledge'], cwd=root)
        return [Path(os.fsdecode(s)) for s in paths.split(b'\0') if s]
    except (FileNotFoundError, subprocess.CalledProcessError):
        return [p.relative_to(root) for p in base.rglob('*.md') if not p.is_symlink()]


def _signature(path):
    stat = path.stat(follow_symlinks=False)
    return f'{stat.st_size}:{stat.st_mtime_ns}:{stat.st_ctime_ns}'


def _terms(text):
    text = re.sub(r'(?i)\bp[–—-]ado\b', 'pado', text)
    return [t for t in terms(text) if len(t) > 1]


REVIEW_FIELDS = {'review_status', 'needs_review', 'high_confirmed_by', 'high_confirmed_date'}
REVIEW_SECTION = re.compile(r'^(#{1,6})\s+(?:human review(?: record| history| notes)?|review outcome|'
                            r'needs review|人工审[核阅](?:记录|历史)?)\s*$', re.I)
REVIEW_MARK = re.compile(r'`?(?:(?:review_status|needs_review)\s*[:=]\s*'
                         r'(?:true|false|unreviewed|human-reviewed|needs-human-review|verified)'
                         r'|human-reviewed|needs-human-review|unreviewed)\b`?', re.I)


def evidence_text(body):
    """Keep evidence and its line numbers, excluding structured review history."""
    lines = body.splitlines()
    history_level = 0
    columns = set()
    for index, line in enumerate(lines):
        if line.startswith('#'):
            if history_level and len(line) - len(line.lstrip('#')) <= history_level:
                history_level = 0
            if heading := REVIEW_SECTION.match(line):
                history_level = history_level or len(heading[1])
        if history_level:
            lines[index] = ''
            continue
        # Triage and mixed evidence sections can also contain scientific objections.
        # Strip their status markers, while keeping the objections searchable.
        if not line.lstrip().startswith('|'):
            columns.clear()
        elif columns or any(field in line for field in REVIEW_FIELDS):
            cells = markdown_table_cells(line)
            if cells:
                headers = {i for i, cell in enumerate(cells) if cell.strip('`') in REVIEW_FIELDS}
                if headers:
                    columns = headers
                if columns:
                    line = '| ' + ' | '.join(c for i, c in enumerate(cells) if i not in columns) + ' |'
        lines[index] = REVIEW_MARK.sub('', line)
    return '\n'.join(lines)


def _entry(root, path, signature):
    source = root / path
    if source.is_symlink() or not source.resolve().is_relative_to(root / 'knowledge'):
        return None
    text = source.read_text(encoding='utf-8-sig')
    if _signature(source) != signature:
        raise RuntimeError(f'Page changed during lookup: {path}')
    meta, body, errors = parse_frontmatter_text(text)
    if errors and text.startswith('---'):
        try:
            import yaml
            parsed = yaml.safe_load(text.split('---', 2)[1])
            if isinstance(parsed, dict):
                meta = parsed
        except (ImportError, ValueError, IndexError):
            pass
        except yaml.YAMLError:
            pass
    note = 'research-notes' in path.parts or meta.get('type') == 'research-note'
    body = evidence_text(body)
    aliases = meta.get('aliases') or []
    names = [meta.get('title'), *(aliases if isinstance(aliases, list) else [aliases])]
    identities = {value.strip().casefold() for value in names if isinstance(value, str) and value.strip()}
    title = ' '.join([path.stem, *(str(meta.get(k) or '') for k in FIELDS)])
    links = [name.split('|')[0].split('#')[0].removesuffix('.md') for name in wikilinks(body)]
    if isinstance(meta.get('evidence_sources'), list):
        links.extend(meta['evidence_sources'])
    key = str(meta.get('citation_key') or '')
    if key.lower() in {'null', '~'}:
        key = ''
    return (path.as_posix(), signature, path.stem, note, archive.source_doi(meta),
            archive.arxiv_id(meta.get('arxiv', '')), key, str(meta.get('raw_file') or ''),
            json.dumps(list(dict.fromkeys(str(k) for k in links))),
            ' '.join(_terms(title)), ' '.join(_terms(body)), identities)


def update_index(root, paths=None, *, live=False):
    """Commit the page list and full-text changes in a single SQLite transaction."""
    root = Path(root).resolve()
    cache = root / INDEX
    cache.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(cache, timeout=45)) as db, db:
        db.execute('PRAGMA cache_size=-65536')
        db.execute('CREATE TABLE IF NOT EXISTS pages(path TEXT UNIQUE, signature TEXT, stem TEXT, '
                   'note INTEGER, doi TEXT, arxiv TEXT, cite TEXT, original TEXT, links TEXT)')
        for field in ('stem', 'cite', 'original', 'doi', 'arxiv'):
            db.execute(f'CREATE INDEX IF NOT EXISTS pages_{field} ON pages({field})')
        db.execute('CREATE VIRTUAL TABLE IF NOT EXISTS passages USING fts5(title, body)')
        db.execute('BEGIN IMMEDIATE')
        if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='page_names'").fetchone():
            db.execute('CREATE TABLE page_names(name TEXT, path TEXT, PRIMARY KEY(name, path))')
            db.execute('CREATE INDEX names_by_path ON page_names(path)')
            # Rebuild old caches once, with aliases and without review terms.
            db.execute("UPDATE pages SET signature=''")
        # A live query compares Git identities, including reversions and deletions.
        # A task notification updates just its paths and invalidates their old identities.
        db.execute('CREATE TABLE IF NOT EXISTS page_blobs(path TEXT PRIMARY KEY, oid TEXT)')
        versions = None
        if paths is None and (root / '.git').exists():
            versions = knowledge_blobs(root)
            for name in SKIP:
                versions.pop(name, None)
            recorded = dict(db.execute('SELECT path,oid FROM page_blobs'))
            if live and recorded:
                known = {row[0] for row in db.execute('SELECT path FROM pages')}
                paths = [name for name in versions.keys() | recorded.keys()
                         if versions.get(name) != recorded.get(name)]
                paths.extend(known - versions.keys())
        if paths is None:
            previous = {name: (row, sig) for row, name, sig in db.execute('SELECT rowid,path,signature FROM pages')}
            paths = (sorted(map(Path, versions)) if versions is not None else
                     sorted(path for path in _files(root) if path.as_posix() not in SKIP))
            db.execute('DELETE FROM page_blobs')
            names = list(versions or {})
        else:
            names = sorted(set(paths) - SKIP)
            db.executemany('DELETE FROM page_blobs WHERE path=?', ((name,) for name in names))
            previous = {name: (row, sig) for row, name, sig in db.execute(
                'SELECT rowid,path,signature FROM pages WHERE path IN (SELECT value FROM json_each(?))',
                (json.dumps(names),))}
            paths = [Path(name) for name in names if (root / name).is_file()]
        with ThreadPoolExecutor(max_workers=24) as pool:
            stats = pool.map(_signature, (root / p for p in paths))
            changed = [(p, sig) for p, sig in zip(paths, stats)
                       if previous.get(p.as_posix(), (None, None))[1] != sig]
            remove = (previous.keys() - {p.as_posix() for p in paths})
            for name in remove.union(p.as_posix() for p, _ in changed):
                if name in previous:
                    db.execute('DELETE FROM page_names WHERE path=?', (name,))
                    db.execute('DELETE FROM passages WHERE rowid=?', (previous[name][0],))
                    db.execute('DELETE FROM pages WHERE path=?', (name,))
            for entry in pool.map(lambda item: _entry(root, *item), changed):
                if entry:
                    row = db.execute('INSERT INTO pages VALUES (?,?,?,?,?,?,?,?,?)', entry[:9]).lastrowid
                    db.execute('INSERT INTO passages(rowid,title,body) VALUES (?,?,?)', (row, *entry[9:11]))
                    db.executemany('INSERT INTO page_names VALUES (?,?)',
                                   [(key, entry[0]) for key in entry[11]])
        if versions is not None:
            db.executemany('INSERT INTO page_blobs VALUES (?,?)',
                           ((name, versions[name]) for name in names if name in versions))
        return {'changed': len(changed), 'removed': len(remove), 'pages': db.execute('SELECT count(*) FROM pages').fetchone()[0]}


def _expansions(root, query):
    vocabulary = root / 'system/vocabulary.md'
    if not vocabulary.is_file():
        return []
    aliases = []
    for block in re.split(r'(?m)^### ', vocabulary.read_text(encoding='utf-8'))[1:]:
        match = re.findall(r'^- (?:canonical|zh|en|abbreviation|aliases): (.*)$', block, re.M)
        names = re.findall(r'`([^`]+)`', ' '.join(match))
        for name in names:
            if len(name) < 2:
                continue
            pattern = re.escape(name) if not name.isascii() else r'\b' + re.escape(name) + r'\b'
            if re.search(pattern, query, re.I):
                aliases.extend(names)
                break
    return list(dict.fromkeys(aliases))[:18]


def _qmd(root, query, semantic):
    command = 'vsearch' if semantic else 'search'
    try:
        process = subprocess.Popen(['qmd', command, query, '-c', 'nuclear-knowledge', '--files', '-n', '12'],
                                   cwd=root, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                                   text=True, start_new_session=True)
    except OSError:
        return [], 'unavailable'
    try:
        output, _ = process.communicate(timeout=25 if semantic else 3)
    except subprocess.TimeoutExpired:
        # Some CLI installations wrap Node in another launcher. Stop both.
        if os.name == 'posix':
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
        else:
            try:
                subprocess.run(['taskkill', '/PID', str(process.pid), '/T', '/F'],
                               capture_output=True, check=True, timeout=2)
            except (OSError, subprocess.SubprocessError):
                process.kill()
        process.wait()
        return [], 'timeout'
    paths = ['knowledge/' + unquote(urlsplit(row.split(',', 2)[-1]).path).lstrip('/')
             for row in output.splitlines() if 'qmd://nuclear-knowledge/' in row]
    return paths, command if process.returncode == 0 else 'unavailable'


def _challenge(db, project, query, ranked):
    """Look for a linked counterexample, or a response to the same measurement."""
    if re.search('勘误|更正|erratum|corrigendum', query, re.I):
        related = [p for p in ranked[:36] if p.startswith('knowledge/sources/') and
                   re.search(r'erratum|corrigendum', p) and re.search(r'comment|reply', p)]
        if related:
            return related[0]
    signals = ['counterexample', 'against', '反例', '反证', '争议']
    if re.search('唯一|只剩|单解|多解|精度|一个解|unique', query, re.I):
        signals.extend(['异号', '双根', '多解', '简并', '退化', '排除'])
    row = db.execute('SELECT links FROM pages WHERE path=?', (project,)).fetchone()
    if not row:
        return None
    names = json.loads(row[0])
    if not names:
        return None
    tokens = list(dict.fromkeys(_terms(' '.join(signals))))
    # The shortlist comes only from the project's actual source links.
    expression = ' OR '.join(f'"{term}"' for term in tokens)
    rows = db.execute("SELECT path,stem FROM passages JOIN pages ON pages.rowid=passages.rowid "
                      "WHERE passages MATCH ? AND note=0 AND path GLOB 'knowledge/sources/*' "
                      "AND stem IN (SELECT value FROM json_each(?)) ORDER BY bm25(passages,8,1),path LIMIT 12",
                      (expression, row[0]))
    candidates = list(rows)
    if not candidates:
        return None
    return min(candidates, key=lambda r: candidates.index(r) + .25 * names.index(r[1]))[0]


def _rank(db, query, expanded, mode, extra):
    """Fuse ranks, keeping identity hits separate from body and alias matches."""
    scores = {}
    evidence = {}
    allowed = '' if mode == 'research' else ' AND note=0'
    for text, weight, reason in [(query, 1, 'text'), (' '.join(expanded), .32, 'vocabulary')]:
        tokens = list(dict.fromkeys(_terms(text)))[:48]
        if not tokens:
            continue
        expression = ' OR '.join(f'"{t}"' for t in tokens)
        rows = db.execute('SELECT path FROM passages JOIN pages ON pages.rowid=passages.rowid '
                          'WHERE passages MATCH ?' + allowed + ' ORDER BY bm25(passages, 6, 1),path LIMIT 60', (expression,))
        for rank, (name,) in enumerate(rows):
            scores[name] = scores.get(name, 0) + weight / (12 + rank)
            evidence.setdefault(name, []).append(reason)
    for rank, name in enumerate(extra):
        if db.execute('SELECT 1 FROM pages WHERE path=?' + allowed, (name,)).fetchone():
            scores[name] = scores.get(name, 0) + .45 / (12 + rank)
            evidence.setdefault(name, []).append('qmd')
    ranked = sorted(scores, key=lambda k: (-scores[k], k))
    if mode in {'qa', 'research'} and ranked:
        # Long projects are penalized by BM25. Recover the project that owns
        # the high-ranking source(s), then surface evidence cited by that project.
        primary = ranked[:12]
        top = {Path(name).stem: rank for rank, name in enumerate(primary)}
        first = Path(primary[0]).stem
        projects = []
        for name, links in db.execute("SELECT path,links FROM pages WHERE path GLOB 'knowledge/projects/*'" + allowed):
            linked = set(json.loads(links))
            matches = top.keys() & linked
            # A single incidental citation can otherwise displace direct evidence
            # with a project, its example and an unrelated counterexample.
            if name in primary or first in matches or len(matches) >= 2:
                support = sum(1 / (2 + top[k]) for k in matches)
                projects.append((support + 5 * scores.get(name, 0), name, linked))
        if projects:
            _, project, links = max(projects)
            if project in ranked:
                ranked.remove(project)
            ranked.insert(0 if ranked and ranked[0].startswith('knowledge/research-notes/') else 1, project)
            evidence.setdefault(project, []).append('project')
            linked_sources = [p for p in ranked[:36] if p.startswith('knowledge/sources/')
                              and Path(p).stem in links]
            # Keep both the main result and a relevant challenge visible.
            challenge = _challenge(db, project, query, ranked)
            promote = linked_sources[:1]
            if challenge and challenge not in promote:
                promote.append(challenge)
            for index, source in enumerate(promote, 3):
                if source not in ranked or ranked.index(source) > index:
                    if source in ranked:
                        ranked.remove(source)
                    ranked.insert(index, source)
                    evidence.setdefault(source, []).append('counter-candidate' if source == challenge else 'project-source')
        if ranked[0].startswith('knowledge/research-notes/'):
            direct = next((p for p in ranked[:5] if not p.startswith('knowledge/research-notes/')), None)
            if direct:
                ranked.remove(direct)
                ranked.insert(0, direct)
    return [(name, evidence[name]) for name in ranked]


def _excerpt(root, row, keywords, reasons, live=False):
    name = row['path']
    path = root / name
    if not path.is_file() or path.is_symlink() or not path.resolve().is_relative_to(root / 'knowledge'):
        return None
    signature = _signature(path)
    if signature != row['signature'] and not live:
        return None
    lines = path.read_text(encoding='utf-8-sig').splitlines()
    if signature != _signature(path):
        return None
    start = lines.index('---', 1) + 1 if lines[:1] == ['---'] and '---' in lines[1:] else 0
    candidates = []
    body_lines = evidence_text('\n'.join(lines[start:])).splitlines()
    for i, line in enumerate(body_lines, start):
        if not line.strip():
            continue
        score = len(keywords.intersection(_terms(line)))
        if 'counter-candidate' in reasons and re.search(r'反例|反证|异号|双根|多解|against|counterexample', line, re.I):
            # Prefer the located result over a matching title or section name.
            score += 5 if line.startswith('|') else 2
        candidates.append((score, -i))
    _, neg = max(candidates, default=(0, 0))
    number = -neg
    excerpt = body_lines[number - start] if candidates else ''
    corrections = [link for line in body_lines if re.search('勘误|erratum|corrigendum|correction', line, re.I)
                   for link in wikilinks(line)]
    links = list(dict.fromkeys(corrections + json.loads(row['links'])))
    return {'path': name, 'line': number + 1, 'excerpt': excerpt[:320], 'match_basis': reasons,
            'provisional': bool(row['note']), 'links': links[:12]}


def discover(root, query='', doi='', arxiv='', path='', mode='qa', *, cached=False, qmd=False, semantic=False):
    """The prompt hook uses only this bounded, cached portion of the lookup."""
    root = Path(root).resolve()
    if mode not in MODES:
        raise ValueError('Unknown research mode')
    if path and (not Path(path).parts or Path(path).is_absolute() or '..' in Path(path).parts or Path(path).parts[0] not in {'knowledge','raw'}):
        raise ValueError('Expected a repository-relative knowledge or raw path')
    if (doi and not archive.doi_id(doi)) or (arxiv and not archive.arxiv_id(arxiv)):
        raise ValueError('Invalid identifier')
    doi = archive.doi_id(doi or query)
    arxiv = archive.arxiv_id(arxiv or query)
    editing = re.search(r'重命名|变量名|缩进|代码格式|开场白|口语|润色|改写|语气|措辞|排版', query)
    if editing and not (doi or arxiv or path or RESEARCH.search(query)):
        return {'route':'skip', 'scope':{'mode':mode}, 'freshness':{}, 'pages':[], 'gaps':[], 'works':[]}
    freshness = {'knowledge': 'cached' if cached else update_index(root, live=True), 'qmd': 'skipped'}
    expansion = []
    pages = []
    extra = []
    uri = (root / INDEX).as_uri() + '?mode=ro'
    with closing(sqlite3.connect(uri, uri=True, timeout=.2 if cached else 10)) as db:
        db.execute('PRAGMA mmap_size=134217728')
        db.row_factory = sqlite3.Row
        allowed = '' if mode == 'research' else ' AND note=0'
        if doi or arxiv:
            field, value = ('doi', doi) if doi else ('arxiv', arxiv)
            match = [(r[0], [field]) for r in db.execute(f'SELECT path FROM pages WHERE {field}=?' + allowed, (value,))]
        elif path:
            match = [(r[0], ['path']) for r in db.execute('SELECT path FROM pages WHERE (path=? OR original=?)' + allowed, (path, path))]
        else:
            match = [(r[0], ['identity']) for r in db.execute('SELECT path FROM pages WHERE (cite=? OR stem=?)' + allowed,
                                                             (query, query)) if query]
            if not match:
                expansion = _expansions(root, query)
                if qmd or semantic:
                    extra, freshness['qmd'] = _qmd(root, query, semantic)
                match = _rank(db, query, expansion, mode, extra)
                if db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='page_names'").fetchone():
                    exact = [row[0] for row in db.execute(
                        'SELECT path FROM page_names JOIN pages USING(path) WHERE name=?' + allowed +
                        ' ORDER BY note,path', (query.strip().casefold(),))]
                    match = [(name, ['exact-name']) for name in exact] + [
                        pair for pair in match if pair[0] not in exact]
        keywords = set(_terms(query))
        with ThreadPoolExecutor(max_workers=5) as pool:
            candidates = []
            for name, reasons in match[:5]:
                row = db.execute('SELECT * FROM pages WHERE path=?', (name,)).fetchone()
                candidates.append(pool.submit(_excerpt, root, row, keywords, reasons, not cached))
            pages = [page for future in candidates if (page := future.result())]
        if not cached and (mode == 'cite' or not (doi or arxiv or path)):
            linked = [link for page in pages[:3] for link in page['links']]
            names = {page['path'] for page in pages}
            for link in dict.fromkeys(linked):
                if len(pages) >= 9:
                    break
                for row in db.execute('SELECT * FROM pages WHERE stem=?' + allowed, (Path(link).stem,)):
                    if row['path'] not in names:
                        page = _excerpt(root, row, keywords, ['linked'], not cached)
                        if page:
                            pages.append(page)
                            names.add(row['path'])
    return {'scope': {'mode': mode, 'expansion': expansion, 'knowledge': 'knowledge/**/*.md'},
            'freshness': freshness, 'pages': pages, 'gaps': [], 'works': []}


def _bib_keys(root, parse_bib):
    bib = root / 'raw/zotero/wiki-auto-generated.bib'
    if not bib.is_file():
        return {}, set()
    keys = set()
    identities = {}
    for key, _, fields, _ in parse_bib(bib.read_text(encoding='utf-8-sig')):
        keys.add(key)
        doi = fields.get('doi', '').replace(r'\_', '_')
        for identifier in (archive.doi_id(doi), archive.arxiv_id(fields.get('eprint', ''))):
            if identifier:
                identities.setdefault(identifier, key)
    return identities, keys


def _verify(root, work, expected):
    """Only signed readable originals can satisfy an automatic reuse decision."""
    path = archive.safe_path(root, work['path'])
    if not path.is_file():
        work['status'] = 'missing'
        return
    actual = archive.digest(path)
    work.update(sha256=actual, verified_at=archive.now())
    if expected and actual != str(expected).lower():
        work['status'] = 'hash-conflict'
        return
    if path.suffix.lower() not in archive.DOCUMENTS:
        work['status'] = 'metadata-only'
        return
    info = archive.extract(path)
    work['readability'] = info['readability']
    work['edition'] = info.get('edition_hint') or work['edition']
    if info['readability'] in {'unreadable', 'access-failure'}:
        work['status'] = 'unreadable'
    elif expected:
        work['status'] = 'found-usable'


def _manifest(root, work, expected):
    file = archive.safe_path(root, work['path'])
    work['manifest'] = work['path']
    if not file.is_file():
        work['status'] = 'missing'
        return
    if not expected or archive.digest(file) != str(expected).lower():
        work['status'] = 'hash-conflict' if expected else 'candidate-needs-identification'
        return
    payload = archive.load_json(file, {})
    members = payload.get('files', []) if isinstance(payload, dict) else []
    if not isinstance(members, list) or not all(isinstance(m, dict) for m in members):
        raise ValueError('Invalid manifest files')
    attachments = {'supplement', 'erratum', 'license', 'metadata', 'translation'}
    main = [m for m in members if m.get('role') == 'main']
    if len(main) != 1 or any(m.get('role') not in attachments | {'main'} for m in members):
        main = [m for m in members if m.get('source_page') == work['source'] or
                work['doi'] and archive.doi_id(m.get('doi', '')) == work['doi']]
    if len(main) != 1:
        work.update(status='collection', member_count=len(members))
        return
    work['attachments'] = [{'path': m.get('path'), 'role': m['role']} for m in members if m.get('role') in attachments]
    work['path'] = main[0].get('path') or main[0].get('raw_file')
    _verify(root, work, main[0].get('sha256'))


def _work(root, source, meta, bib, reason, *, verify=True):
    doi = archive.source_doi(meta)
    arxiv = archive.arxiv_id(meta.get('arxiv', ''))
    identities, keys = bib
    key = str(meta.get('citation_key') or '').strip()
    if key.lower() in {'', 'null', '~'}:
        key = identities.get(doi) or identities.get(arxiv)
    version = re.search(r'v(\d+)(?:\.pdf)?$', str(meta.get('arxiv') or ''))
    work = {'source': source, 'authors': meta.get('authors', []), 'arxiv_version': version[1] if version else '', 'doi': doi, 'arxiv': arxiv, 'path': meta.get('raw_file'),
            'title': meta.get('title_original') or meta.get('title'), 'role': meta.get('role', 'main'),
            'citation_key': key, 'citation_status': 'exported' if key in keys else 'pending' if key else 'missing-key',
            'match_basis': reason, 'reading_depth': meta.get('reading_depth') or 'unknown', 'attachments': [],
            'edition': meta.get('edition') or 'unknown', 'verified_at': 'unknown', 'status': 'candidate-needs-identification'}
    if arxiv and not version:
        filename = Path(str(work['path'])).stem.lower()
        revision = re.search(re.escape(arxiv) + r'v(\d+)', filename)
        if revision:
            work['arxiv_version'] = revision[1]
    if not work['path']:
        work['status'] = 'metadata-only'
        return work
    if not verify:
        work['status'] = 'candidate-not-checked'
        return work
    try:
        if str(work['path']).endswith('.json'):
            _manifest(root, work, meta.get('raw_sha256'))
        else:
            _verify(root, work, meta.get('raw_sha256'))
    except (OSError, ValueError, TypeError) as error:
        work.update(status='unavailable', error=str(error))
    return work


def _indexed_records(root, result, query, doi, arxiv, path):
    """Load just the matching works from the same generation as catalog.json."""
    home = root / archive.HOME
    index = home / 'index.sqlite'
    catalog = home / 'catalog.json'
    if not index.is_file() or not catalog.is_file():
        return None
    try:
        snapshot = archive.catalog_header(home)
        with closing(sqlite3.connect(index.as_uri() + '?mode=ro', uri=True)) as db:
            db.execute('BEGIN')
            metadata = archive.current_metadata(db, snapshot)
            keys = ['file:' + w['path'] for w in result['works'] if w.get('path')]
            if doi:
                keys.append('doi:' + doi)
            elif arxiv:
                keys.append('arxiv:' + arxiv)
            elif path.startswith('raw/'):
                keys.append('file:' + path)
            ids = [row[0] for row in db.execute('SELECT DISTINCT work_id FROM identities '
                       'WHERE identity IN (SELECT value FROM json_each(?))', (json.dumps(keys),))]
            # A title can match an existing Wiki page and a different, as yet
            # unstudied paper. Preserve both routes for bibliographic discovery.
            title_search = bool(query and result['scope']['mode'] == 'cite' and not (doi or arxiv))
            if not path and (not ids or title_search):
                tokens = re.findall(r'\w+', doi or arxiv or query)[:18]
                if tokens:
                    phrase = ' AND '.join(f'"{word}"' for word in tokens)
                    ids.extend(row[0] for row in db.execute('SELECT work_id FROM search WHERE search MATCH ? '
                                                            'ORDER BY bm25(search) LIMIT 5', (phrase,)))
            records = [json.loads(row[0]) for row in db.execute('SELECT data FROM work_records '
                       'WHERE work_id IN (SELECT value FROM json_each(?))', (json.dumps(ids),))]
    except (sqlite3.Error, ValueError, KeyError, TypeError):
        return None
    result['freshness']['catalogue'] = metadata['updated_at']
    result['scope']['catalogue'] = metadata['scan_roots']
    return records


def _catalogue(root, result, query, doi, arxiv, path, bib):
    records = _indexed_records(root, result, query, doi, arxiv, path)
    works = result['works']
    has_original = any(w['status'] == 'found-usable' for w in works)
    if records is None:
        if has_original or path:
            return
        legacy = archive.find(root, query=query, doi=doi, arxiv=arxiv, limit=5)
        result['freshness']['catalogue'] = legacy.get('index_updated_at', 'unknown')
        result['scope']['catalogue'] = legacy.get('scope', [])
        records = legacy['results']
    for item in records:
        files = item['artifacts']
        attachments = [{'path': a['path'], 'role': a['role']} for a in files if a['role'] != 'main']
        related = [w for w in works if 'file:' + str(w['path']) in item['identity_keys']]
        for work in related:
            original = next((a for a in files if a['path'] == work['path']), None)
            if original and original.get('sha256') == work.get('sha256'):
                work['role'] = original['role']
                if original.get('edition') not in (None, 'unknown'):
                    work['edition'] = original['edition']
                if original.get('identity_conflict'):
                    work['status'] = 'candidate-needs-identification'
                elif work['match_basis'] == 'path' and archive.is_usable(original):
                    work['status'] = 'found-usable'
            if attachments:
                work['attachments'] = attachments
        if any(w['status'] == 'found-usable' for w in related):
            continue
        preferred = item.get('preferred_artifact')
        artifact = next((a for a in files if a['path'] == preferred), None)
        if not artifact or any(w['path'] == preferred for w in works):
            continue
        source = next((s for s in item['sources'] if preferred in s.get('artifact_paths', [])), {})
        meta = dict(source, raw_file=preferred, role=artifact['role'], edition=artifact['edition'],
                    title=source.get('title', item.get('title')))
        if not source:
            meta['authors'] = artifact.get('extraction', {}).get('pdf_author') or []
        identity = ('doi:' + doi) if doi else ('arxiv:' + arxiv) if arxiv else ''
        registered = not identity or identity in item['identity_keys']
        if registered and archive.is_usable(artifact):
            meta['raw_sha256'] = artifact['sha256']
        if registered and (doi or arxiv) and not source:
            meta.update(doi=doi, arxiv=arxiv)
        reason = 'metadata-or-indexed-text'
        if identity:
            reason = 'registered-identifier' if registered else 'unverified-identifier-mention'
        work = _work(root, source.get('path'), meta, bib, reason)
        work['attachments'] = attachments
        works.append(work)


def _filenames(root, query, doi, arxiv):
    """Bound a stale-catalogue fallback to names relevant to this request."""
    tokens = [t for t in _terms(doi or arxiv or query) if len(t) >= 3]
    if not tokens:
        return []
    needle = max(tokens, key=len)
    directories = [d for d in archive.DEFAULT_ROOTS if (root / d).is_dir()]
    if not directories:
        return []
    try:
        files = subprocess.run(['rg', '--files', '--no-ignore', '-0', '--iglob', f'*{needle}*', *directories],
                               cwd=root, capture_output=True, timeout=15, check=False)
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return []
    candidates = []
    for name in files.stdout.split(b'\0'):
        path = Path(os.fsdecode(name))
        if path.suffix.lower() not in archive.DOCUMENTS:
            continue
        if (doi or arxiv) and archive.norm(doi or arxiv) not in archive.norm(path.stem):
            continue
        try:
            archive.safe_path(root, path)
        except ValueError:
            continue
        overlap = len(set(tokens).intersection(_terms(path.stem)))
        candidates.append((-overlap, path.as_posix()))
    return [name for _, name in sorted(candidates)[:5]]


def find(root, *, query='', doi='', arxiv='', path='', mode='qa', qmd=False, semantic=False):
    root = Path(root).resolve()
    if not any((query.strip(), doi, arxiv, path)):
        raise ValueError('Supply a query or identifier')
    result = discover(root, query, doi, arxiv, path, mode, qmd=qmd, semantic=semantic)
    doi, arxiv = archive.doi_id(doi or query), archive.arxiv_id(arxiv or query)
    if result.get('route') == 'skip':
        return result
    # The prompt hook uses discover() with the standard library alone.
    # Only full lookups need the bibliography parser and its YAML dependency.
    if __package__:
        from .wiki_citation_io import parse_bib, source_metadata
    else:
        from wiki_citation_io import parse_bib, source_metadata
    try:
        bib = _bib_keys(root, parse_bib)
    except (OSError, ValueError):
        bib = {}, set()
        result['gaps'].append({'status': 'bibliography-unavailable'})
    works = result['works']
    for page in result['pages']:
        name = page['path']
        if not name.startswith('knowledge/sources/'):
            continue
        if 'linked' in page['match_basis'] and (doi or arxiv or path):
            continue
        try:
            meta, _ = source_metadata(root / name)
        except ValueError:
            result['gaps'].append({'source': name, 'status': 'invalid-source'})
            continue
        # For an open question keep linked papers as navigation targets. Hash the
        # first relevant original, and always verify explicitly selected identities.
        verify = bool(doi or arxiv or path or not works or 'identity' in page['match_basis'])
        work = _work(root, name, meta, bib, 'live-source-' + page['match_basis'][0], verify=verify)
        works.append(work)
    if path.startswith('raw/') and not works:
        archive.safe_path(root, path)
        works.append(_work(root, None, {'raw_file': path}, bib, 'path'))
    _catalogue(root, result, query, doi, arxiv, path, bib)
    if not path and not any(w['status'] == 'found-usable' for w in works):
        if doi or arxiv or not works or mode == 'cite':
            for name in _filenames(root, query, doi, arxiv):
                if not any(w['path'] == name for w in works):
                    works.append(_work(root, None, {'raw_file':name}, bib, 'filename'))
    result['gaps'].extend({'source': w['source'], 'status': w['status']} for w in works
                          if w['status'] not in {'found-usable', 'candidate-not-checked'})
    if not works:
        result['gaps'].append({'status':'no-original-in-checked-scope'})
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['find', 'index'])
    parser.add_argument('--root', default='.')
    for flag in ('query','doi','arxiv','path'):
        parser.add_argument('--' + flag, default='')
    parser.add_argument('--mode', choices=MODES, default='qa')
    parser.add_argument('--qmd', action='store_true', help='Fuse QMD keyword results')
    parser.add_argument('--semantic', action='store_true', help='Fuse QMD vector results')
    args = vars(parser.parse_args())
    action = args.pop('action')
    try:
        if action == 'index':
            result = update_index(args['root'])
        else:
            result = find(**args)
            # Explicit research calls renew the observer even in clients
            # without prompt events. Library calls and tests stay synchronous.
            root = Path(args['root']).resolve()
            if result.get('route') != 'skip' and root == Path(__file__).resolve().parents[2]:
                if __package__:
                    from .wiki_refresh import wake
                else:
                    from wiki_refresh import wake
                try:
                    wake(root)
                except (OSError, RuntimeError, ValueError):
                    result['gaps'].append({'status': 'observer-unavailable'})
    except (OSError, ValueError, RuntimeError, sqlite3.Error) as error:
        print(json.dumps({'error': str(error), 'status': 'lookup-incomplete'}, ensure_ascii=False))
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == '__main__':
    sys.exit(main())
