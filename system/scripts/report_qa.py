#!/usr/bin/env python3
"""Report contracts, deterministic checks, dependency invalidation and delivery receipts.

No contract-defined command is executed. Passing means declared checks completed;
scientific truth and page interpretation require version-bound Agent audits.
"""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
from hashlib import sha256
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time
from uuid import uuid4

import documents_qa as syntax
from report_pdf_qa import inspect_pdf, render_pages

SCHEMA = 'wiki-report-contract-v1'
RECEIPT = 'wiki-report-receipt-v1'
REGISTRY = 'system/report-contracts/registry.json'
STATUSES = {'passed', 'failed', 'not_checked', 'tool_error'}
TEXT_KINDS = {'document', 'generated', 'source-text'}
ARTIFACT_KINDS = TEXT_KINDS | {'data', 'code', 'figure', 'pdf', 'audit', 'record', 'build-log', 'evidence', 'source'}
CHECK_TYPES = {'headings', 'count', 'metric', 'references', 'claim', 'audit', 'render', 'pdf', 'build-log'}
ID = re.compile(r'[A-Za-z][A-Za-z0-9_.-]{0,127}\Z')
HASH = re.compile(r'[a-f0-9]{64}\Z')


class ContractError(ValueError):
    pass


def digest(data: bytes) -> str:
    return sha256(data).hexdigest()


def unique_object(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ContractError(f'duplicate mapping key: {key}')
        obj[key] = value
    return obj


def load(path: Path):
    text = path.read_text(encoding='utf-8-sig')
    try:
        return json.loads(text, object_pairs_hook=unique_object,
                          parse_constant=lambda x: (_ for _ in ()).throw(ContractError('nonfinite JSON value')))
    except json.JSONDecodeError:
        if path.suffix.lower() not in {'.yaml', '.yml'}:
            raise
        try:
            import yaml
        except ImportError as exc:
            raise ContractError('YAML requires PyYAML; JSON contracts work with Python alone') from exc
        class Loader(yaml.SafeLoader):
            pass
        def mapping(loader, node):
            return unique_object(loader.construct_pairs(node))
        Loader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, mapping)
        try:
            return yaml.load(text, Loader=Loader)
        except yaml.YAMLError as exc:
            raise ContractError(str(exc)) from exc


def safe_path(root: Path, value: str, *, output=False) -> Path:
    if not isinstance(value, str) or not value or '\\' in value:
        raise ContractError('path must be a nonempty repository-relative POSIX path')
    relative = Path(value)
    if not relative.parts or relative.is_absolute() or '..' in relative.parts or ':' in value:
        raise ContractError(f'unsafe path: {value}')
    if relative.parts[0] in {'.git', '.codex', '.qmd'} or value.startswith(('raw/personal/', 'raw/zotero/')):
        raise ContractError(f'protected path: {value}')
    path = root / relative
    if not path.resolve().is_relative_to(root):
        raise ContractError(f'path escapes repository: {value}')
    resolved = path.resolve().relative_to(root).as_posix()
    if resolved.startswith(('.git/', '.codex/', '.qmd/', 'raw/personal/', 'raw/zotero/')) or any(p.startswith('.env') for p in path.parts) or any(p.startswith('.env') for p in path.resolve().relative_to(root).parts):
        raise ContractError('resolved path is protected')
    if output and (relative.parts[0] not in {'tmp', 'outputs'} or not path.resolve().relative_to(root).parts or path.resolve().relative_to(root).parts[0] not in {'tmp', 'outputs'}):
        raise ContractError('receipts and generated views must be under tmp/ or outputs/')
    return path


def atomic_json(path: Path, value: dict):
    from tempfile import NamedTemporaryFile
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile('w', encoding='utf-8', dir=path.parent, delete=False) as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2)
        handle.write('\n')
    Path(handle.name).replace(path)


def records(obj, key):
    value = obj.get(key)
    if not isinstance(value, list) or any(not isinstance(item, dict) for item in value):
        raise ContractError(f'{key} must be an array of objects')
    indexed = {}
    for item in value:
        ident = item.get('id')
        if not isinstance(ident, str) or not ID.fullmatch(ident) or ident in indexed:
            raise ContractError(f'{key}: invalid or duplicate ID {ident!r}')
        indexed[ident] = item
    return indexed


def strings(value, field):
    if not isinstance(value, list) or any(not isinstance(x, str) or not x.strip() for x in value):
        raise ContractError(f'{field} must be an array of nonempty strings')
    if len(value) != len(set(value)):
        raise ContractError(f'{field} contains duplicate IDs')
    return value


def nonempty(obj, keys):
    for key in keys:
        if not isinstance(obj.get(key), str) or not obj[key].strip():
            raise ContractError(f'nonempty {key} required')


def validate(root: Path, contract: dict):
    if not isinstance(contract, dict) or contract.get('schema') != SCHEMA:
        raise ContractError(f'schema must be {SCHEMA}')
    nonempty(contract, ('id', 'version', 'title'))
    if not ID.fullmatch(contract['id']):
        raise ContractError('invalid contract ID')
    artifacts = records(contract, 'artifacts')
    nodes = records(contract, 'nodes')
    sections = records(contract, 'sections')
    checks = records(contract, 'checks')
    if not artifacts or not nodes or not sections or not checks:
        raise ContractError('artifacts, nodes, sections and checks must be nonempty')
    paths = set()
    for artifact in artifacts.values():
        nonempty(artifact, ('path', 'kind'))
        if artifact['kind'] not in ARTIFACT_KINDS:
            raise ContractError('unknown artifact kind')
        path = safe_path(root, artifact['path'])
        if str(path.resolve()) in paths:
            raise ContractError('artifact paths must be unique')
        paths.add(str(path.resolve()))
        if artifact['kind'] in TEXT_KINDS and path.suffix.lower() not in syntax.SUFFIXES:
            raise ContractError('text artifacts must be Markdown or TeX')
        if artifact['kind'] == 'pdf' and path.suffix.lower() != '.pdf':
            raise ContractError('PDF artifact must have .pdf suffix')
    metrics = records(contract, 'metrics')
    for metric in metrics.values():
        nonempty(metric, ('definition', 'numerator', 'denominator', 'grain', 'time_window', 'missing_rule', 'unit'))
        if not isinstance(metric.get('source'), dict):
            raise ContractError('metric source required')
        if metric['source'].get('artifact') not in artifacts:
            raise ContractError('unknown metric source artifact')
    for check in checks.values():
        if check['id'] in {'view', 'snapshot'} or check['id'].startswith(('artifact.', 'syntax.', 'section.')):
            raise ContractError('check ID uses a reserved diagnostic namespace')
        if not isinstance(check.get('type'), str) or check['type'] not in CHECK_TYPES:
            raise ContractError('unknown check type')
        if not isinstance(check.get('required', True), bool):
            raise ContractError('required must be boolean')
        if check.get('artifact') not in artifacts:
            raise ContractError('unknown check artifact')
    output_owner = {}
    for node in nodes.values():
        nonempty(node, ('reader_question', 'presentation', 'owner'))
        for key, available in (('inputs', artifacts), ('outputs', artifacts), ('evidence_ids', artifacts),
                               ('metric_ids', metrics), ('acceptance', {**checks, **{'artifact.' + aid: {} for aid in artifacts}}), ('depends_on', nodes)):
            for ident in strings(node.get(key), key):
                if ident not in available:
                    raise ContractError(f'{node["id"]}: unknown {key} reference {ident}')
        if not node['acceptance']:
            raise ContractError('node needs acceptance checks')
        for aid in node['outputs']:
            if aid in output_owner:
                raise ContractError('artifact must have one producer')
            output_owner[aid] = node['id']
    visiting, visited, order = set(), set(), []
    def visit(ident):
        if ident in visiting:
            raise ContractError('cyclic node dependency')
        if ident in visited:
            return
        visiting.add(ident)
        for dep in nodes[ident]['depends_on']:
            visit(dep)
        visiting.remove(ident); visited.add(ident); order.append(ident)
    for ident in nodes:
        visit(ident)
    def ancestors(ident):
        result = set(nodes[ident]['depends_on'])
        for dep in nodes[ident]['depends_on']:
            result.update(ancestors(dep))
        return result
    for node in nodes.values():
        for aid in node_dependencies(node, checks, metrics):
            producer = output_owner.get(aid)
            if producer and producer != node['id'] and producer not in ancestors(node['id']):
                raise ContractError('artifact producer missing from consumer dependency ancestry')
    for section in sections.values():
        nonempty(section, ('title', 'heading'))
        if section.get('artifact') not in artifacts:
            raise ContractError('section needs artifact')
        for ident in strings(section.get('node_ids'), 'node_ids'):
            if ident not in nodes:
                raise ContractError('section references unknown node')
        parent = section.get('parent')
        if parent is not None and (not isinstance(parent, str) or parent not in sections):
            raise ContractError('unknown section parent')
        seen = {section['id']}
        while parent:
            if parent in seen:
                raise ContractError('cyclic section tree')
            seen.add(parent); parent = sections[parent].get('parent')
    if contract.get('view_artifact') is not None:
        if contract['view_artifact'] not in artifacts or artifacts[contract['view_artifact']]['kind'] != 'generated':
            raise ContractError('view artifact must be a declared generated document')
    return artifacts, nodes, sections, checks, metrics, order


def render_view(contract: dict) -> str:
    """One deterministic view; the contract remains the editable source."""
    def cell(value):
        return str(value).replace('|', '\\|').replace('\n', ' ')
    lines = ['<!-- auto-generated from report contract; do not edit -->',
             '# ' + cell(contract['title']), '', 'Contract: ' + cell(contract['id']) + ' / ' + cell(contract['version']), '',
             '## Report structure', '', '| ID | Parent | Title | Nodes |', '| --- | --- | --- | --- |']
    for s in contract['sections']:
        lines.append('| ' + ' | '.join(map(cell, (s['id'], s.get('parent') or '-', s['title'], ', '.join(s['node_ids'])))) + ' |')
    lines += ['', '## Execution contracts', '']
    for n in contract['nodes']:
        lines += ['### Node ' + cell(n['id']), '', '| Field | Value |', '| --- | --- |']
        for key in ('reader_question', 'metric_ids', 'evidence_ids', 'presentation', 'acceptance', 'depends_on', 'owner', 'inputs', 'outputs'):
            value = n[key]
            lines.append('| ' + key + ' | ' + cell(', '.join(value) if isinstance(value, list) else value) + ' |')
        lines.append('')
    lines += ['## Metric definitions', '']
    for metric in contract['metrics']:
        lines += ['### Metric ' + cell(metric['id']), '', '| Field | Value |', '| --- | --- |']
        for key in ('definition', 'numerator', 'denominator', 'grain', 'time_window', 'missing_rule', 'unit'):
            lines.append('| ' + key + ' | ' + cell(metric[key]) + ' |')
        lines += ['', '```json', json.dumps(metric['source'], ensure_ascii=False, indent=2, sort_keys=True), '```', '']
    lines += ['## Acceptance checks', '']
    for check in contract['checks']:
        lines += ['### Check ' + cell(check['id']), '', '```json', json.dumps(check, ensure_ascii=False, indent=2, sort_keys=True), '```', '']
    return '\n'.join(lines).rstrip() + '\n'


def snapshots(root, artifacts):
    result = {}
    for aid, artifact in artifacts.items():
        path = safe_path(root, artifact['path'])
        result[aid] = digest(path.read_bytes()) if path.is_file() else None
    return result


def tool_versions(contract):
    names = set()
    for check in contract['checks']:
        if check['type'] == 'render':
            names.add('pandoc')
        elif check['type'] == 'pdf':
            names.update(('pdfinfo', 'pdffonts', 'pdftotext'))
            if check.get('min_font_pt') is not None:
                names.add('pdftohtml')
        elif check['type'] == 'audit' and check.get('scope') == 'visual':
            names.add('pdftoppm')
    versions = {}
    for name in sorted(names):
        executable = shutil.which(name)
        if not executable:
            versions[name] = 'unavailable'; continue
        try:
            completed = subprocess.run([executable, '--version' if name == 'pandoc' else '-v'], capture_output=True, text=True, timeout=3)
            lines = (completed.stdout or completed.stderr).splitlines()
            versions[name] = lines[0] if lines else 'version unavailable'
        except (OSError, subprocess.SubprocessError):
            versions[name] = 'version unavailable'
    return versions


def evaluator_identity():
    return digest(b''.join(Path(p).read_bytes() for p in (__file__, syntax.__file__, Path(__file__).with_name('report_pdf_qa.py'))))


def node_dependencies(node, checks, metrics):
    dependencies = set(node['inputs'] + node['evidence_ids'])
    dependencies.update(metrics[mid]['source']['artifact'] for mid in node['metric_ids'])
    for cid in node['acceptance']:
        if cid.startswith('artifact.'):
            dependencies.add(cid[len('artifact.'):]); continue
        c = checks[cid]; dependencies.add(c['artifact'])
        if c['type'] == 'metric' and c.get('metric_id') in metrics:
            dependencies.add(metrics[c['metric_id']]['source']['artifact'])
        elif c['type'] == 'references':
            dependencies.update(f['artifact'] for f in c.get('figures', []) if isinstance(f, dict) and isinstance(f.get('artifact'), str))
        elif c['type'] == 'claim':
            dependencies.update(f['artifact'] for f in c.get('sources', []) if isinstance(f, dict) and isinstance(f.get('artifact'), str))
            if c.get('audit_id') in checks:
                dependencies.add(checks[c['audit_id']]['artifact'])
        elif c['type'] in {'audit', 'build-log'}:
            dependencies.update(strings(c.get('targets', []), 'targets'))
            if c.get('binding_artifact'):
                dependencies.add(c['binding_artifact'])
    return dependencies


def audit_attachments(root, artifacts, checks):
    expected = {}
    owners = {}
    for c in checks.values():
        if c['type'] != 'audit' or c.get('scope') != 'visual':
            continue
        path = safe_path(root, artifacts[c['artifact']]['path'])
        if not path.is_file():
            continue
        local = {}
        try:
            audit = load(path)
            if not isinstance(audit, dict) or not isinstance(audit.get('pages', []), list):
                raise ContractError('invalid visual audit page inventory')
            for page in audit.get('pages', []):
                if not isinstance(page, dict):
                    raise ContractError('invalid page record')
                name = page.get('path'); safe_path(root, name)
                if not isinstance(page.get('sha256'), str) or not HASH.fullmatch(page['sha256']):
                    raise ContractError('invalid page evidence hash')
                if name in local and local[name] != page['sha256']:
                    raise ContractError('conflicting page evidence hashes')
                local[name] = page['sha256']
        except (OSError, ValueError, TypeError, KeyError):
            if c.get('required', True):
                raise
            # The per-check pass still records the optional failure. Discovery must not promote it to mandatory.
            continue
        for name, value in local.items():
            if name in expected and expected[name] != value:
                raise ContractError('conflicting page evidence hashes')
            expected[name] = value; owners.setdefault(name, set()).add(c['artifact'])
    return expected, owners


def affected_nodes(nodes, changes, *, all_nodes=False, checks=None, metrics=None):
    affected = set(nodes) if all_nodes else {n['id'] for n in nodes.values() if changes.intersection(node_dependencies(n, checks or {}, metrics or {}) | set(n['outputs']))}
    while True:
        grown = affected | {n['id'] for n in nodes.values() if affected.intersection(n['depends_on'])}
        if grown == affected:
            return sorted(affected)
        affected = grown


def pointer(value, path):
    if not isinstance(path, str) or not path.startswith('/'):
        raise ContractError('JSON pointer must start with /')
    for key in path[1:].split('/'):
        key = key.replace('~1', '/').replace('~0', '~')
        if isinstance(value, list):
            if not key.isdigit():
                raise ContractError('JSON array pointer requires a nonnegative index')
            value = value[int(key)]
        else:
            value = value[key]
    return value


def number(value):
    if isinstance(value, bool):
        raise ContractError('boolean is not a metric value')
    result = Decimal(str(value))
    if not result.is_finite():
        raise ContractError('nonfinite metric')
    return result


def selected(text, selector):
    if not isinstance(selector, dict):
        raise ContractError('literal selector object required')
    nonempty(selector, ('prefix', 'suffix'))
    matches = selector.get('matches', 1)
    if type(matches) is not int or not 1 <= matches <= 1000:
        raise ContractError('selector matches must be a positive integer <= 1000')
    start, end = selector['prefix'], selector['suffix']
    values = []
    cursor = 0
    while True:
        a = text.find(start, cursor)
        if a < 0:
            break
        b = text.find(end, a + len(start))
        if b < 0:
            raise ContractError('selector suffix missing')
        values.append(text[a+len(start):b].strip())
        cursor = b + len(end)
    if len(values) != matches:
        raise ContractError(f'selector expected {selector.get("matches", 1)} occurrence(s), found {len(values)}')
    return values


def section_text(text, heading):
    lines = list(syntax.markdown_lines(text.splitlines()))
    result, active, level = [], heading is None, 0
    for line, mode in lines:
        if mode != 'markdown':
            continue
        match = re.match(r'^(#{1,6})\s+(.+?)\s*#*$', line)
        if match:
            if active and heading is not None and len(match[1]) <= level:
                break
            if heading is not None and match[2] == heading:
                active, level = True, len(match[1]); continue
        if active:
            result.append(line)
    if not active:
        raise ContractError(f'heading not found: {heading}')
    return '\n'.join(result)


def run_check(root, check, artifacts, metrics, contract, *, quick=False):
    aid = check['artifact']; path = safe_path(root, artifacts[aid]['path'])
    if not path.is_file():
        return 'failed', 'artifact missing', {}
    kind = check['type']
    if quick and kind in {'render', 'pdf'}:
        return 'not_checked', 'deferred from fast hook to delivery check', {}
    if kind == 'pdf':
        detail = inspect_pdf(path, expected_pages=check.get('pages'), min_font_pt=check.get('min_font_pt'))
        return detail['status'], '; '.join(detail['issues']), detail
    if kind == 'audit':
        if check.get('scope') not in {'scientific', 'visual'}:
            raise ContractError('audit scope must be scientific or visual')
        audit = load(path)
        if not isinstance(audit, dict) or audit.get('schema') != 'wiki-report-audit-v1':
            raise ContractError('version-bound Agent audit required')
        nonempty(audit, ('reviewer', 'producer', 'scope', 'basis'))
        if audit['basis'] not in {'self-audit', 'independent'}:
            raise ContractError('audit basis must be self-audit or independent')
        if audit['basis'] == 'independent' and audit['reviewer'] == audit['producer']:
            raise ContractError('same producer cannot claim independent review')
        if check.get('independent') and audit['basis'] != 'independent':
            raise ContractError('this contract explicitly requires independent review')
        targets = strings(check.get('targets'), 'audit targets')
        if not targets:
            raise ContractError('audit needs targets')
        for target in targets:
            if target not in artifacts:
                raise ContractError('unknown audit target')
            actual = safe_path(root, artifacts[target]['path'])
            if not actual.is_file() or audit.get('files', {}).get(target) != digest(actual.read_bytes()):
                raise ContractError(f'audit is stale or unbound for {target}')
        if audit.get('scope') != check.get('scope') or audit.get('status') != 'passed':
            raise ContractError('audit scope/status does not satisfy declared check')
        if check['scope'] == 'scientific':
            expected = strings(check.get('claim_ids', []), 'claim_ids')
            checked = strings(audit.get('checked_claim_ids'), 'checked_claim_ids')
            if not expected or not set(expected).issubset(checked):
                raise ContractError('scientific audit must enumerate the checked claims')
            nonempty(audit, ('evidence_boundary',))
        if check['scope'] == 'visual':
            pages = audit.get('pages')
            if not isinstance(pages, list) or not pages or any(not isinstance(p, dict) for p in pages):
                raise ContractError('visual audit needs rendered page records')
            expected = check.get('pages')
            matching_pdf = [c for c in contract['checks'] if c['type'] == 'pdf' and c['artifact'] in targets and c.get('pages') == expected and c.get('required', True) is True]
            if not matching_pdf:
                raise ContractError('visual coverage must match a required PDF page-count check')
            if type(expected) is not int or sorted(p.get('page', 0) for p in pages) != list(range(1, expected+1)):
                raise ContractError('visual audit must cover each expected page once')
            seen_images = set()
            for page in pages:
                image = safe_path(root, page.get('path'))
                if image.resolve() in seen_images:
                    raise ContractError('visual page records must refer to distinct page files')
                seen_images.add(image.resolve())
                if not image.is_file() or not image.read_bytes().startswith(b'\x89PNG\r\n\x1a\n') or page.get('sha256') != digest(image.read_bytes()) or page.get('status') != 'passed':
                    raise ContractError('visual audit page missing, changed or not passed')
        return 'passed', 'Agent audit identity and declared scope verified; truth remains Agent responsibility', {'basis': audit['basis'], 'reviewer': audit['reviewer']}
    text = path.read_text(encoding='utf-8-sig')
    if kind == 'headings':
        required = strings(check.get('headings'), 'headings')
        found = re.findall(r'^#{1,6}\s+(.+?)\s*#*$', section_text(text, None), re.M)
        if any(found.count(item) != 1 for item in required):
            raise ContractError('required headings must each occur exactly once')
    elif kind == 'count':
        body = section_text(text, check.get('heading'))
        actual = len(re.findall(r'^\s*[-+*]\s+\S', body, re.M))
        declared = selected(text, check.get('declared'))
        if any(number(value) != actual for value in declared):
            raise ContractError(f'declared item count differs from actual {actual}')
    elif kind == 'metric':
        mid = check.get('metric_id')
        if mid not in metrics:
            raise ContractError('unknown metric ID')
        metric = metrics[mid]; source = metric['source']
        data = load(safe_path(root, artifacts[source['artifact']]['path']))
        if source.get('operation', 'value') == 'ratio':
            numerator, denominator = pointer(data, source['numerator_pointer']), pointer(data, source['denominator_pointer'])
            expected = None if numerator is None or denominator is None or number(denominator) == 0 else number(numerator) / number(denominator) * number(source.get('scale', 1))
        elif source.get('operation', 'value') == 'value':
            value = pointer(data, source['pointer']); expected = None if value is None else number(value)
        else:
            raise ContractError('unsupported metric operation')
        if expected is not None and 'decimals' in metric:
            places = metric['decimals']
            if type(places) is not int or not 0 <= places <= 12:
                raise ContractError('metric decimals must be 0..12')
            expected = expected.quantize(Decimal(10) ** -places)
        tolerance = number(metric.get('tolerance', 0))
        if tolerance < 0:
            raise ContractError('negative tolerance')
        selector = check.get('selector')
        if metric['unit'] != '1' and (not isinstance(selector, dict) or metric['unit'] not in selector.get('suffix', '')):
            raise ContractError('metric selector must bind the displayed unit')
        for value in selected(text, selector):
            if expected is None:
                if value != metric.get('missing_label', '未测量'):
                    raise ContractError('missing/undefined metric must retain its explicit label, never implicit zero')
            elif abs(number(value) - expected) > tolerance:
                raise ContractError(f'metric {mid} expected {expected}, found {value}')
    elif kind == 'references':
        style = check.get('anchor_style', 'gfm')
        if style not in {'gfm', 'pandoc'}:
            raise ContractError('anchor_style must be gfm or pandoc')
        definitions = re.findall(r"<a\s+(?:id|name)=[\"']([A-Za-z][\w.-]*)[\"']\s*>", text)
        if style == 'pandoc':
            definitions += re.findall(r'\{#([A-Za-z][\w.-]*)\}', text)
        links = re.findall(r'\]\(#([A-Za-z][\w.-]*)\)', text)
        if len(definitions) != len(set(definitions)) or any(link not in definitions for link in links):
            raise ContractError('duplicate or missing explicit reference anchor')
        for item in check.get('figures', []):
            nonempty(item, ('artifact', 'label'))
            if item['artifact'] not in artifacts or not safe_path(root, artifacts[item['artifact']]['path']).is_file() or item['label'] not in text:
                raise ContractError('declared figure or its textual reference is missing')
            references = re.findall(r'!\[[^\]]*\]\(([^)]+)\)|\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}', text)
            target = safe_path(root, artifacts[item['artifact']]['path']).resolve()
            if not any((path.parent / (a or b)).resolve() == target for a, b in references):
                raise ContractError('figure label is present but its actual image reference does not match the declared artifact')
    elif kind == 'claim':
        nonempty(check, ('needle', 'kind', 'limitations', 'alternative'))
        if check['needle'] not in text:
            raise ContractError('declared claim text is absent')
        if check['kind'] not in {'direct-report', 'author-interpretation', 'model-result', 'task-inference'}:
            raise ContractError('invalid claim kind')
        sources = check.get('sources')
        if not isinstance(sources, list) or not sources:
            raise ContractError('claim needs direct evidence locators')
        for source in sources:
            nonempty(source, ('artifact', 'locator', 'lineage'))
            if source['artifact'] not in artifacts or not safe_path(root, artifacts[source['artifact']]['path']).is_file():
                raise ContractError('claim source missing')
        audits = {c['id']: c for c in contract['checks'] if c['type'] == 'audit' and c.get('scope') == 'scientific'}
        audit = audits.get(check.get('audit_id'))
        if not audit or audit.get('required', True) is not True or check['id'] not in audit.get('claim_ids', []) or not {aid, *(s['artifact'] for s in sources)}.issubset(audit.get('targets', [])):
            raise ContractError('claim needs a corresponding scientific Agent audit')
    elif kind == 'render':
        if path.suffix.lower() not in {'.md', '.markdown'}:
            return 'not_checked', 'MathML render check applies only to Markdown; use PDF/build checks for TeX', {}
        found = syntax.check_render(root, [artifacts[aid]['path']])
        if found:
            raise ContractError('; '.join(f'{i.line}:{i.code}' for i in found))
    elif kind == 'build-log':
        if re.search(r'Overfull|Float too large|Missing character:|Undefined control sequence|Fatal error', text):
            raise ContractError('build log contains layout, glyph or compile errors')
        if check.get('required_text') and check['required_text'] not in text:
            raise ContractError('build log completion marker missing')
        binding = check.get('binding_artifact')
        if binding not in artifacts:
            raise ContractError('build log needs an input/output identity record')
        record = load(safe_path(root, artifacts[binding]['path']))
        if record.get('schema') != 'wiki-report-build-v1' or record.get('exit_code') != 0:
            raise ContractError('build record is missing or unsuccessful')
        targets = strings(check.get('targets'), 'build targets')
        if aid not in targets or not any(artifacts.get(t, {}).get('kind') == 'pdf' for t in targets):
            raise ContractError('build record must bind both log and PDF')
        for target in targets:
            if target not in artifacts or record.get('files', {}).get(target) != digest(safe_path(root, artifacts[target]['path']).read_bytes()):
                raise ContractError('build identity is stale')
    return 'passed', 'declared assertion satisfied', {}


def check_contract(root: Path, manifest: str, *, previous: dict | None = None, quick=False) -> dict:
    root = root.resolve(); started = time.monotonic()
    result = {'schema': RECEIPT, 'run_id': uuid4().hex, 'created_at': datetime.now(timezone.utc).isoformat(),
              'manifest': manifest, 'contract_id': None, 'contract_sha256': None, 'evaluator_sha256': evaluator_identity(),
              'status': 'tool_error', 'release_allowed': False, 'checks': [], 'artifacts': {}, 'issues': [],
              'affected_nodes': [], 'attachments': {}, 'boundary': 'Declared checks and audit provenance, not scientific truth certification.'}
    def outcome(ident, status, reason, *, required=True, details=None):
        result['checks'].append({'id': ident, 'status': status, 'required': required, 'reason': reason, 'details': details or {}})
        if status != 'passed':
            result['issues'].append({'check_id': ident, 'status': status, 'reason': reason})
    try:
        path = safe_path(root, manifest); raw = path.read_bytes(); contract = load(path)
        result['contract_sha256'] = digest(raw)
        artifacts, nodes, sections, checks, metrics, order = validate(root, contract)
        result['contract_id'] = contract['id']; result['contract_version'] = contract['version']
        result['tools'] = tool_versions(contract)
        before = snapshots(root, artifacts)
        result['artifacts'] = {aid: {'path': a['path'], 'kind': a['kind'], 'sha256': before[aid]} for aid, a in artifacts.items()}
        changes = set(before)
        criterion_change = True
        if previous and previous.get('schema') == RECEIPT and previous.get('contract_id') == contract['id']:
            changes = {aid for aid, value in before.items() if previous.get('artifacts', {}).get(aid, {}).get('sha256') != value}
            criterion_change = previous.get('contract_sha256') != result['contract_sha256'] or previous.get('evaluator_sha256') != result['evaluator_sha256'] or previous.get('tools') != result['tools']
        result['input_artifacts'] = {aid: before[aid] for aid in artifacts if any(aid in n['inputs'] for n in nodes.values()) and not any(aid in n['outputs'] for n in nodes.values())}
        result['changed_artifacts'] = sorted(changes)
        result['criteria_changed'] = criterion_change
        expected_pages, page_owners = audit_attachments(root, artifacts, checks)
        observed_pages = {name: digest(safe_path(root, name).read_bytes()) if safe_path(root, name).is_file() else None for name in expected_pages}
        result['observed_attachments'] = observed_pages
        old_pages = previous.get('observed_attachments', {}) if previous else {}
        changed_pages = {name for name in set(observed_pages) | set(old_pages) if observed_pages.get(name) != old_pages.get(name)}
        result['changed_attachments'] = sorted(changed_pages)
        invalidated = changes | {aid for name in changed_pages for aid in page_owners.get(name, set())}
        result['affected_nodes'] = affected_nodes(nodes, invalidated, all_nodes=criterion_change, checks=checks, metrics=metrics)
        result['rerun_plan'] = [{'node_id': nid, 'owner': nodes[nid]['owner'], 'checks': nodes[nid]['acceptance']} for nid in order if nid in result['affected_nodes']]
        for aid, artifact in artifacts.items():
            if before[aid] is None:
                outcome('artifact.' + aid, 'failed', f'missing artifact {artifact["path"]}'); continue
            outcome('artifact.' + aid, 'passed', 'declared artifact exists and was hashed')
            if artifact['kind'] in TEXT_KINDS:
                issues = syntax.check_bytes(artifact['path'], safe_path(root, artifact['path']).read_bytes())
                outcome('syntax.' + aid, 'failed' if issues else 'passed', '; '.join(f'{i.line}:{i.code}' for i in issues) or 'syntax checked',
                        details={'diagnostics': [vars(i) for i in issues]})
        for section in sections.values():
            try:
                text = safe_path(root, artifacts[section['artifact']]['path']).read_text(encoding='utf-8-sig')
                found = re.findall(r'^#{1,6}\s+(.+?)\s*#*$', section_text(text, None), re.M)
                if found.count(section['heading']) != 1:
                    raise ContractError('declared section heading must occur exactly once')
                outcome('section.' + section['id'], 'passed', 'section present')
            except (OSError, ValueError) as exc:
                outcome('section.' + section['id'], 'failed', str(exc))
        view = contract.get('view_artifact')
        if view:
            actual = safe_path(root, artifacts[view]['path'])
            outcome('view', 'passed' if actual.is_file() and actual.read_text(encoding='utf-8') == render_view(contract) else 'failed',
                    'generated view must exactly match current contract')
        for ident, check in checks.items():
            try:
                status, reason, details = run_check(root, check, artifacts, metrics, contract, quick=quick)
            except (OSError, subprocess.SubprocessError, RuntimeError) as exc:
                status, reason, details = 'tool_error', str(exc), {}
            except (ValueError, KeyError, TypeError, AttributeError, InvalidOperation, IndexError) as exc:
                status, reason, details = 'failed', str(exc), {}
            outcome(ident, status, reason, required=check.get('required', True), details=details)
            if status == 'passed' and check['type'] == 'audit' and check.get('scope') == 'visual':
                audit = load(safe_path(root, artifacts[check['artifact']]['path']))
                for page in audit['pages']:
                    result['attachments'][page['path']] = page['sha256']
        if before != snapshots(root, artifacts) or path.read_bytes() != raw:
            outcome('snapshot', 'tool_error', 'input or output changed during validation; rerun on a stable snapshot')
        for c in checks.values():
            if c['type'] != 'audit' or c.get('scope') != 'visual':
                continue
            current = next(r for r in result['checks'] if r['id'] == c['id'])
            related = [r for r in result['checks'] if r['id'] in checks and checks[r['id']]['type'] == 'pdf' and checks[r['id']]['artifact'] in c.get('targets', []) and checks[r['id']].get('required', True) is True and checks[r['id']].get('pages') == c.get('pages')]
            if current['status'] == 'passed' and not any(r['status'] == 'passed' for r in related):
                current['status'] = 'not_checked' if any(r['status'] == 'not_checked' for r in related) else 'failed'
                current['reason'] = 'visual coverage needs a successful mandatory PDF check'
                result['issues'].append({'check_id': c['id'], 'status': current['status'], 'reason': current['reason']})
        statuses = {item['status'] for item in result['checks'] if item['required']}
        result['status'] = next((s for s in ('tool_error', 'failed', 'not_checked') if s in statuses), 'passed')
        result['release_allowed'] = result['status'] == 'passed'
        result['nodes'] = {nid: {'owner': n['owner'], 'affected': nid in result['affected_nodes'],
                               'acceptance': {cid: next(c['status'] for c in result['checks'] if c['id'] == cid) for cid in n['acceptance']}}
                           for nid, n in nodes.items()}
    except (OSError, ValueError, KeyError, TypeError, AttributeError, RecursionError) as exc:
        outcome('contract', 'failed', str(exc)); result['status'] = 'failed'
    result['elapsed_seconds'] = round(time.monotonic() - started, 6)
    return result


def verify_receipt(root, receipt, *, expected_manifest=None):
    if not isinstance(receipt, dict) or receipt.get('schema') != RECEIPT:
        return ['invalid receipt schema']
    if (not isinstance(receipt.get('artifacts'), dict) or any(not isinstance(a, dict) for a in receipt['artifacts'].values())
            or not isinstance(receipt.get('checks'), list) or any(not isinstance(c, dict) for c in receipt['checks'])
            or not isinstance(receipt.get('attachments', {}), dict)):
        return ['malformed receipt inventory']
    errors = []
    if receipt.get('status') != 'passed' or receipt.get('release_allowed') is not True:
        errors.append('receipt does not permit release')
    try:
        manifest = safe_path(root, receipt['manifest'])
        if expected_manifest is not None and manifest.resolve() != safe_path(root, expected_manifest).resolve():
            errors.append('receipt belongs to a different registered contract')
        if digest(manifest.read_bytes()) != receipt.get('contract_sha256'):
            errors.append('contract changed since QA')
        if evaluator_identity() != receipt.get('evaluator_sha256'):
            errors.append('evaluator changed since QA')
        contract = load(manifest)
        artifacts, _, sections, declared_checks, _, _ = validate(root, contract)
        if receipt.get('tools') != tool_versions(contract):
            errors.append('render/PDF tool versions changed since QA')
        if receipt.get('contract_id') != contract['id'] or set(receipt.get('artifacts', {})) != set(artifacts):
            errors.append('receipt artifact/contract inventory does not match')
        expected_checks = {'artifact.' + aid for aid in artifacts}
        expected_checks.update('syntax.' + aid for aid, a in artifacts.items() if a['kind'] in TEXT_KINDS)
        expected_checks.update('section.' + sid for sid in sections)
        expected_checks.update(declared_checks)
        if contract.get('view_artifact'):
            expected_checks.add('view')
        actual_checks = receipt.get('checks', [])
        if {c.get('id') for c in actual_checks} != expected_checks or len(actual_checks) != len(expected_checks):
            errors.append('receipt check inventory does not match contract')
        for c in actual_checks:
            required = declared_checks.get(c.get('id'), {}).get('required', True)
            if c.get('required') is not required or (required and c.get('status') != 'passed'):
                errors.append('required check not passed in receipt')
        expected_attachments, _ = audit_attachments(root, artifacts, declared_checks)
        passed_visual_checks = {c['id'] for c in actual_checks if c.get('status') == 'passed'}
        required_names = set()
        for c in declared_checks.values():
            if c['id'] in passed_visual_checks and c['type'] == 'audit' and c.get('scope') == 'visual':
                audit = load(safe_path(root, artifacts[c['artifact']]['path']))
                required_names.update(p['path'] for p in audit['pages'])
        exact_attachments = {name: expected_attachments[name] for name in required_names}
        if receipt.get('attachments', {}) != exact_attachments:
            errors.append('visual attachment inventory does not match audited page coverage')
        for name, expected in receipt.get('attachments', {}).items():
            attachment = safe_path(root, name)
            if not attachment.is_file() or digest(attachment.read_bytes()) != expected:
                errors.append('visual page evidence changed or missing')
        for aid, a in receipt.get('artifacts', {}).items():
            if aid in artifacts and a.get('path') != artifacts[aid]['path']:
                errors.append('artifact path differs from declared contract')
            path = safe_path(root, a['path'])
            if not path.is_file() or digest(path.read_bytes()) != a.get('sha256'):
                errors.append(f'artifact changed or missing: {aid}')
        checks = receipt.get('checks')
        if not isinstance(checks, list) or not checks or any(c.get('required', True) and c.get('status') != 'passed' for c in checks):
            errors.append('required checks were not all passed')
    except (OSError, ValueError, KeyError, TypeError) as exc:
        errors.append(str(exc))
    return errors


def save_receipt(root, destination, receipt):
    path = safe_path(root, destination, output=True)
    protected = {safe_path(root, receipt['manifest']).resolve()}
    protected.update(safe_path(root, a['path']).resolve() for a in receipt['artifacts'].values())
    if path.resolve() in protected:
        raise ContractError('receipt cannot overwrite contract or artifact')
    if path.exists():
        old = load(path)
        if not isinstance(old, dict) or old.get('schema') != RECEIPT or old.get('contract_id') != receipt['contract_id']:
            raise ContractError('refusing to overwrite unrelated file')
    history = root / 'tmp/report-qa/runs' / receipt['run_id'] / 'receipt.json'
    if not history.resolve().is_relative_to(root):
        raise ContractError('history path escape')
    atomic_json(history, receipt); atomic_json(path, receipt)


def registry(root):
    path = root / REGISTRY
    if not path.is_file():
        return []
    obj = load(path)
    if not isinstance(obj, dict) or obj.get('schema') != 'wiki-report-registry-v1':
        raise ContractError('invalid report registry')
    entries = records(obj, 'reports')
    for entry in entries.values():
        safe_path(root, entry.get('contract')); safe_path(root, entry.get('receipt'), output=True)
        if not isinstance(entry.get('active', True), bool):
            raise ContractError('registry active flag must be boolean')
    return [e for e in entries.values() if e.get('active', True)]


def registered_snapshot(root):
    result = {}
    for entry in registry(root):
        path = safe_path(root, entry['contract']); contract = load(path)
        artifacts, *_ = validate(root, contract)
        expected, _ = audit_attachments(root, artifacts, {c['id']: c for c in contract['checks']})
        pages = {name: digest(safe_path(root, name).read_bytes()) if safe_path(root, name).is_file() else None for name in expected}
        receipt = safe_path(root, entry['receipt'])
        result[entry['id']] = {'manifest': digest(path.read_bytes()), 'artifacts': snapshots(root, artifacts),
                                'evaluator': evaluator_identity(), 'tools': tool_versions(contract), 'pages': pages,
                                'receipt': digest(receipt.read_bytes()) if receipt.is_file() else None}
    return result


def registry_gate(root, changed=None):
    reports = []
    try:
        for entry in registry(root):
            contract = load(safe_path(root, entry['contract'])); artifacts, *_ = validate(root, contract)
            related = {entry['contract'], REGISTRY, 'system/scripts/report_qa.py', 'system/scripts/report_pdf_qa.py', 'system/scripts/documents_qa.py'}
            related.add(entry['receipt'])
            related.update(a['path'] for a in artifacts.values())
            expected, _ = audit_attachments(root, artifacts, {c['id']: c for c in contract['checks']})
            related.update(expected)
            if changed is not None and not related.intersection(changed):
                continue
            path = safe_path(root, entry['receipt']); receipt = load(path) if path.is_file() else None
            issues = verify_receipt(root, receipt, expected_manifest=entry['contract'])
            reports.append({'id': entry['id'], 'issues': issues})
        return {'ok': not any(r['issues'] for r in reports), 'reports': reports}
    except (OSError, ValueError, TypeError, KeyError) as exc:
        return {'ok': False, 'reports': reports, 'error': str(exc)}


def summarize(receipts):
    statuses = Counter(); defects = Counter(); durations = []
    seen = set(); series = {}
    for r in receipts:
        if not isinstance(r, dict) or r.get('schema') != RECEIPT or r.get('run_id') in seen:
            continue
        seen.add(r['run_id']); statuses[r['status']] += 1; durations.append(r['elapsed_seconds'])
        key = (r['contract_id'], r['contract_sha256'], r['evaluator_sha256'], json.dumps(r.get('input_artifacts', {}), sort_keys=True))
        series.setdefault(key, []).append(r)
        for issue in r['issues']:
            defects[issue['check_id']] += 1
    first = [min(group, key=lambda r: r['created_at']) for group in series.values()]
    return {'schema': 'wiki-report-summary-v1', 'runs': len(seen), 'statuses': dict(statuses), 'series': len(first),
            'first_passes': sum(r['status'] == 'passed' for r in first),
            'first_pass_rate': sum(r['status'] == 'passed' for r in first) / len(first) if first else None,
            'pass_rate': statuses['passed'] / len(seen) if seen else None,
            'rerun_runs': len(seen) - len(first), 'defect_occurrences': dict(defects),
            'repeat_defects': {k: v for k, v in defects.items() if v > 1},
            'elapsed_seconds': sum(durations), 'token_cost': None, 'human_review_time': None,
            'boundary': 'Observed QA runs only; unknown costs are null, never zero; no scientific quality score.'}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__); parser.add_argument('--root', type=Path, default=syntax.ROOT)
    sub = parser.add_subparsers(dest='command', required=True)
    check = sub.add_parser('check'); check.add_argument('manifest'); check.add_argument('--receipt'); check.add_argument('--previous'); check.add_argument('--quick', action='store_true')
    view = sub.add_parser('view'); view.add_argument('manifest'); view.add_argument('--output', required=True)
    verify = sub.add_parser('verify'); verify.add_argument('receipt')
    summary = sub.add_parser('summary'); summary.add_argument('receipts', nargs='+'); summary.add_argument('--output')
    pages = sub.add_parser('render-pages'); pages.add_argument('pdf'); pages.add_argument('--output', required=True)
    sub.add_parser('registry-check')
    args = parser.parse_args(argv); root = args.root.resolve()
    try:
        if args.command == 'check':
            previous = load(safe_path(root, args.previous)) if args.previous else None
            result = check_contract(root, args.manifest, previous=previous, quick=args.quick)
            if args.receipt:
                save_receipt(root, args.receipt, result)
            code = 0 if result['release_allowed'] else 1
        elif args.command == 'view':
            contract = load(safe_path(root, args.manifest)); artifacts, *_ = validate(root, contract)
            path = safe_path(root, args.output, output=True)
            if contract.get('view_artifact') is None or artifacts[contract['view_artifact']]['path'] != args.output:
                raise ContractError('output must be the declared generated view artifact')
            if path.exists() and not syntax.GENERATED.search(path.read_bytes()[:2048]):
                raise ContractError('refusing to overwrite a non-generated document')
            path.parent.mkdir(parents=True, exist_ok=True); path.write_text(render_view(contract), encoding='utf-8')
            result, code = {'status': 'passed', 'output': args.output}, 0
        elif args.command == 'verify':
            issues = verify_receipt(root, load(safe_path(root, args.receipt))); result, code = {'ok': not issues, 'issues': issues}, int(bool(issues))
        elif args.command == 'summary':
            result = summarize([load(safe_path(root, p)) for p in args.receipts]); code = 0
            if args.output:
                atomic_json(safe_path(root, args.output, output=True), result)
        elif args.command == 'render-pages':
            output = safe_path(root, args.output, output=True)
            if not args.output.startswith('tmp/'):
                raise ContractError('page rendering must use a fresh tmp/ directory')
            result, code = render_pages(safe_path(root, args.pdf), output), 0
            for page in result['pages']:
                page['path'] = Path(page['path']).relative_to(root).as_posix()
        else:
            result = registry_gate(root); code = int(not result['ok'])
    except (OSError, ValueError, TypeError, KeyError, subprocess.SubprocessError) as exc:
        result, code = {'status': 'tool_error', 'release_allowed': False, 'error': str(exc)}, 2
    print(json.dumps(result, ensure_ascii=False, indent=2)); return code


if __name__ == '__main__':
    raise SystemExit(main())
