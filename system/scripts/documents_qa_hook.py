#!/usr/bin/env python3
"""Turn-scoped document checks; bounded repair and explicit delivery status receipts."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict
from hashlib import sha256
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
from tempfile import NamedTemporaryFile, TemporaryFile
from time import monotonic

from documents_qa import DELIVERY_PATHSPECS, ROOT, SUFFIXES, check_bytes, eligible, git, git_paths

MAX_REPAIRS = 2
WORK_TIMEOUT_SECONDS = 35
RECEIPT_TIMEOUT_SECONDS = 3
HOOK_EVENTS = {'UserPromptSubmit', 'Stop'}
TRACE_PREFIX = b'documents_qa_trace '
HOOK_PATHSPECS = (
    *(spec for spec in DELIVERY_PATHSPECS if spec.startswith(':')),
    *(f':(top,glob,icase){scope}/**/*{suffix}'
      for scope in DELIVERY_PATHSPECS if not scope.startswith(':')
      for suffix in sorted(SUFFIXES)),
)


def changed_document_paths(root):
    with ThreadPoolExecutor(max_workers=2) as executor:
        tracked = executor.submit(git_paths, root, '--no-optional-locks', 'diff',
                                  '--name-only', '--no-renames', '-z', 'HEAD', '--', *HOOK_PATHSPECS)
        untracked = executor.submit(git_paths, root, '--no-optional-locks', 'ls-files',
                                    '--others', '--exclude-standard', '-z', '--', *HOOK_PATHSPECS)
        return set(tracked.result()) | set(untracked.result())


def read_documents(root, names):
    for name in sorted(names):
        if eligible(root, name, delivery=True):
            yield name, (root / name).read_bytes()

def issue_signatures(data, issues):
    if not issues:
        return []
    lines = data.removeprefix(b'\xef\xbb\xbf').split(b'\n')
    return [sha256(json.dumps([issue.code, issue.reason]).encode() + b'\0'
                   + lines[issue.line - 1].removesuffix(b'\r')).hexdigest()
            for issue in issues]

def baseline_issues(root, state, name):
    if name in state['before']:
        return Counter(state.get('before_issues', {}).get(name, []))
    head = state['head']
    entry = git(root, 'ls-tree', '--full-tree', head, '--', f':(literal){name}')
    if not entry.startswith((b'100644 blob ', b'100755 blob ')):
        return Counter()
    data = git(root, 'cat-file', 'blob', f'{head}:{name}')
    return Counter(issue_signatures(data, check_bytes(name, data)))

def syntax_delta(root, state, candidates):
    files, new_issues, inherited_issues = {}, [], []
    for name, data in read_documents(root, candidates):
        digest = sha256(data).hexdigest()
        if state['before'].get(name) == digest:
            continue
        files[name] = digest
        findings = check_bytes(name, data)
        if not findings:
            continue
        baseline = baseline_issues(root, state, name)
        for issue, signature in zip(findings, issue_signatures(data, findings)):
            if baseline[signature]:
                baseline[signature] -= 1
                inherited_issues.append(issue)
            else:
                new_issues.append(issue)
    return files, new_issues, inherited_issues


def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(mode='w', dir=path.parent, encoding='utf-8', delete=False) as handle:
        json.dump(value, handle, ensure_ascii=True)
        handle.write('\n')
    Path(handle.name).replace(path)


def git_head(root):
    return git(root, 'rev-parse', 'HEAD').decode('ascii').strip()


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
                 repairs=0, reports=None, event='Stop', execution=None):
    value = {'schema': 'wiki-document-turn-qa-v1', 'status': status,
             'delivery_allowed': status == 'passed', 'files': files or {}, 'issues': issues or [],
             'inherited_issues': inherited_issues or [], 'repairs': repairs, 'reports': reports or [],
             'event': event, 'execution': execution or {},
             'boundary': 'Turn QA covers new syntax findings. Registered reports require a complete current report receipt.'}
    save(cache / f'{key}-qa.json', value)
    return value


def handle(root, payload, trace=None):
    from report_qa import check_contract, load, registry, registered_snapshot, safe_path, verify_receipt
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
            trace.enter('git_head')
            head = git_head(root)
            trace.enter('git_enumeration')
            names = changed_document_paths(root)
            trace.enter('baseline_documents')
            before, before_issues = {}, {}
            for name, data in read_documents(root, names):
                before[name] = sha256(data).hexdigest()
                before_issues[name] = issue_signatures(data, check_bytes(name, data))
            trace.enter('report_snapshot')
            reports_before = registered_snapshot(root)
            trace.enter('baseline_write')
            save(state_path, {'head': head, 'before': before, 'before_issues': before_issues,
                              'reports_before': reports_before, 'repairs': 0, 'execution': trace.details()})
        return {}
    qa_path = cache / f'{key}-qa.json'
    if not state_path.is_file():
        if qa_path.is_file():
            error = load(qa_path)
            if isinstance(error, dict) and error.get('status') == 'tool_error':
                issue = next(iter(error.get('issues') or []), {})
                return error_message(error.get('event', 'UserPromptSubmit'), issue,
                                     error.get('execution') or {}, qa_path.relative_to(root))
        turn_receipt(cache, key, 'not_checked', issues=[{'code': 'BASELINE_MISSING'}], execution=trace.details())
        return {'systemMessage': 'documents_QA has no baseline for this turn; delivery not verified. Run QA explicitly.'}
    state = json.loads(state_path.read_text(encoding='utf-8'))
    trace.enter('git_head')
    current_head = git_head(root)
    trace.enter('git_enumeration')
    candidates = changed_document_paths(root) | state['before'].keys()
    if current_head != state['head']:
        trace.enter('committed_paths')
        candidates |= set(git_paths(root, 'diff', '--name-only', '--no-renames', '-z',
                                    state['head'], current_head, '--', *HOOK_PATHSPECS))
    trace.enter('document_comparison')
    files, findings, inherited = syntax_delta(root, state, candidates)
    reports = []
    trace.enter('report_snapshot')
    snapshots = registered_snapshot(root)
    trace.enter('report_checks')
    for entry in registry(root):
        if snapshots.get(entry['id']) == state.get('reports_before', {}).get(entry['id']):
            continue
        receipt_path = safe_path(root, entry['receipt'])
        previous = load(receipt_path) if receipt_path.is_file() else None
        # Preserve a full delivery receipt when all its actual bytes still match.
        if previous and not verify_receipt(root, previous, expected_manifest=entry['contract']):
            reports.append({'id': entry['id'], 'status': 'passed', 'receipt': entry['receipt']})
            continue
        report = check_contract(root, entry['contract'], previous=previous, quick=True)
        report_key = sha256(entry['id'].encode()).hexdigest()
        quick_path = cache / f'{key}-report-{report_key}.json'
        save(quick_path, {**report, 'release_allowed': False})
        quick_status = report['status']
        reports.append({'id': entry['id'], 'status': 'not_checked' if quick_status == 'passed' else quick_status,
                        'quick_status': quick_status, 'receipt': str(quick_path.relative_to(root)),
                        'full_receipt_required': True})
    issues = [asdict(issue) for issue in findings]
    report_statuses = {r['status'] for r in reports}
    status = ('tool_error' if 'tool_error' in report_statuses else 'failed' if issues or 'failed' in report_statuses
              else 'not_checked' if 'not_checked' in report_statuses or not (files or reports) else 'passed')
    trace.enter('receipt_write')
    turn_receipt(cache, key, status, files=files, issues=issues, inherited_issues=[asdict(issue) for issue in inherited],
                 repairs=state['repairs'], reports=reports, execution=trace.details())
    qa_path = qa_path.relative_to(root)
    if not issues and not report_statuses.intersection({'failed', 'tool_error', 'not_checked'}):
        if state['repairs']:
            outcome = 'passed after repair' if status == 'passed' else 'cleared the repair block. No changed documents remain'
            return {'systemMessage': f'documents_QA {outcome}. Current QA receipt: {qa_path}'}
        return {}
    receipt = cache / f'{key}-issues.json'
    save(receipt, {'files': list(files), 'issues': issues, 'reports': reports,
                   'status': status, 'current_receipt': str(qa_path)})
    diagnostics = '\n'.join(f'{i.path}:{i.line} {i.code} {i.reason}' for i in findings[:12])
    details = (f"status={status}. {len(issues)} new syntax issue(s). {len(inherited)} inherited.\n"
               f"Checklist: {receipt.relative_to(root)}\nCurrent QA receipt: {qa_path}\n{diagnostics}")
    details += '\n' + '\n'.join(
        f"report {r['id']}: {r['status']} ({r['receipt']})"
        + (' Run the complete report QA to obtain a current full receipt.' if r.get('full_receipt_required') else '')
        for r in reports
    )
    active = payload.get('stop_hook_active') is True
    # Pending scientific/visual audits go to explicit delivery work, never an endless repair loop.
    if not issues or state['repairs'] >= MAX_REPAIRS or (active and state['repairs'] == 0):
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
            except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
                response = record_tool_error(root, payload, {'code': type(exc).__name__, 'reason': str(exc)}, trace.details())
        elif len(sys.argv) == 3 and sys.argv[1] == '--record-failure':
            response = record_tool_error(Path(sys.argv[2]).resolve(), payload['payload'],
                                         payload['issue'], payload['execution'])
        else:
            response = run_hook(ROOT, payload)
    print(json.dumps(response, ensure_ascii=True))


if __name__ == '__main__':
    main()
