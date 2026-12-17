#!/usr/bin/env python3
"""Incremental readability checks for Markdown and TeX edited in a turn."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing, nullcontext
from dataclasses import asdict
from hashlib import sha256
from itertools import islice
import json
import os
from pathlib import Path
import signal
import shutil
import sqlite3
import stat
import subprocess
import sys
import zlib
from tempfile import NamedTemporaryFile, TemporaryFile
from time import monotonic, time

from documents_qa import ROOT, SCOPES, Issue, PassedChecks, check_bytes, check_render, in_scope, markdown_lines

MAX_REPAIRS = 2
WORK_TIMEOUT_SECONDS = 35
RECEIPT_TIMEOUT_SECONDS = 3
HOOK_EVENTS = {'UserPromptSubmit', 'Stop'}
TRACE_PREFIX = b'documents_qa_trace '
DOCUMENT_ROOTS = (*SCOPES, 'raw/writing/gpt', 'raw/proposal')


def document_names(root):
    """Enumerate authoring paths only, including documents created outside Git."""
    folders = []
    for scope in DOCUMENT_ROOTS:
        path = root / scope
        if path.is_dir() and path.resolve() == path:
            folders.append(scope)
    if shutil.which('rg'):
        args = ['rg', '--files', '--hidden', '--no-require-git', '--no-ignore-global', '-0']
        for paths in (['--max-depth', '1', '.'], folders):
            if not paths:
                continue
            result = subprocess.run([*args, *paths], cwd=root, capture_output=True)
            if result.returncode not in (0, 1):
                raise OSError(result.stderr.decode(errors='replace'))
            for raw in result.stdout.split(b'\0'):
                if raw:
                    name = Path(os.fsdecode(raw)).as_posix()
                    if in_scope(name, delivery=True):
                        yield name
        return
    for path in root.iterdir():
        if in_scope(path.name, delivery=True):
            yield path.name
    for scope in folders:
        for directory, _, files in os.walk(root / scope):
            for filename in files:
                name = (Path(directory) / filename).relative_to(root).as_posix()
                if in_scope(name, delivery=True):
                    yield name


def stamp(info):
    if not stat.S_ISREG(info.st_mode):
        return None
    return f'{info.st_dev}:{info.st_ino}:{info.st_size}:{info.st_mtime_ns}:{info.st_ctime_ns}'


def inventory(root):
    # Directory scans skip links. Reject a link substituted for a document
    # before reading any bytes, including when the file has the same size.
    names = sorted(name for name in set(document_names(root))
                   if not any(part.startswith('.env') for part in Path(name).parts))
    def version(name):
        try:
            return stamp((root / name).lstat())
        except FileNotFoundError:
            return None

    with ThreadPoolExecutor(max_workers=24) as workers:
        versions = workers.map(version, names)
        return {name: version for name, version in zip(names, versions) if version is not None}


def read_version(root, name, expected):
    path = root / name
    with path.open('rb') as stream:
        if stamp(os.fstat(stream.fileno())) != expected:
            raise OSError(f'Document replaced before QA: {name}')
        data = stream.read()
        if stamp(os.fstat(stream.fileno())) != expected:
            raise OSError(f'Document changed during QA: {name}')
    return data


def changed_documents(root, versions):
    """Overlap filesystem reads while keeping the comparison order and memory bounded."""
    def read(name):
        data = read_version(root, name, versions[name])
        return name, data, sha256(data).hexdigest()

    names = iter(versions)
    with ThreadPoolExecutor(max_workers=8) as workers:
        while batch := list(islice(names, 32)):
            yield from workers.map(read, batch)


def baseline(root, cache, versions):
    """Share immutable prior bytes across turns. No document lint runs on submit."""
    cache.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(cache / 'documents.sqlite', timeout=WORK_TIMEOUT_SECONDS - 4)) as db, db:
        db.execute('CREATE TABLE IF NOT EXISTS documents(name TEXT PRIMARY KEY, stamp TEXT, digest TEXT)')
        db.execute('CREATE TABLE IF NOT EXISTS contents(digest TEXT PRIMARY KEY, body BLOB, retired REAL)')
        db.execute('BEGIN IMMEDIATE')
        known = {name: (version, digest) for name, version, digest in db.execute('SELECT * FROM documents')}
        changed = [name for name, version in versions.items() if known.get(name, (None,))[0] != version]
        missing = known.keys() - versions.keys()
        if changed or missing:
            db.executemany('DELETE FROM documents WHERE name=?', [(name,) for name in missing])
            def capture(name):
                data = read_version(root, name, versions[name])
                return sha256(data).hexdigest(), zlib.compress(data, 1)
            with ThreadPoolExecutor(max_workers=20) as workers:
                for name, saved in zip(changed, workers.map(capture, changed)):
                    digest, compressed = saved
                    db.execute('INSERT OR IGNORE INTO contents VALUES (?,?,NULL)', (digest, compressed))
                    db.execute('INSERT OR REPLACE INTO documents VALUES (?,?,?)', (name, versions[name], digest))
            # A concurrent turn can still need the previous version after a replacement.
            db.execute('UPDATE contents SET retired=? WHERE retired IS NULL AND digest NOT IN (SELECT digest FROM documents)', (time(),))
            db.execute('UPDATE contents SET retired=NULL WHERE retired IS NOT NULL AND digest IN (SELECT digest FROM documents)')
            db.execute('DELETE FROM contents WHERE retired < ?', (time() - 7 * 86400,))
        before = {name: [version, digest] for name, version, digest in db.execute('SELECT * FROM documents ORDER BY name')}
        # Concurrent turns can share the same baseline without duplicating it in every receipt.
        encoded = json.dumps(before, separators=(',', ':')).encode()
        identifier = sha256(encoded).hexdigest()
        db.execute('CREATE TABLE IF NOT EXISTS baselines(id TEXT PRIMARY KEY, versions BLOB, used REAL)')
        db.execute('INSERT OR IGNORE INTO baselines VALUES (?,?,?)', (identifier, zlib.compress(encoded, 1), time()))
        db.execute('UPDATE baselines SET used=? WHERE id=? AND used<?', (time(), identifier, time() - 86400))
        db.execute('DELETE FROM baselines WHERE used<?', (time() - 7 * 86400,))
        return identifier


def load_baseline(cache, state):
    if state.get('version') == 2:
        return state['before']
    with closing(sqlite3.connect((cache / 'documents.sqlite').as_uri() + '?mode=ro', uri=True)) as db:
        row = db.execute('SELECT versions FROM baselines WHERE id=?', (state['baseline'],)).fetchone()
    if not row:
        raise ValueError('Document baseline has expired')
    data = zlib.decompress(row[0])
    if sha256(data).hexdigest() != state['baseline']:
        raise ValueError('Document baseline is corrupt')
    return json.loads(data)


def issue_signatures(data, issues):
    if not issues:
        return []
    lines = data.removeprefix(b'\xef\xbb\xbf').split(b'\n')
    return [sha256(json.dumps([issue.code, issue.reason]).encode() + b'\0'
                   + lines[issue.line - 1].removesuffix(b'\r')).hexdigest()
            for issue in issues]

def math_blocks(data):
    """Keep the original table/paragraph context and the first physical line."""
    if not data or not any(token in data for token in (b'$', b'math', rb'\(', rb'\[')):
        return []
    try:
        lines = data.decode('utf-8-sig').replace('\r\n', '\n').split('\n')
    except UnicodeDecodeError:
        return []  # check_bytes reports the encoding error
    blocks = []
    start = None
    display = False
    for number, (line, mode) in enumerate(markdown_lines(lines + ['']), 1):
        if mode == 'math':
            # Render a fenced math block as display math, including its two delimiters.
            if start is None:
                start = number - 1
            if number <= len(lines) and lines[number].lstrip().startswith(('```', '~~~')):
                blocks.append((start, '$$\n' + '\n'.join(lines[start:number]) + '\n$$'))
                start = None
            continue
        if mode == 'markdown' and line.strip():
            if start is None:
                start = number
            if line.strip() == '$$':
                display = not display
        elif start is not None and (not display or number > len(lines) or mode is None):
            text = '\n'.join(lines[start-1:number-1])
            if '$' in text or r'\(' in text or r'\[' in text:
                blocks.append((start, text))
            start = None
            display = False
    return blocks


def render_issues(cache, name, blocks, old_blocks, syntax):
    # Compare multisets so a moved paragraph stays clean, while a new duplicate
    # still gets checked. Pandoc positions refer to the compact input below.
    prior = Counter(text for _, text in old_blocks)
    lines, positions = [], []
    for start, text in blocks:
        if prior[text]:
            prior[text] -= 1
            continue
        paragraph = text.split('\n')
        lines.extend(paragraph)
        positions.extend(range(start, start + len(paragraph)))
        lines.append('')
        positions.append(start + len(paragraph) - 1)
    if not lines:
        return []
    issues = check_render(cache, [name], contents={name: '\n'.join(lines).encode('utf-8')})
    diagnosed = {issue.line for issue in syntax if issue.code.startswith(('MATH_', 'TEX_'))}
    results = []
    for issue in issues:
        if issue.code == 'PANDOC_ERROR':
            raise OSError(f'{name}: {issue.reason}')
        original = positions[issue.line - 1]
        if original not in diagnosed:
            results.append(Issue(name, original, issue.code, issue.reason))
    return results


def previous_bytes(db, previous):
    if not previous:
        return b''
    if db is None:
        raise ValueError('Document baseline has expired')
    row = db.execute('SELECT body FROM contents WHERE digest=?', (previous[1],)).fetchone()
    if not row:
        raise ValueError('Document baseline has expired')
    data = zlib.decompress(row[0])
    if sha256(data).hexdigest() != previous[1]:
        raise ValueError('Invalid cached document version')
    return data


def syntax_delta(root, cache, state, versions):
    before = load_baseline(cache, state)
    changed = {name: stamp for name, stamp in versions.items()
               if name not in before or before[name][0] != stamp}
    state['reuse'] = {'full': 0, 'static': 0, 'delta': 0, 'turn': 0}
    if not changed:
        return {}, [], [], []
    passed = PassedChecks(root)
    if not passed.identity or state.get('checker') != passed.identity:
        state['checked'] = {}
    state['checker'] = passed.identity
    database = cache / 'documents.sqlite'
    # Version 2 snapshots may be entirely inline, with no database yet.
    connection = nullcontext(None)
    if database.is_file():
        connection = closing(sqlite3.connect(database.as_uri() + '?mode=ro', uri=True))
    try:
        with connection as db:
            return check_changes(root, cache, state, changed, before, db, passed)
    finally:
        passed.flush()


def check_changes(root, cache, state, changed, before, db, passed):
    files, new_issues, inherited_issues = {}, [], []
    checked = state.setdefault('checked', {})
    reuse = state['reuse']
    render_errors = []
    for name, data, digest in changed_documents(root, changed):
        previous = before.get(name)
        if previous and previous[1] == digest:
            continue
        files[name] = digest
        markdown = Path(name).suffix.lower() in {'.md', '.markdown'}
        if passed.has(name, digest, 'render' if markdown else 'static'):
            reuse['full'] += 1
            continue
        prior = checked.get(name)
        if prior and prior['digest'] == digest:
            reuse['turn'] += 1
            new_issues.extend(Issue(**item) for item in prior['new'])
            inherited_issues.extend(Issue(**item) for item in prior['inherited'])
            continue
        # A clean delta can leave old formulas unchecked. Only the same
        # baseline may reuse it, and it never proves a full document render.
        delta = 'delta:' + (previous[1] if previous else '')
        if passed.has(name, digest, delta):
            reuse['delta'] += 1
            continue
        if passed.has(name, digest, 'static'):
            reuse['static'] += 1
            findings = []
        else:
            findings = check_bytes(name, data)
        blocks = math_blocks(data) if markdown else []
        old = previous_bytes(db, previous) if blocks or findings else b''
        old_blocks = math_blocks(old) if blocks else []
        inherited = []
        try:
            rendered = render_issues(cache, name, blocks, old_blocks, findings)
            findings.extend(rendered)
            if rendered and old_blocks:
                inherited = render_issues(cache, name, old_blocks, blocks, [])
        except (OSError, RuntimeError, subprocess.TimeoutExpired) as exc:
            render_errors.append(Issue(name, 1, 'RENDER_TOOL_ERROR', str(exc)))
        record = {'digest': digest, 'new': [], 'inherited': []}
        if findings:
            if old:
                inherited.extend(check_bytes(name, old))
            original = Counter(issue_signatures(old, inherited))
            for issue, signature in zip(findings, issue_signatures(data, findings)):
                if original[signature]:
                    original[signature] -= 1
                    inherited_issues.append(issue)
                    record['inherited'].append(asdict(issue))
                else:
                    new_issues.append(issue)
                    record['new'].append(asdict(issue))
        if not render_errors or render_errors[-1].path != name:
            checked[name] = record
            if not findings:
                passed.record(name, digest, 'static')
                if markdown:
                    passed.record(name, digest, delta)
    return files, new_issues, inherited_issues, render_errors


def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(mode='w', dir=path.parent, encoding='utf-8', delete=False) as handle:
        json.dump(value, handle, ensure_ascii=True)
        handle.write('\n')
    Path(handle.name).replace(path)


class ExecutionTrace:
    def __init__(self, stream=None):
        self.started = self.entered = monotonic()
        self.stage = 'startup'
        self.stages = {}
        self.stream = stream

    def details(self):
        return {'stage': self.stage, 'elapsed_seconds': round(monotonic() - self.started, 3),
                'completed_stages_seconds': dict(self.stages)}

    def enter(self, stage):
        current = monotonic()
        self.stages[self.stage] = round(current - self.entered, 3)
        self.stage, self.entered = stage, current
        if self.stream:
            print(TRACE_PREFIX.decode('ascii') + json.dumps(self.details()), file=self.stream, flush=True)


def turn_key(payload):
    identity = [payload.get('session_id'), payload.get('turn_id')]
    if all(isinstance(value, str) and value for value in identity):
        return sha256(json.dumps(identity).encode()).hexdigest()
    return None


def turn_cache(root):
    cache = root / 'tmp' / 'documents-qa' / 'hooks'
    if not cache.resolve().is_relative_to(root):
        raise ValueError('scratch directory resolves outside the project')
    return cache


def turn_receipt(cache, key, status, *, files=None, issues=None, inherited_issues=None,
                 repairs=0, event='Stop', execution=None):
    value = {'schema': 'wiki-document-turn-qa-v1', 'status': status,
             'delivery_allowed': status == 'passed', 'files': files or {}, 'issues': issues or [],
             'inherited_issues': inherited_issues or [], 'repairs': repairs, 'reports': [],
             'event': event, 'execution': execution or {},
             'boundary': 'Checks newly introduced Markdown and TeX readability issues in changed documents.'}
    save(cache / f'{key}-qa.json', value)
    return value


def handle(root, payload, trace=None):
    root = root.resolve()
    event = payload.get('hook_event_name')
    if not isinstance(event, str) or event not in HOOK_EVENTS:
        return {}
    key = turn_key(payload)
    if key is None:
        return {'systemMessage': 'documents_QA not_checked: missing session/turn identifiers; run delivery QA explicitly.'}
    trace = trace or ExecutionTrace()
    trace.enter('turn_state')
    cache = turn_cache(root)
    state_path = cache / f'{key}.json'
    if event == 'UserPromptSubmit':
        if not state_path.exists():
            trace.enter('document_inventory')
            versions = inventory(root)
            trace.enter('baseline_documents')
            before = baseline(root, cache, versions)
            trace.enter('baseline_write')
            save(state_path, {'version': 3, 'baseline': before, 'repairs': 0, 'execution': trace.details()})
        return {}
    qa_path = cache / f'{key}-qa.json'
    if not state_path.is_file():
        if qa_path.is_file():
            error = json.loads(qa_path.read_text(encoding='utf-8'))
            if isinstance(error, dict) and error.get('status') == 'tool_error':
                issue = next(iter(error.get('issues') or []), {})
                return error_message(error.get('event', 'UserPromptSubmit'), issue,
                                     error.get('execution') or {}, qa_path.relative_to(root))
        turn_receipt(cache, key, 'not_checked', issues=[{'code': 'BASELINE_MISSING'}], execution=trace.details())
        return {'systemMessage': 'documents_QA has no baseline for this turn; delivery not verified. Run QA explicitly.'}
    state = json.loads(state_path.read_text(encoding='utf-8'))
    if state.get('version') not in (2, 3):
        turn_receipt(cache, key, 'not_checked', issues=[{'code': 'BASELINE_VERSION'}], execution=trace.details())
        return {'systemMessage': 'documents_QA baseline predates the current checker. Check edited documents explicitly.'}
    trace.enter('document_inventory')
    versions = inventory(root)
    trace.enter('document_comparison')
    files, findings, inherited, errors = syntax_delta(root, cache, state, versions)
    if files:
        save(state_path, state)
    issues = [asdict(issue) for issue in findings]
    status = 'passed' if files else 'not_checked'
    if issues:
        status = 'failed'
    elif errors:
        status = 'tool_error'
    trace.enter('receipt_write')
    turn_receipt(cache, key, status, files=files, issues=issues + [asdict(i) for i in errors],
                 inherited_issues=[asdict(i) for i in inherited],
                 repairs=state['repairs'], execution={**trace.details(), 'reuse': state['reuse']})
    qa_path = qa_path.relative_to(root)
    if not issues:
        if errors:
            return {'systemMessage': f'documents_QA could not verify math rendering in {errors[0].path}. '
                                     f'{errors[0].reason} Current QA receipt: {qa_path}'}
        if state['repairs']:
            outcome = 'passed after repair' if status == 'passed' else 'cleared the repair block. No changed documents remain'
            return {'systemMessage': f'documents_QA {outcome}. Current QA receipt: {qa_path}'}
        return {}
    receipt = cache / f'{key}-issues.json'
    save(receipt, {'files': list(files), 'issues': issues, 'reports': [],
                   'status': status, 'current_receipt': str(qa_path)})
    diagnostics = '\n'.join(f'{i.path}:{i.line} {i.code} {i.reason}' for i in findings[:12])
    details = (f"status={status}. {len(issues)} new syntax issue(s). {len(inherited)} inherited.\n"
               f"Checklist: {receipt.relative_to(root)}\nCurrent QA receipt: {qa_path}\n{diagnostics}")
    active = payload.get('stop_hook_active') is True
    if state['repairs'] >= MAX_REPAIRS or (active and state['repairs'] == 0):
        return {'systemMessage': 'documents_QA stopped automatic retries. Delivery remains unverified/failed; report this checklist.\n' + details}
    state['repairs'] += 1
    save(state_path, state)
    return {'decision': 'block', 'reason': (
        f"documents_QA repair pass {state['repairs']}/{MAX_REPAIRS}. Fix only clear document syntax. "
        'Keep scientific content intact. Agent-audit ambiguous items against direct sources; preserve unresolved boundaries.\n' + details
    )}


def error_message(event, issue, execution, path=None):
    code = issue.get('code', 'WORKER_ERROR')
    stage = execution.get('stage', 'startup')
    location = f' Current QA receipt: {path}' if path else ''
    return {'systemMessage': (
        f'documents_QA {event} tool_error ({code} at {stage}). '
        f'Delivery not verified. Run QA explicitly.{location}'
    )}


def record_tool_error(root, payload, issue, execution):
    event = payload.get('hook_event_name', 'hook')
    key = turn_key(payload)
    if key:
        try:
            cache = turn_cache(root)
            turn_receipt(cache, key, 'tool_error', issues=[issue], event=event, execution=execution)
            return error_message(event, issue, execution, (cache / f'{key}-qa.json').relative_to(root))
        except (OSError, ValueError):
            pass
    return error_message(event, issue, execution)


def stop_worker(process):
    try:
        if os.name == 'posix':
            os.killpg(process.pid, signal.SIGKILL)
        else:
            try:
                subprocess.run(['taskkill', '/PID', str(process.pid), '/T', '/F'],
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True, timeout=1)
            except (OSError, subprocess.SubprocessError):
                process.kill()
    except ProcessLookupError:
        pass
    try:
        process.wait(timeout=1)
    except subprocess.TimeoutExpired:
        pass


def last_trace(stream, started):
    stream.seek(0, os.SEEK_END)
    stream.seek(max(0, stream.tell() - 65536))
    for line in reversed(stream.read().splitlines()):
        if line.startswith(TRACE_PREFIX):
            try:
                detail = json.loads(line[len(TRACE_PREFIX):])
            except ValueError:
                continue
            if isinstance(detail, dict):
                detail['elapsed_seconds'] = round(monotonic() - started, 3)
                return detail
    return {'stage': 'startup', 'elapsed_seconds': round(monotonic() - started, 3)}


def run_worker(root, mode, request, timeout):
    command = [sys.executable, '-B', str(Path(__file__).absolute()), mode, str(root)]
    started = monotonic()
    with TemporaryFile() as output, TemporaryFile() as progress:
        process = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=output, stderr=progress,
                                   start_new_session=os.name == 'posix')
        try:
            process.communicate(json.dumps(request).encode(), timeout=timeout)
        except subprocess.TimeoutExpired:
            stop_worker(process)
            execution = last_trace(progress, started)
            execution['budget_seconds'] = timeout
            return None, execution, {'code': 'HOOK_DEADLINE', 'reason': f'Worker exceeded its {timeout:g} second budget'}
        if process.returncode:
            return None, last_trace(progress, started), {
                'code': 'WORKER_EXIT', 'reason': f'Worker exited with code {process.returncode}'}
        output.seek(0)
        try:
            response = json.load(output)
        except ValueError:
            response = None
        if not isinstance(response, dict):
            return None, last_trace(progress, started), {
                'code': 'WORKER_PROTOCOL', 'reason': 'Worker did not return a JSON object'}
        return response, {}, None


def run_hook(root, payload, timeout=WORK_TIMEOUT_SECONDS):
    event = payload.get('hook_event_name')
    if not isinstance(event, str) or event not in HOOK_EVENTS:
        return {}
    try:
        response, execution, issue = run_worker(root, '--worker', payload, timeout)
    except OSError as exc:
        response, execution, issue = None, {'stage': 'startup'}, {
            'code': 'WORKER_START', 'reason': str(exc)}
    if issue is None:
        return response
    request = {'payload': payload, 'issue': issue, 'execution': execution}
    try:
        response, _, record_issue = run_worker(root, '--record-failure', request, RECEIPT_TIMEOUT_SECONDS)
        if record_issue is None:
            return response
    except OSError:
        pass
    return error_message(event, issue, execution)


def main():
    try:
        payload = json.load(sys.stdin)
        if not isinstance(payload, dict):
            raise ValueError('hook payload must be an object')
    except (OSError, ValueError):
        response = error_message('hook', {'code': 'INVALID_PAYLOAD'}, {})
    else:
        if len(sys.argv) == 3 and sys.argv[1] == '--worker':
            root = Path(sys.argv[2]).resolve()
            trace = ExecutionTrace(sys.stderr)
            try:
                response = handle(root, payload, trace)
            except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError, sqlite3.Error, zlib.error) as exc:
                response = record_tool_error(root, payload, {'code': type(exc).__name__, 'reason': str(exc)}, trace.details())
        elif len(sys.argv) == 3 and sys.argv[1] == '--record-failure':
            response = record_tool_error(Path(sys.argv[2]).resolve(), payload['payload'],
                                         payload['issue'], payload['execution'])
        else:
            response = run_hook(ROOT, payload)
    print(json.dumps(response, ensure_ascii=True))


if __name__ == '__main__':
    main()
