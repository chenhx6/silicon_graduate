import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import wiki_lookup
import wiki_lookup_eval
import wiki_lookup_hook as hook


class HookTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.page = self.root / 'knowledge/methods/branch.md'
        self.page.parent.mkdir(parents=True)
        self.page.write_text('# 历史反例\n混合比的第二根不能忽略。', encoding='utf-8')
        self.request = {'hook_event_name': 'UserPromptSubmit', 'session_id': 'conversation',
                        'turn_id': '1', 'prompt': '混合比怎么计算？'}

    def test_bounded_context_and_no_scientific_claim(self):
        wiki_lookup.update_index(self.root)
        result = hook.handle(self.root, self.request)
        context = result['hookSpecificOutput']['additionalContext']
        self.assertIn('knowledge/methods/branch.md:2', context)
        self.assertNotIn('不能忽略', context)
        self.assertNotIn('prompt', ''.join(f.read_text() for f in (self.root / 'tmp').rglob('*.json')))
        self.page.write_text('old', encoding='utf-8')
        self.assertNotIn('branch.md', str(hook.handle(self.root, self.request)))

    def test_cli_without_site_packages(self):
        """Codex can resolve python3 to system Python outside the login shell."""
        wiki_lookup.update_index(self.root)
        command = [sys.executable, '-B', '-S', '-c',
                   'import sys, pathlib; import wiki_lookup_hook as h; '
                   'h.ROOT = pathlib.Path(sys.argv[1]); h.main()', str(self.root)]
        for payload in (dict(self.request, prompt='检查钩子'), self.request,
                        dict(self.request, hook_event_name='Stop')):
            with self.subTest(event=payload['hook_event_name'], prompt=payload['prompt']):
                run = subprocess.run(command, cwd=Path(hook.__file__).parent, input=json.dumps(payload),
                                     text=True, capture_output=True, timeout=6)
                self.assertEqual(run.returncode, 0, run.stderr)
                response = json.loads(run.stdout)
                if payload == self.request:
                    self.assertIn('branch.md', response['hookSpecificOutput']['additionalContext'])
                else:
                    self.assertEqual(response, {})

    def test_refresh_uses_the_active_virtual_environment(self):
        script = self.root / 'system/scripts/wiki_refresh.py'
        script.parent.mkdir(parents=True)
        script.touch()
        venv = self.root / 'venv'
        python = venv / ('Scripts/python.exe' if os.name == 'nt' else 'bin/python3')
        python.parent.mkdir(parents=True)
        python.touch(mode=0o755)
        with patch.dict(os.environ, VIRTUAL_ENV=str(venv)), patch.object(hook.subprocess, 'Popen') as launch:
            hook.wake(self.root)
            self.assertEqual(Path(launch.call_args.args[0][0]), python)

    def test_scope_and_fallback(self):
        self.assertEqual(hook.handle(self.root, dict(self.request, prompt='你好')), {})
        self.assertIn('wiki_lookup.py', str(hook.handle(self.root, self.request)))
        with patch.object(hook, 'wake') as start:
            self.assertEqual(hook.handle(self.root, dict(self.request, hook_event_name='Stop')), {})
            start.assert_called_once()
        summary = wiki_lookup_eval.observations(self.root)
        self.assertEqual(summary['orders'], {'unknown': 1})
        self.assertEqual(summary['without_stop'], 0)

    def test_audit_timing_and_privacy(self):
        def event(kind, **kw):
            return {'type':'response_item', 'payload':dict(type=kind, **kw)}
        def read(name):
            return [event('function_call', name='exec_command', arguments=json.dumps({'cmd': 'cat ' + name}), call_id=name),
                    event('function_call_output', call_id=name, output='Process exited with code 0\nOutput:\nsensitive')]
        search = event('web_search_call', action={'type':'search', 'query':'Yamazaki 1967'})
        source = read('knowledge/sources/yamazaki-1967.md')
        trace = hook.audit(read('knowledge/index.md') + [search] + source)
        self.assertEqual(trace['order'], 'local-after-web')
        self.assertNotIn('sensitive', str(trace))
        self.assertNotIn('Yamazaki 1967', str(trace))
        erratum = event('web_search_call', action={'type':'search', 'query':'Yamazaki 1967 erratum'})
        trace = hook.audit(source + [erratum])
        self.assertEqual(trace['order'], 'local-first')
        self.assertIn('erratum', trace['purposes'])
        self.assertEqual(hook.audit([search])['order'], 'unknown')
        separate = hook.audit(read('knowledge/sources/earlier-project.md') + [search] + source)
        self.assertEqual(separate['order'], 'local-first')
        self.assertEqual(separate['targeted'][0]['order'], 'local-after-web')
