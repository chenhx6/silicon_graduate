"""Report-level invariants and adversarial delivery/recovery scenarios."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import documents_qa as syntax
import documents_qa_hook as hook
import report_qa as qa


def contract():
    return {
        'schema': qa.SCHEMA, 'id': 'demo', 'version': '1', 'title': 'Report acceptance',
        'artifacts': [
            {'id': 'data', 'path': 'system/data.json', 'kind': 'data'},
            {'id': 'report', 'path': 'outputs/reports/demo.md', 'kind': 'document'},
            {'id': 'view', 'path': 'outputs/reports/sop.md', 'kind': 'generated'},
        ],
        'metrics': [{'id': 'share', 'definition': 'unique item share', 'numerator': 'selected items',
                     'denominator': 'all items', 'grain': 'one item', 'time_window': 'frozen snapshot',
                     'missing_rule': 'explicit label', 'missing_label': '未测量', 'unit': '%', 'decimals': 2,
                     'source': {'artifact': 'data', 'operation': 'ratio', 'numerator_pointer': '/selected',
                                'denominator_pointer': '/total', 'scale': 100}}],
        'nodes': [
            {'id': 'input', 'reader_question': 'which data?', 'metric_ids': [], 'evidence_ids': ['data'],
             'presentation': 'frozen input', 'acceptance': ['artifact.data'], 'depends_on': [], 'owner': 'data-role',
             'inputs': ['data'], 'outputs': []},
            {'id': 'write', 'reader_question': 'what changed?', 'metric_ids': ['share'], 'evidence_ids': ['data'],
             'presentation': 'table and conclusion', 'acceptance': ['headings', 'items', 'share-summary', 'share-table', 'refs'],
             'depends_on': ['input'], 'owner': 'writer-role', 'inputs': ['data'], 'outputs': ['report', 'view']},
        ],
        'sections': [{'id': 'results', 'parent': None, 'title': 'Results', 'artifact': 'report', 'heading': 'Results', 'node_ids': ['write']}],
        'checks': [
            {'id': 'headings', 'type': 'headings', 'artifact': 'report', 'headings': ['Results']},
            {'id': 'items', 'type': 'count', 'artifact': 'report', 'heading': 'Results', 'declared': {'prefix': '共', 'suffix': '项'}},
            {'id': 'share-summary', 'type': 'metric', 'artifact': 'report', 'metric_id': 'share', 'selector': {'prefix': '摘要比例：', 'suffix': '%'}},
            {'id': 'share-table', 'type': 'metric', 'artifact': 'report', 'metric_id': 'share', 'selector': {'prefix': '| share | ', 'suffix': '% |'}},
            {'id': 'refs', 'type': 'references', 'artifact': 'report'},
        ], 'view_artifact': 'view',
    }


GOOD = '# Report\n\n## Results\n\n共2项\n- A\n- B\n\n摘要比例：20.00%\n\n| metric | value |\n| --- | --- |\n| share | 20.00% |\n\nAnchor <a id="result"></a>\n[return](#result)\n'


class ReportFixture(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.c = contract()
        self.put('system/data.json', {'selected': 1, 'total': 5})
        self.put('outputs/reports/demo.md', GOOD)
        self.save_contract()

    def put(self, name, value):
        p = self.root / name; p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(value if isinstance(value, str) else json.dumps(value, ensure_ascii=False), encoding='utf-8')
        return p

    def save_contract(self):
        self.put('system/report.json', self.c)
        self.put('outputs/reports/sop.md', qa.render_view(self.c))

    def check(self, **kwargs):
        return qa.check_contract(self.root, 'system/report.json', **kwargs)

    def failures(self, result):
        return {c['id'] for c in result['checks'] if c['status'] == 'failed'}

class ReportQA(ReportFixture):
    def test_valid_delivery_and_receipt_verify(self):
        r = self.check(); self.assertTrue(r['release_allowed'], r['issues'])
        qa.save_receipt(self.root, 'outputs/reports/qa.json', r)
        self.assertEqual(qa.verify_receipt(self.root, qa.load(self.root/'outputs/reports/qa.json')), [])
        self.assertEqual(len(list((self.root/'tmp/report-qa/runs').glob('*/receipt.json'))), 1)

    def test_count_mismatch_and_cross_section_metric(self):
        self.put('outputs/reports/demo.md', GOOD.replace('共2项', '共3项').replace('| share | 20.00%', '| share | 40.00%'))
        r = self.check(); self.assertFalse(r['release_allowed'])
        self.assertTrue({'items', 'share-table'}.issubset(self.failures(r)))

    def test_missing_metric_is_never_silently_zero(self):
        self.put('system/data.json', {'selected': None, 'total': 5})
        self.put('outputs/reports/demo.md', GOOD.replace('20.00', '0.00'))
        self.assertIn('share-summary', self.failures(self.check()))
        self.put('outputs/reports/demo.md', GOOD.replace('20.00', '未测量'))
        self.assertTrue(self.check()['release_allowed'])

    def test_zero_denominator_keeps_boundary(self):
        self.put('system/data.json', {'selected': 1, 'total': 0})
        self.assertFalse(self.check()['release_allowed'])

    def test_generated_view_drift_and_bad_math_are_checked(self):
        self.put('outputs/reports/sop.md', '<!-- auto-generated -->\n$$\n')
        failures = self.failures(self.check())
        self.assertIn('view', failures); self.assertIn('syntax.view', failures)

    def test_delivery_scope_for_working_raw_and_generated(self):
        names = ['raw/writing/gpt/report.tex', 'raw/proposal/report.tex', 'outputs/generated/report.md']
        for name in names:
            self.put(name, '$$\n')
            self.assertFalse(syntax.eligible(self.root, name))
            self.assertTrue(syntax.eligible(self.root, name, delivery=True))
            self.assertTrue(syntax.scan(self.root, [name], delivery=True)['issues'])
        self.put('outputs/generated.md', '<!-- auto-generated -->\n$$\n')
        self.assertEqual(syntax.scan(self.root, ['outputs/generated.md'])['issues'], [])
        self.assertTrue(syntax.scan(self.root, ['outputs/generated.md'], delivery=True)['issues'])
        self.assertFalse(syntax.in_scope('raw/personal/secret.tex', delivery=True))

    def test_contract_explicitly_checks_working_source(self):
        self.c['artifacts'][1]['path'] = 'raw/writing/gpt/demo.md'
        self.put('raw/writing/gpt/demo.md', GOOD); self.save_contract()
        self.assertTrue(self.check()['release_allowed'])
        self.put('raw/writing/gpt/demo.md', GOOD+'\n$$\n')
        self.assertIn('syntax.report', self.failures(self.check()))

    def test_unknown_and_cyclic_dependencies(self):
        for deps in (['absent'], ['write']):
            self.c = contract(); self.c['nodes'][0]['depends_on'] = deps; self.save_contract()
            self.assertFalse(self.check()['release_allowed'])

    def test_producer_consumer_dependency_required(self):
        self.c['nodes'][0]['outputs'] = ['data']; self.c['nodes'][1]['depends_on'] = []; self.save_contract()
        self.assertFalse(self.check()['release_allowed'])

    def test_duplicate_ids_and_parent_cycles(self):
        self.c['sections'].append(dict(self.c['sections'][0])); self.save_contract()
        self.assertFalse(self.check()['release_allowed'])
        self.c = contract(); self.c['sections'][0]['parent'] = 'results'; self.save_contract()
        self.assertFalse(self.check()['release_allowed'])

    def test_missing_section_anchor_and_figure(self):
        self.put('outputs/reports/demo.md', GOOD.replace('## Results', '## Renamed').replace('](#result)', '](#missing)'))
        self.assertTrue({'section.results', 'refs'}.issubset(self.failures(self.check())))

    def test_missing_input_invalidates_downstream_only(self):
        old = self.check()
        self.put('system/other.json', {'value': 7})
        self.c['artifacts'].append({'id':'other','kind':'data','path':'system/other.json'})
        self.c['nodes'].append({'id': 'unrelated', 'reader_question': 'other?', 'metric_ids': [], 'evidence_ids': [],
                               'presentation': 'other', 'acceptance': ['artifact.other'], 'depends_on': [], 'owner': 'other', 'inputs': ['other'], 'outputs': []})
        self.save_contract(); old = self.check()
        self.put('system/data.json', {'selected': 2, 'total': 5})
        r = self.check(previous=old)
        self.assertEqual(r['affected_nodes'], ['input', 'write'])
        self.assertEqual([p['node_id'] for p in r['rerun_plan']], ['input', 'write'])
        self.assertTrue(qa.verify_receipt(self.root, old))

    def test_resume_keeps_completed_snapshot_and_verified_noop(self):
        r = self.check(); self.put('outputs/receipt.json', r)
        resumed = self.check(previous=qa.load(self.root/'outputs/receipt.json'))
        self.assertTrue(resumed['release_allowed'])
        self.assertEqual(resumed['affected_nodes'], [])
        self.assertEqual(resumed['changed_artifacts'], [])

    def test_changed_criteria_invalidates_all_nodes(self):
        old = self.check(); self.c['version'] = '2'; self.save_contract()
        self.assertTrue(self.check(previous=old)['criteria_changed'])
        self.assertTrue(qa.verify_receipt(self.root, old))

    def test_receipt_cannot_overwrite_evidence(self):
        r = self.check()
        with self.assertRaises(qa.ContractError): qa.save_receipt(self.root, 'outputs/reports/demo.md', r)
        self.put('outputs/other.json', {'unrelated': True})
        with self.assertRaises(qa.ContractError): qa.save_receipt(self.root, 'outputs/other.json', r)

    def test_path_escape_and_protected_aliases(self):
        for name in ('../outside.json', '/etc/passwd', '.', '.git/config', 'raw/personal/secrets.json'):
            with self.assertRaises(qa.ContractError):qa.safe_path(self.root, name)
        self.put('raw/personal/secrets.json', {'secret': 'fixture'})
        (self.root/'system/alias.json').symlink_to(self.root/'raw/personal/secrets.json')
        with self.assertRaises(qa.ContractError):qa.safe_path(self.root, 'system/alias.json')

    def test_strong_claim_requires_sources_and_version_bound_audit(self):
        self.c['checks'].append({'id': 'claim', 'type': 'claim', 'artifact': 'report', 'needle': 'Report',
                                'kind': 'task-inference', 'limitations': 'fixture only', 'alternative': 'other cause', 'sources': []})
        self.save_contract(); self.assertIn('claim', self.failures(self.check()))

    def add_audit(self, basis='self-audit', reviewer='agent-a', producer='agent-a'):
        self.c['artifacts'].append({'id': 'audit', 'path': 'outputs/audit.json', 'kind': 'audit'})
        self.c['checks'].append({'id': 'science-audit', 'type': 'audit', 'artifact': 'audit', 'scope': 'scientific',
                                 'targets': ['report', 'data'], 'claim_ids': ['claim']})
        self.put('outputs/audit.json', {'schema': 'wiki-report-audit-v1', 'reviewer': reviewer, 'producer': producer,
                                       'basis': basis, 'scope': 'scientific', 'status': 'passed', 'checked_claim_ids': ['claim'],
                                       'evidence_boundary': 'synthetic engineering fixture only',
                                       'files': {aid: sha256((self.root/path).read_bytes()).hexdigest() for aid,path in [('report','outputs/reports/demo.md'),('data','system/data.json')]}})
        self.save_contract()

    def test_self_audit_allowed_review_history_is_not_gate(self):
        self.add_audit(); self.c['review_status'] = 'unreviewed'; self.save_contract()
        self.assertTrue(self.check()['release_allowed'])

    def test_fake_independence_and_stale_audit_fail(self):
        self.add_audit(basis='independent')
        self.assertIn('science-audit', self.failures(self.check()))
        self.addCleanup(lambda: None)
        self.c = contract(); self.add_audit()
        self.put('system/data.json', {'selected': 2, 'total': 10})
        self.assertIn('science-audit', self.failures(self.check()))

    def test_tool_error_and_not_checked_remain_distinct(self):
        self.c['checks'].append({'id': 'render', 'type': 'render', 'artifact': 'report'}); self.save_contract()
        self.assertEqual(self.check(quick=True)['status'], 'not_checked')
        with patch.object(syntax, 'check_render', side_effect=RuntimeError('tool unavailable')):
            self.assertEqual(self.check()['status'], 'tool_error')

    def test_summary_deduplicates_runs_and_unknown_cost(self):
        old = self.check(); self.put('outputs/reports/demo.md', GOOD.replace('共2项', '共3项'))
        bad = self.check(); summary = qa.summarize([old, old, bad])
        self.assertEqual(summary['runs'], 2); self.assertEqual(summary['statuses']['failed'], 1)
        self.assertIsNone(summary['token_cost'])

    def test_registry_gate_requires_current_complete_receipt(self):
        self.put(qa.REGISTRY, {'schema': 'wiki-report-registry-v1', 'reports': [{'id': 'demo', 'contract': 'system/report.json', 'receipt': 'outputs/qa.json'}]})
        self.assertFalse(qa.registry_gate(self.root)['ok'])
        qa.save_receipt(self.root, 'outputs/qa.json', self.check())
        self.assertTrue(qa.registry_gate(self.root)['ok'])
        self.put('system/data.json', {'selected': 2, 'total': 10})
        self.assertFalse(qa.registry_gate(self.root)['ok'])
        self.assertTrue(qa.registry_gate(self.root, changed={'knowledge/unrelated.md'})['ok'])

    def test_malformed_contract_values_report_failure_not_traceback(self):
        for value in (None, True, 1, [], {}, ['bad'], ''):
            for key in ('artifacts', 'nodes', 'sections', 'checks', 'metrics', 'id', 'version'):
                bad = contract(); bad[key] = value
                self.put('system/report.json', bad)
                self.assertFalse(self.check()['release_allowed'], (key, value))

    @unittest.skipUnless(shutil.which('pandoc'), 'Pandoc unavailable')
    def test_real_markdown_render(self):
        self.c['checks'].append({'id': 'render', 'type': 'render', 'artifact': 'report'}); self.save_contract()
        self.assertTrue(self.check()['release_allowed'])
        self.put('outputs/reports/demo.md', GOOD+'\n$\\unknowncommand$\n')
        self.assertIn('render', self.failures(self.check()))



    def test_truncated_or_relabelled_receipt_is_not_valid(self):
        r = self.check(); r['checks'] = r['checks'][:1]
        self.assertTrue(qa.verify_receipt(self.root, r))
        r = self.check(); r['artifacts']['report']['path'] = 'system/data.json'
        self.assertTrue(qa.verify_receipt(self.root, r))

    def test_metric_unit_and_duplicate_heading_are_not_silent(self):
        self.c['checks'][2]['selector']['suffix'] = ' MeV'; self.save_contract()
        self.assertIn('share-summary', self.failures(self.check()))
        self.c = contract(); self.save_contract()
        self.put('outputs/reports/demo.md', GOOD+'\n## Results\n')
        self.assertIn('section.results', self.failures(self.check()))

    def test_figure_label_must_reference_the_actual_file(self):
        self.put('outputs/reports/figure.svg', '<svg/>')
        self.c['artifacts'].append({'id':'figure','kind':'figure','path':'outputs/reports/figure.svg'})
        self.c['checks'][-1]['figures'] = [{'artifact':'figure','label':'Figure 1'}]
        self.save_contract(); self.put('outputs/reports/demo.md', GOOD+'\nFigure 1\n![Figure 1](wrong.svg)\n')
        self.assertIn('refs', self.failures(self.check()))
        self.put('outputs/reports/demo.md', GOOD+'\n![Figure 1](figure.svg)\n')
        self.assertTrue(self.check()['release_allowed'])

    def test_yamls_duplicate_keys_are_rejected(self):
        self.put('system/duplicate.json','{"schema":1,"schema":2}')
        with self.assertRaises(qa.ContractError):qa.load(self.root/'system/duplicate.json')
        try:
            import yaml
        except ImportError:
            return
        self.put('system/duplicate.yaml','schema: 1\nschema: 2\n')
        with self.assertRaises(qa.ContractError):qa.load(self.root/'system/duplicate.yaml')



    def test_registered_contract_rejects_foreign_receipt(self):
        qa.save_receipt(self.root,'outputs/qa-a.json',self.check())
        other=deepcopy(self.c);other['id']='other';other['artifacts'][1]['path']='outputs/missing.md'
        self.put('system/other-contract.json',other)
        self.put(qa.REGISTRY,{'schema':'wiki-report-registry-v1','reports':[{'id':'other','contract':'system/other-contract.json','receipt':'outputs/qa-a.json'}]})
        self.assertFalse(qa.registry_gate(self.root)['ok'])

    def test_zero_match_cardinality_cannot_bypass_metric(self):
        for c in self.c['checks']:
            if c['type']=='metric':c['selector']['matches']=0
        self.save_contract();self.put('outputs/reports/demo.md',GOOD.replace('摘要比例：','摘要为').replace('| share | ','| ratio | '))
        failures=self.failures(self.check())
        self.assertTrue({'share-summary','share-table'}.issubset(failures))

    def test_implicit_evidence_and_metric_dependencies_invalidate(self):
        for node in self.c['nodes']:node['inputs']=[]
        self.save_contract();old=self.check();self.assertTrue(old['release_allowed'])
        self.put('system/data.json',{'selected':2,'total':10})
        r=self.check(previous=old);self.assertTrue(r['release_allowed'])
        self.assertEqual(r['affected_nodes'],['input','write'])

    def test_resolved_destination_and_document_aliases_are_rejected(self):
        (self.root/'knowledge').mkdir()
        (self.root/'outputs/to-knowledge').symlink_to(self.root/'knowledge',target_is_directory=True)
        with self.assertRaises(qa.ContractError):qa.safe_path(self.root,'outputs/to-knowledge/receipt.json',output=True)
        self.put('.env.fixture','synthetic secret')
        (self.root/'system/to-env.json').symlink_to(self.root/'.env.fixture')
        with self.assertRaises(qa.ContractError):qa.safe_path(self.root,'system/to-env.json')
        self.put('raw/personal/fixture.md','synthetic secret')
        (self.root/'outputs/to-private').symlink_to(self.root/'raw/personal',target_is_directory=True)
        self.assertFalse(syntax.eligible(self.root,'outputs/to-private/fixture.md',delivery=True))

    def test_committed_failed_report_is_rejected_by_actual_preflight(self):
        import contextlib,io,subprocess
        import wiki_automation_preflight as preflight
        for name in ('raw','knowledge','outputs','system','tools','tmp'):(self.root/name).mkdir(exist_ok=True)
        self.put('knowledge/projects/a130-thesis-evidence-matrix.md','# canonical migration fixture\n')
        self.put('outputs/reports/demo.md',GOOD.replace('共2项','共3项'))
        qa.save_receipt(self.root,'outputs/qa.json',self.check())
        self.put(qa.REGISTRY,{'schema':'wiki-report-registry-v1','reports':[{'id':'demo','contract':'system/report.json','receipt':'outputs/qa.json'}]})
        for args in [('init','-q'),('add','--','system','outputs'),('-c','user.name=Fixture','-c','user.email=fixture@example.invalid','commit','-qm','failed report')]:
            subprocess.run(['git','-C',str(self.root),*args],check=True,capture_output=True)
        out=io.StringIO()
        with patch.object(sys,'argv',['preflight','--root',str(self.root)]),contextlib.redirect_stdout(out):
            code=preflight.main()
        result=json.loads(out.getvalue())
        self.assertEqual(code,1);self.assertIn('report_gate',result,result);self.assertFalse(result['report_gate']['ok'])



    def test_valid_yaml_contract_and_unknown_artifact_kind(self):
        try:
            import yaml
        except ImportError:
            self.skipTest('PyYAML not installed; JSON remains dependency-free')
        self.put('system/report.yaml',yaml.safe_dump(self.c,allow_unicode=True))
        self.assertTrue(qa.check_contract(self.root,'system/report.yaml')['release_allowed'])
        self.c['artifacts'][1]['kind']='documnt';self.save_contract()
        self.assertFalse(self.check()['release_allowed'])


    def test_changed_external_tool_identity_invalidates_receipt(self):
        r=self.check()
        with patch.object(qa,'tool_versions',return_value={'pandoc':'changed-version'}):
            self.assertTrue(qa.verify_receipt(self.root,r))
            resumed=self.check(previous=r)
            self.assertTrue(resumed['criteria_changed'])
            self.assertEqual(resumed['affected_nodes'],['input','write'])


    def test_malformed_receipt_inventory_never_passes_or_crashes(self):
        r=self.check()
        for key in ('artifacts','checks','attachments'):
            for value in (None,True,1,'bad',{'bad':None},[None]):
                bad=deepcopy(r);bad[key]=value
                self.assertTrue(qa.verify_receipt(self.root,bad),(key,value))


    def test_malformed_unused_optional_visual_audit_stays_optional(self):
        self.c['artifacts'].append({'id':'optional-audit','kind':'audit','path':'outputs/optional-audit.json'})
        self.c['checks'].append({'id':'optional-visual','type':'audit','artifact':'optional-audit','scope':'visual','targets':['report'],'pages':1,'required':False})
        self.put('outputs/optional-audit.json','{broken JSON');self.save_contract()
        r=self.check();self.assertTrue(r['release_allowed'],r['issues'])
        self.assertEqual(next(c for c in r['checks'] if c['id']=='optional-visual')['status'],'failed')
        self.assertEqual(qa.verify_receipt(self.root,r),[])


    def test_pandoc_attribute_is_not_silently_treated_as_gfm_anchor(self):
        self.put('outputs/reports/demo.md',GOOD.replace('<a id="result"></a>','{#result}'))
        self.assertIn('refs',self.failures(self.check()))
        self.c['checks'][-1]['anchor_style']='pandoc';self.save_contract()
        self.assertTrue(self.check()['release_allowed'])

class HookDeliveryQA(ReportFixture):
    # Reuse fixture helpers without duplicating inherited report tests.
    def test_registered_data_only_change_is_observed_by_hook(self):
        import subprocess
        def git(*args):
            subprocess.run(['git', '-C', str(self.root), *args], check=True, capture_output=True)
        self.put(qa.REGISTRY, {'schema': 'wiki-report-registry-v1', 'reports': [{'id':'demo','contract':'system/report.json','receipt':'outputs/qa.json'}]})
        git('init', '-q'); git('add', '--', 'system', 'outputs')
        git('-c','user.name=Fixture','-c','user.email=fixture@example.invalid','commit','-qm','fixture')
        payload={'session_id':'report-fixture','turn_id':'turn','hook_event_name':'UserPromptSubmit'}
        hook.handle(self.root,payload)
        self.put('system/data.json', {'selected': 2, 'total': 5})
        response=hook.handle(self.root,dict(payload,hook_event_name='Stop'))
        self.assertIn('Delivery remains',response['systemMessage'])
        self.assertFalse((self.root/'outputs/qa.json').exists())
        turn=qa.load(hook.turn_cache(self.root) / f"{hook.turn_key(payload)}-qa.json")
        report=qa.load(self.root/turn['reports'][0]['receipt']);self.assertFalse(report['release_allowed'])
        self.assertEqual(report['affected_nodes'],['input','write'])



    def test_authoring_source_discovery_and_receipt_change(self):
        import subprocess
        self.put('raw/proposal/demo.tex','stable')
        for args in [('init','-q'),('add','--','system','outputs','raw'),('-c','user.name=Fixture','-c','user.email=fixture@example.invalid','commit','-qm','fixture')]:
            subprocess.run(['git','-C',str(self.root),*args],check=True,capture_output=True)
        payload={'session_id':'raw-fixture','turn_id':'turn','hook_event_name':'UserPromptSubmit'}
        hook.handle(self.root,payload);self.put('raw/proposal/demo.tex','$$\n')
        self.assertIn('raw/proposal/demo.tex',syntax.changed_paths(self.root,delivery=True))
        response=hook.handle(self.root,dict(payload,hook_event_name='Stop'))
        self.assertEqual(response['decision'],'block')



    def test_tool_version_change_selects_registered_report_in_hook(self):
        import subprocess
        self.c['checks'].append({'id':'render','type':'render','artifact':'report'});self.save_contract()
        self.put(qa.REGISTRY,{'schema':'wiki-report-registry-v1','reports':[{'id':'demo','contract':'system/report.json','receipt':'outputs/qa.json'}]})
        with patch.object(qa,'tool_versions',return_value={'pandoc':'old'}),patch.object(syntax,'check_render',return_value=[]):
            qa.save_receipt(self.root,'outputs/qa.json',self.check())
        full_receipt = (self.root/'outputs/qa.json').read_bytes()
        for args in [('init','-q'),('add','--','system','outputs'),('-c','user.name=Fixture','-c','user.email=fixture@example.invalid','commit','-qm','fixture')]:
            subprocess.run(['git','-C',str(self.root),*args],check=True,capture_output=True)
        payload={'session_id':'tool-fixture','turn_id':'turn','hook_event_name':'UserPromptSubmit'}
        with patch.object(qa,'tool_versions',return_value={'pandoc':'old'}):hook.handle(self.root,payload)
        self.put('outputs/reports/unrelated.md','valid document')
        with patch.object(qa,'tool_versions',return_value={'pandoc':'new'}):
            response=hook.handle(self.root,dict(payload,hook_event_name='Stop'))
            self.assertFalse(qa.registry_gate(self.root)['ok'])
        self.assertIn('Delivery remains',response['systemMessage'])
        self.assertEqual((self.root/'outputs/qa.json').read_bytes(), full_receipt)
        turn=qa.load(hook.turn_cache(self.root) / f"{hook.turn_key(payload)}-qa.json")
        self.assertEqual(qa.load(self.root/turn['reports'][0]['receipt'])['status'],'not_checked')

    def test_passing_quick_report_still_requires_complete_receipt(self):
        import subprocess
        self.put(qa.REGISTRY, {'schema': 'wiki-report-registry-v1', 'reports': [
            {'id': 'demo', 'contract': 'system/report.json', 'receipt': 'outputs/qa.json'}]})
        for args in [('init','-q'),('add','--','system','outputs'),('-c','user.name=Fixture','-c','user.email=fixture@example.invalid','commit','-qm','fixture')]:
            subprocess.run(['git','-C',str(self.root),*args],check=True,capture_output=True)
        payload = {'session_id': 'report-fixture', 'turn_id': 'passing-quick', 'hook_event_name': 'UserPromptSubmit'}
        hook.handle(self.root, payload)
        self.put('system/data.json', {'selected': 1, 'total': 5, 'metadata': 'changed'})
        response = hook.handle(self.root, dict(payload, hook_event_name='Stop'))
        self.assertIn('Run the complete report QA', response['systemMessage'])
        turn = qa.load(hook.turn_cache(self.root) / f"{hook.turn_key(payload)}-qa.json")
        self.assertEqual(turn['reports'][0]['quick_status'], 'passed')
        self.assertEqual(turn['status'], 'not_checked')
        self.assertFalse(turn['delivery_allowed'])
        self.assertFalse(qa.load(self.root/turn['reports'][0]['receipt'])['release_allowed'])
        self.assertFalse((self.root/'outputs/qa.json').exists())
        self.assertFalse(qa.registry_gate(self.root)['ok'])

@unittest.skipUnless(shutil.which('pdflatex') and shutil.which('pdfinfo') and shutil.which('pdftoppm'), 'PDF toolchain unavailable')
class PDFDeliveryQA(ReportFixture):
    @classmethod
    def setUpClass(cls):
        import subprocess
        cls.pdf_temp = TemporaryDirectory(); cls.addClassCleanup(cls.pdf_temp.cleanup)
        folder = Path(cls.pdf_temp.name)
        (folder/'page.tex').write_text(r"\documentclass[12pt]{article}\begin{document}Report QA. $a+b=c$.\end{document}")
        subprocess.run(['pdflatex','-no-shell-escape','-halt-on-error','-interaction=nonstopmode','-output-directory',str(folder),str(folder/'page.tex')],check=True,capture_output=True)
        cls.pdf_bytes = (folder/'page.pdf').read_bytes()
        cls.log = (folder/'page.log').read_text()

    def setup_pdf(self):
        folder = self.root/'outputs/reports'; (folder/'page.pdf').write_bytes(self.pdf_bytes)
        self.c['artifacts'].append({'id':'pdf','path':'outputs/reports/page.pdf','kind':'pdf'})
        self.c['checks'].append({'id':'pdf','artifact':'pdf','type':'pdf','pages':1,'min_font_pt':8})
        self.save_contract()

    def test_actual_pdf_fonts_geometry_and_wrong_page_count(self):
        self.setup_pdf(); r=self.check();self.assertTrue(r['release_allowed'],r['issues'])
        self.c['checks'][-1]['pages']=2;self.save_contract()
        self.assertIn('pdf',self.failures(self.check()))

    def test_visual_page_audit_and_changed_page_evidence(self):
        self.setup_pdf()
        rendered=qa.render_pages(self.root/'outputs/reports/page.pdf', self.root/'tmp/pages')
        pages=[dict(p,path=Path(p['path']).relative_to(self.root).as_posix(),status='passed') for p in rendered['pages']]
        audit={'schema':'wiki-report-audit-v1','reviewer':'visual-agent','producer':'writer-agent','basis':'self-audit',
               'scope':'visual','status':'passed','files':{'pdf':sha256(self.pdf_bytes).hexdigest()},'pages':pages}
        self.put('outputs/visual.json',audit)
        self.c['artifacts'].append({'id':'visual','path':'outputs/visual.json','kind':'audit'})
        self.c['checks'].append({'id':'visual','artifact':'visual','type':'audit','scope':'visual','targets':['pdf'],'pages':1})
        self.save_contract();r=self.check();self.assertTrue(r['release_allowed'],r['issues'])
        self.put(qa.REGISTRY,{'schema':'wiki-report-registry-v1','reports':[{'id':'demo','contract':'system/report.json','receipt':'outputs/qa.json'}]})
        qa.save_receipt(self.root,'outputs/qa.json',r)
        before=qa.registered_snapshot(self.root)
        image=self.root/pages[0]['path'];image.write_bytes(image.read_bytes()+b'changed')
        self.assertTrue(qa.verify_receipt(self.root,r))
        truncated=deepcopy(r);truncated['attachments']={}
        self.assertTrue(qa.verify_receipt(self.root,truncated))
        self.assertNotEqual(before,qa.registered_snapshot(self.root))
        self.assertFalse(qa.registry_gate(self.root,changed={pages[0]['path']})['ok'])
        self.assertIn('visual',self.failures(self.check()))

    def test_build_log_binds_sources_pdf_and_log(self):
        self.setup_pdf();self.put('outputs/build.log',self.log)
        self.c['artifacts'] += [{'id':'log','kind':'build-log','path':'outputs/build.log'}, {'id':'build','kind':'record','path':'outputs/build.json'}]
        self.c['checks'].append({'id':'build','artifact':'log','type':'build-log','binding_artifact':'build','targets':['log','pdf','report'],'required_text':'Output written on'})
        self.put('outputs/build.json', {'schema':'wiki-report-build-v1','exit_code':0,'files':{'log':sha256(self.log.encode()).hexdigest(),'pdf':sha256(self.pdf_bytes).hexdigest(),'report':sha256(GOOD.encode()).hexdigest()}})
        self.save_contract();self.assertTrue(self.check()['release_allowed'])
        self.put('outputs/build.log',self.log+'\nOverfull box\n');self.assertIn('build',self.failures(self.check()))


    def test_optional_failed_pdf_cannot_satisfy_visual_gate(self):
        self.setup_pdf();self.c['checks'][-1].update(required=False,pages=2)
        rendered=qa.render_pages(self.root/'outputs/reports/page.pdf',self.root/'tmp/pages')
        first=Path(rendered['pages'][0]['path']);second=first.with_name('page-2.png');second.write_bytes(first.read_bytes())
        pages=[{'page':i,'path':p.relative_to(self.root).as_posix(),'sha256':sha256(p.read_bytes()).hexdigest(),'status':'passed'} for i,p in enumerate((first,second),1)]
        self.put('outputs/visual.json',{'schema':'wiki-report-audit-v1','reviewer':'agent','producer':'agent','basis':'self-audit','scope':'visual','status':'passed','files':{'pdf':sha256(self.pdf_bytes).hexdigest()},'pages':pages})
        self.c['artifacts'].append({'id':'visual','kind':'audit','path':'outputs/visual.json'})
        self.c['checks'].append({'id':'visual','type':'audit','artifact':'visual','scope':'visual','targets':['pdf'],'pages':2})
        self.save_contract();r=self.check();self.assertFalse(r['release_allowed'])
        self.assertIn('visual',self.failures(r))


if __name__ == '__main__':
    unittest.main()
