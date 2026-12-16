#!/usr/bin/env python3
"""Short Codex prompt hints and a bounded audit of observed tool order."""
from __future__ import annotations

from hashlib import sha256
import json
import os
from pathlib import Path
import re
import sqlite3
import subprocess
import sys
import time

if __package__:
    from . import wiki_lookup
else:
    import wiki_lookup

ROOT = Path(__file__).resolve().parents[2]
SOURCE = re.compile(r'\bknowledge/(?:sources|methods|concepts|projects|synthesis|nuclei|bands|models|experiments|observables)/[\w./-]+\.md')


def wake(root):
    script = root / 'system/scripts/wiki_refresh.py'
    if script.is_file():
        # A non-login hook can have VIRTUAL_ENV set while PATH selects system Python.
        python = sys.executable
        venv = os.environ.get('VIRTUAL_ENV')
        if venv:
            candidate = Path(venv) / ('Scripts/python.exe' if os.name == 'nt' else 'bin/python3')
            if candidate.is_absolute() and candidate.is_file() and os.access(candidate, os.X_OK):
                python = str(candidate)
        subprocess.Popen([python, str(script), 'wake', '--root', str(root)],
                         cwd=root, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                         stderr=subprocess.DEVNULL, start_new_session=True)


def audit(records):
    """Tool results prove a read command ran, not comprehension of a claim."""
    commands = {}
    seen = []
    purposes = set()
    searches = []
    reads = []
    identities = {}
    first_search = {}
    for pos, record in enumerate(records):
        if record.get('type') != 'response_item':
            continue
        item = record.get('payload', {})
        kind = item.get('type')
        if kind == 'web_search_call':
            action = item.get('action') or {}
            query = str(action.get('query', '')).casefold()
            for text in [query, *action.get('queries', [])]:
                for author, year in re.findall(r'\b([a-z]{3,})\s+((?:19|20)\d\d)\b', str(text).casefold()):
                    first_search.setdefault(f'{author}-{year}', pos)
            if re.search('errat|corrig|勘误', query):
                purposes.add('erratum')
            elif re.search('latest|recent|最新|查新', query):
                purposes.add('currency')
            else:
                purposes.add('unknown')
            searches.append(pos)
        if kind == 'function_call' and item.get('name') == 'exec_command':
            try:
                command = json.loads(item.get('arguments') or '{}').get('cmd', '')
            except (ValueError, TypeError):
                continue
            commands[item.get('call_id')] = command
        if kind == 'function_call_output':
            cmd = commands.pop(item.get('call_id'), '')
            output = item.get('output', '')
            if not isinstance(output, str) or 'exited with code 0' not in output:
                continue
            if re.search(r'\b(?:cat|sed|head|tail|rg|read_text|pdftotext)\b', cmd) and not re.search(
                    r'\brg\s+--files(?:\s|$)', cmd):
                hits = [name for name in SOURCE.findall(cmd) if '..' not in Path(name).parts]
                if hits:
                    seen.extend(hits)
                    reads.append(pos)
                    for name in hits:
                        if name.startswith('knowledge/sources/'):
                            identities.setdefault(name, pos)
            if re.search(r'\bwiki_lookup\.py\s+find\b', cmd):
                reads.append(pos)
                for name in SOURCE.findall(output):
                    identities.setdefault(name, pos)
    order = 'unknown'
    if reads and searches:
        order = 'local-first' if reads[0] < searches[0] else 'local-after-web'
    elif reads:
        order = 'local-only'
    # A preliminary read of a different project cannot stand in for a paper.
    # Author + year is a lead only. Keep collisions and absent evidence unknown.
    targeted = []
    for prefix, position in first_search.items():
        candidates = [p for p in identities if Path(p).stem.startswith(prefix + '-')
                      or Path(p).stem == prefix]
        if len(candidates) == 1:
            path = candidates[0]
            targeted.append({'path': path, 'basis': 'author-year',
                             'order': 'local-first' if identities[path] < position else 'local-after-web'})
    return {'order':order, 'targeted':targeted, 'search_count':len(searches), 'purposes':sorted(purposes),
            'observed_paths':list(dict.fromkeys(seen))[:20]}


def _turn(payload):
    name = payload.get('transcript_path')
    if not name:
        return []
    path = Path(name)
    if path.suffix != '.jsonl' or not path.is_file():
        return []
    with path.open('rb') as stream:
        stream.seek(max(0, path.stat().st_size - 4_000_000))
        records = []
        for line in stream:
            try:
                record = json.loads(line)
            except ValueError:
                continue
            item = record.get('payload') or {}
            if record.get('type') == 'event_msg' and item.get('type') == 'task_started':
                records = []
                if item.get('turn_id') == payload.get('turn_id'):
                    records.append(record)
            elif records and record.get('type') == 'response_item' and item.get('type') in {
                    'function_call', 'function_call_output', 'web_search_call'}:
                records.append(record)
    return records


def _record(root, key, data):
    directory = root / 'tmp/wiki-lookup'
    if not directory.resolve().is_relative_to(root):
        return
    wiki_lookup.archive.atomic_json(directory / f'{key}.json', data)
    if 'order' not in data:
        return
    # Bound housekeeping to one sweep per day, off the prompt path.
    swept = directory / '.swept'
    if swept.exists() and time.time() - swept.stat().st_mtime < 86400:
        return
    cutoff = time.time() - 7 * 86400
    for old in directory.glob('*.json'):
        if re.fullmatch(r'[0-9a-f]{64}\.json', old.name) and old.stat().st_mtime < cutoff:
            old.unlink(missing_ok=True)
    swept.touch()


def handle(root, payload):
    event = payload.get('hook_event_name')
    key = sha256(json.dumps([payload.get('session_id'), payload.get('turn_id')]).encode()).hexdigest()
    if event == 'Stop':
        wake(root)
        receipt = root / 'tmp/wiki-lookup' / f'{key}.json'
        if receipt.is_file() and receipt.resolve().is_relative_to(root):
            data = json.loads(receipt.read_text(encoding='utf-8'))
            data.update(audit(_turn(payload)))
            _record(root, key, data)
        return {}
    prompt = str(payload.get('prompt', ''))[:3000]
    if event != 'UserPromptSubmit' or not wiki_lookup.RESEARCH.search(prompt):
        return {}
    wake(root)
    mode = 'research' if re.search('研究|假设|迁移|探索|综合', prompt) else 'qa'
    try:
        pages = wiki_lookup.discover(root, query=prompt, mode=mode, cached=True)['pages']
    except (OSError, ValueError, sqlite3.Error):
        pages = []
    locations = [f"{p['path']}:{p['line']} ({','.join(p['match_basis'])})" for p in pages]
    _record(root, key, {'candidates': locations})
    hint = ('Wiki 候选仅供定位。先用 python3 system/scripts/wiki_lookup.py find --query 配合具体问题，'
            '回读方法、反例和来源，核对适用条件。按缺口或查新要求联网，下载前再查本地。')
    return {'hookSpecificOutput': {'hookEventName': event, 'additionalContext': '\n'.join([hint, *locations])}}


def main():
    try:
        print(json.dumps(handle(ROOT, json.load(sys.stdin)), ensure_ascii=False))
    except (ValueError, TypeError, OSError, sqlite3.Error):
        print('{}')


if __name__ == '__main__':
    main()
