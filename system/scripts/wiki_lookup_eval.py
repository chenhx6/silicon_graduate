"""Evaluate discovery only. Run from the repository root. Emit JSON to stdout."""
import argparse
from collections import Counter
import hashlib
import json
import math
from pathlib import Path
import re
import subprocess
import time
from urllib.parse import unquote, urlsplit

FIXTURE = Path(__file__).resolve().parents[1] / 'tests/fixtures/wiki_lookup_cases.json'
FROZEN = '724a0679d326232d7a498d0b3bcc982800dd1677a23ee16a78c0ed973d4639d9'


def digest(data):
    return hashlib.sha256(data).hexdigest()


def snapshot(root):
    corpus = {}
    checksum = hashlib.sha256()
    for path in sorted((root / 'knowledge').rglob('*.md')):
        name = path.relative_to(root).as_posix()
        data = path.read_bytes()
        checksum.update(f'{name}\0{digest(data)}\n'.encode())
        corpus[name] = data.decode('utf-8')
    return corpus, checksum.hexdigest()


def check_inputs(root, corpus, cases):
    drift = []
    for case in cases:
        for evidence in case['expected']:
            lines = corpus.get(evidence['path'], '').splitlines()
            if not any(digest(line.encode()) == evidence['anchor_sha256'] for line in lines):
                drift.append([case['id'], evidence['path']])
        if 'work' in case:
            work = case['work']
            path = root / work['path']
            if not path.is_file() or digest(path.read_bytes()) != work['sha256']:
                drift.append([case['id'], work['path']])
    return drift


def eligible(path, mode):
    return path != 'knowledge/index.md' and (
        mode == 'research' or not path.startswith('knowledge/research-notes/'))


def text_of(request):
    return next(request[key] for key in ('doi', 'arxiv', 'path', 'query') if request.get(key))


def current(root, corpus, request):
    works = []
    sources = []
    if 'query' not in request:
        from local_literature_archive import find
        result = find(root, doi=request.get('doi', ''), arxiv=request.get('arxiv', ''))
        for item in result['results']:
            works.append({'path': item['preferred_artifact'], 'status': item['status']})
            if item['status'] == 'found-usable':
                sources.extend(source['path'] for source in item['sources'] if source['path'] in corpus)
    pages, route = search_pages(root, corpus, request)
    return {'pages': [{'path': path} for path in sources + pages], 'works': works, 'route': route}


def search_pages(root, corpus, request):
    """Existing QMD lexical command, with literal live fallback on empty results."""
    text = text_of(request)
    command = ['qmd', 'search', text, '-c', 'nuclear-knowledge', '--json', '-n', '10']
    try:
        result = subprocess.run(command, cwd=root, capture_output=True, text=True,
                                check=True, timeout=10)
        names = ['knowledge/' + unquote(urlsplit(row['file']).path.lstrip('/'))
                 for row in json.loads(result.stdout)]
        paths = [name for name in names if name in corpus and eligible(name, request['mode'])]
        if paths:
            return paths, 'qmd'
        reason = 'empty'
    except (OSError, subprocess.SubprocessError, ValueError, KeyError) as exc:
        reason = type(exc).__name__
    literal = text.casefold()
    paths = [path for path, body in corpus.items()
             if eligible(path, request['mode']) and literal in body]
    return paths, 'literal/' + reason


def terms(request):
    text = text_of(request).casefold()
    if 'query' not in request:
        return {text}
    words = set(re.findall(r'[a-z0-9]+(?:\.[0-9]+)*', text))
    for span in re.findall(r'[一-鿿]+', text):
        words.update(span[i:i+2] for i in range(len(span)-1))
    return words


def keyword(corpus, request):
    """Sum inverse document frequencies once per matching term."""
    vocabulary = terms(request)
    counts = Counter()
    matches = {}
    for path, text in corpus.items():
        if eligible(path, request['mode']):
            hits = sorted(word for word in vocabulary if word in text)
            if hits:
                matches[path] = hits
                counts.update(hits)
    weights = {word: math.log((1 + len(corpus)) / count) for word, count in counts.items()}
    scores = {path: sum(weights[word] for word in hits) for path, hits in matches.items()}
    ranked = sorted(scores, key=lambda path: (-scores[path], path))
    return {'pages': [{'path': name} for name in ranked[:5]]}


def score(case, response, elapsed, backend):
    paths = list(dict.fromkeys(page['path'] for page in response['pages']))[:5]
    row = {'id': case['id'], 'split': case['split'], 'kind': case['kind'],
           'top5': paths, 'search_ms': round(elapsed * 1000, 2)}
    if 'route' in response:
        row['route'] = response['route']
    if case['kind'] == 'skip':
        row['empty'] = not paths and not response.get('works')
        return row
    rank = next((i for i, path in enumerate(paths, 1) if path in case['accepted_pages']), None)
    row.update(first_rank=rank, hit=rank is not None)
    if case['counterexample']:
        row['counter'] = case['counterexample'] in paths
    if 'work' in case and backend != 'keyword':
        works = response['works']
        first = works[0] if works else {}
        row['work'] = all(first.get(key) == case['work'][key] for key in ('path', 'status'))
        row['first_work'] = {key: first.get(key) for key in ('path', 'status')}
    return row


def totals(rows):
    result = {}
    for metric, kind in [('hit', 'topic'), ('hit', 'identity'), ('counter', None),
                         ('work', None), ('empty', None)]:
        values = [row[metric] for row in rows if metric in row and (not kind or row['kind'] == kind)]
        if values:
            result[kind or metric] = [sum(values), len(values)]
    return result


def observations(root):
    """Count observable turns. A reviewer still checks actual decisions."""
    folder = root / 'tmp/wiki-lookup'
    orders = Counter()
    targeted = Counter()
    missing_stop = 0
    for path in sorted(folder.glob('*.json')):
        if not re.fullmatch(r'[a-f0-9]{64}\.json', path.name) or path.is_symlink():
            continue
        try:
            turn = json.loads(path.read_text(encoding='utf-8'))
        except (FileNotFoundError, ValueError):
            continue
        if 'order' not in turn:
            missing_stop += 1
            continue
        orders[turn['order']] += 1
        targeted.update(hit['order'] for hit in turn.get('targeted', []))
    return {'turns': sum(orders.values()), 'without_stop': missing_stop,
            'orders': orders, 'targeted_author_year': targeted}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path.cwd())
    parser.add_argument('--split', choices=['dev', 'sealed', 'all'], default='dev')
    parser.add_argument('--backend', choices=['baseline', 'current', 'keyword', 'lookup', 'check', 'observations'],
                        default='baseline')
    parser.add_argument('--qmd', action='store_true', help='Enable QMD in the integrated lookup')
    parser.add_argument('--semantic', action='store_true', help='Enable QMD and semantic lookup')
    args = parser.parse_args()
    if args.backend == 'observations':
        print(json.dumps(observations(args.root.resolve()), indent=2))
        return 0
    options = {}
    if args.qmd or args.semantic:
        if args.backend != 'lookup':
            parser.error('--qmd and --semantic require --backend lookup')
        options['qmd'] = True
        if args.semantic:
            options['semantic'] = True
    data = FIXTURE.read_bytes()
    if digest(data) != FROZEN:
        parser.error('fixture hash differs from frozen benchmark')
    cases = [case for case in json.loads(data)['cases']
             if args.split in ('all', case['split'])]
    root = args.root.resolve()
    corpus, sha = snapshot(root)
    report = {'fixture_sha256': FROZEN, 'script_sha256': digest(Path(__file__).read_bytes()),
              'knowledge_sha256': sha, 'documents': len(corpus), 'split': args.split,
              'cases': len(cases), 'drift': check_inputs(root, corpus, cases)}
    if args.backend == 'lookup':
        from wiki_lookup import find
        report['lookup_options'] = options
        report['lookup_sha256'] = digest(Path(__file__).with_name('wiki_lookup.py').read_bytes())
    backends = ['current', 'keyword'] if args.backend == 'baseline' else [args.backend]
    if 'current' in backends:
        report['archive_script_sha256'] = digest(Path(__file__).with_name('local_literature_archive.py').read_bytes())
    if 'current' in backends or 'keyword' in backends:
        folded = {path: text.casefold() for path, text in corpus.items()}
    for backend in backends:
        if backend == 'check':
            continue
        rows = []
        for case in cases:
            request = case['request']
            start = time.perf_counter()
            if backend == 'current':
                response = current(root, folded, request)
            elif backend == 'keyword':
                response = keyword(folded, request)
            else:
                response = find(root, **request, **options)
            rows.append(score(case, response, time.perf_counter() - start, backend))
        report[backend] = {'rows': rows, 'totals': {
            split: totals([row for row in rows if row['split'] == split])
            for split in sorted({row['split'] for row in rows})}}
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return int(bool(report['drift']))


if __name__ == '__main__':
    raise SystemExit(main())
