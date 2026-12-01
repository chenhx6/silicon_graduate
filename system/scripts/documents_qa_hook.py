#!/usr/bin/env python3
"""Turn-scoped document checks; bounded repair and explicit delivery status receipts."""
from dataclasses import asdict
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import NamedTemporaryFile

from documents_qa import DELIVERY_PATHSPECS, ROOT, changed_paths, eligible, git, git_paths, scan

MAX_REPAIRS = 2


def fingerprints(root, names):
    return {name: sha256((root / name).read_bytes()).hexdigest()
            for name in sorted(names) if eligible(root, name, delivery=True)}


def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(mode='w', dir=path.parent, encoding='utf-8', delete=False) as handle:
        json.dump(value, handle, ensure_ascii=True)
        handle.write('\n')
    Path(handle.name).replace(path)


def git_head(root):
    return git(root, 'rev-parse', 'HEAD').decode('ascii').strip()


def turn_receipt(cache, key, status, *, files=None, issues=None, repairs=0, reports=None):
    value = {'schema': 'wiki-document-turn-qa-v1', 'status': status,
             'delivery_allowed': status == 'passed', 'files': files or {}, 'issues': issues or [],
             'repairs': repairs, 'reports': reports or [],
             'boundary': 'Fast turn QA only; registered reports require a complete current report receipt.'}
    save(cache / f'{key}-qa.json', value)
    return value


def handle(root, payload):
    from report_qa import check_contract, load, registry, registered_snapshot, safe_path, save_receipt, verify_receipt
    root = root.resolve()
    event = payload.get('hook_event_name')
    if event not in {'UserPromptSubmit', 'Stop'}:
        return {}
    session, turn = payload.get('session_id'), payload.get('turn_id')
    if not isinstance(session, str) or not isinstance(turn, str) or not session or not turn:
        return {'systemMessage': 'documents_QA not_checked: missing session/turn identifiers; run delivery QA explicitly.'}
    key = sha256(json.dumps([session, turn]).encode()).hexdigest()
    cache = root / 'tmp' / 'documents-qa' / 'hooks'
    if not cache.resolve().is_relative_to(root):
        return {'systemMessage': 'documents_QA tool_error: scratch directory resolves outside the project.'}
    state_path = cache / f'{key}.json'
    if event == 'UserPromptSubmit':
        if not state_path.exists():
            save(state_path, {'head': git_head(root), 'before': fingerprints(root, changed_paths(root, delivery=True)),
                              'reports_before': registered_snapshot(root), 'repairs': 0})
        return {}
    if not state_path.is_file():
        turn_receipt(cache, key, 'not_checked', issues=[{'code': 'BASELINE_MISSING'}])
        return {'systemMessage': 'documents_QA has no baseline for this turn; delivery not verified. Run QA explicitly.'}
    state = json.loads(state_path.read_text(encoding='utf-8'))
    current_head = git_head(root)
    candidates = changed_paths(root, delivery=True) | state['before'].keys()
    if current_head != state['head']:
        candidates |= set(git_paths(root, 'diff', '--name-only', '--no-renames', '-z',
                                    state['head'], current_head, '--', *DELIVERY_PATHSPECS))
    after = fingerprints(root, candidates)
    paths = [name for name, digest in after.items() if state['before'].get(name) != digest]
    result = scan(root, paths, delivery=True) if paths else {'files': [], 'issues': []}
    reports = []
    snapshots = registered_snapshot(root)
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
        save_receipt(root, entry['receipt'], report)
        reports.append({'id': entry['id'], 'status': report['status'], 'receipt': entry['receipt']})
    issues = [asdict(issue) for issue in result['issues']]
    report_statuses = {r['status'] for r in reports}
    status = ('tool_error' if 'tool_error' in report_statuses else 'failed' if issues or 'failed' in report_statuses
              else 'not_checked' if 'not_checked' in report_statuses or not (paths or reports) else 'passed')
    turn_receipt(cache, key, status, files={name: after[name] for name in result['files']}, issues=issues, repairs=state['repairs'], reports=reports)
    if not issues and not report_statuses.intersection({'failed', 'tool_error', 'not_checked'}):
        return {}
    receipt = cache / f'{key}-issues.json'
    save(receipt, {'files': result['files'], 'issues': issues, 'reports': reports})
    diagnostics = '\n'.join(f'{i.path}:{i.line} {i.code} {i.reason}' for i in result['issues'][:12])
    details = f"status={status}; {len(issues)} syntax issue(s). Checklist: {receipt.relative_to(root)}\n{diagnostics}"
    details += '\n' + '\n'.join(f"report {r['id']}: {r['status']} ({r['receipt']})" for r in reports)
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


def main():
    payload = None
    try:
        payload = json.load(sys.stdin)
        if not isinstance(payload, dict):
            raise ValueError('hook payload must be an object')
        response = handle(ROOT, payload)
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        response = {'systemMessage': f'documents_QA tool_error ({type(exc).__name__}); delivery not verified. Run QA explicitly.'}
        if isinstance(payload, dict) and all(isinstance(payload.get(k), str) and payload[k] for k in ('session_id', 'turn_id')):
            key = sha256(json.dumps([payload['session_id'], payload['turn_id']]).encode()).hexdigest()
            cache = ROOT / 'tmp/documents-qa/hooks'
            if cache.resolve().is_relative_to(ROOT):
                try:
                    turn_receipt(cache, key, 'tool_error', issues=[{'code': type(exc).__name__, 'reason': str(exc)}])
                except OSError:
                    pass
    print(json.dumps(response, ensure_ascii=True))


if __name__ == '__main__':
    main()
