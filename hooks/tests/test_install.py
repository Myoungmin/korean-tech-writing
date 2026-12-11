import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


INSTALLER = Path(__file__).resolve().parents[2] / 'install.py'


@unittest.skipUnless(os.name == 'nt', 'Windows 설치 검사')
class InstallTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.profile = self.root / '테스트 사용자'
        self.project = self.root / '기술 문서'
        self.project.mkdir()
        self.env = dict(os.environ, USERPROFILE=str(self.profile), PYTHONIOENCODING='utf-8')

    def install(self, check=True):
        return subprocess.run([sys.executable, str(INSTALLER), str(self.project)],
                              env=self.env, capture_output=True, check=check)

    def test_clean_install(self):
        self.install()
        codex_rule = (self.project / 'AGENTS.md').read_text(encoding='utf-8')
        claude_rule = (self.project / '.claude/rules/korean-tech-writing.md').read_text(encoding='utf-8')
        self.assertIn('korean-terms.json', codex_rule)
        self.assertIn('korean-term-review.md', codex_rule)
        self.assertEqual(codex_rule, claude_rule)
        self.assertTrue((self.profile / '.korean-tech-writing/korean-term-review.md').is_file())

    def test_install_twice_and_edit_from_subdirectory(self):
        settings = self.project / '.claude/settings.json'
        settings.parent.mkdir()
        previous = {'hooks': {'SessionStart': [{'hooks': []}]}, 'language': 'korean'}
        settings.write_text(json.dumps(previous), encoding='utf-8')
        instructions = self.project / 'AGENTS.override.md'
        instructions.write_bytes(b'\xef\xbb\xbf# Project\r\n')
        self.install()
        self.assertTrue(instructions.read_bytes().startswith(b'\xef\xbb\xbf# Project\r\n'))
        self.assertFalse((self.project / 'AGENTS.md').exists())
        before = {p: p.read_bytes() for p in self.root.rglob('*') if p.is_file()}
        self.install()
        self.assertEqual(before, {p: p.read_bytes() for p in self.root.rglob('*') if p.is_file()})

        claude = json.loads(settings.read_bytes())
        self.assertEqual(previous['hooks']['SessionStart'], claude['hooks']['SessionStart'])
        self.assertEqual(previous['language'], claude['language'])
        codex = json.loads((self.project / '.codex/hooks.json').read_bytes())
        docs = self.project / 'docs'
        docs.mkdir()
        page = docs / '설명.md'
        for sentence, code in [('Jenkins 판 실패 가르기', 2), ('Jenkins 빌드 실패 원인 분석', 0)]:
            page.write_text(sentence, encoding='utf-8')
            for config, payload in [
                (claude, {'tool_name': 'Write', 'tool_input': {'file_path': str(page), 'content': sentence}}),
                (codex, {'tool_name': 'apply_patch', 'cwd': str(docs), 'tool_input': {
                    'command': f'*** Begin Patch\n*** Add File: 설명.md\n+{sentence}\n*** End Patch'}}),
            ]:
                hooks = config['hooks']['PostToolUse']
                self.assertEqual(len(hooks), 1)
                result = subprocess.run(hooks[0]['hooks'][0]['command'], shell=True, cwd=docs,
                                        env=self.env, input=json.dumps(payload).encode(), capture_output=True)
                self.assertEqual(result.returncode, code, result.stderr.decode('utf-8', 'replace'))

    def test_edit_existing_document_in_both_agents(self):
        self.install()
        page = self.project / '설명.md'
        old_line = '격자 칸마다 비용을 둔다.'
        clean = '빌드 실패 원인을 분석한다.'
        flagged = 'Jenkins 판 실패 가르기'
        for old, new, expected in [(clean, flagged, 2), (flagged, clean, 0)]:
            page.write_text(f'{old_line}\n{new}\n', encoding='utf-8')
            replacement = {'old_string': old, 'new_string': new}
            patch = f'*** Begin Patch\n*** Update File: 설명.md\n@@\n-{old}\n+{new}\n*** End Patch'
            cases = [
                ('.claude/settings.json', 'Edit', {'file_path': str(page), **replacement}),
                ('.claude/settings.json', 'MultiEdit', {'file_path': str(page), 'edits': [replacement]}),
                ('.codex/hooks.json', 'apply_patch', {'command': patch}),
            ]
            for settings, tool, tool_input in cases:
                with self.subTest(tool=tool, new=new):
                    config = json.loads((self.project / settings).read_bytes())
                    command = config['hooks']['PostToolUse'][0]['hooks'][0]['command']
                    payload = {'tool_name': tool, 'cwd': str(self.project), 'tool_input': tool_input}
                    result = subprocess.run(command, shell=True, cwd=self.project, env=self.env,
                                            input=json.dumps(payload).encode(), capture_output=True)
                    warning = result.stderr.decode('utf-8')
                    self.assertEqual(result.returncode, expected, warning)
                    if expected == 2:
                        self.assertIn('2행', warning)
                        self.assertNotIn('1행', warning)
                    else:
                        self.assertEqual(warning, '')

    def test_invalid_settings_leave_existing_files_intact(self):
        settings = self.project / '.codex/hooks.json'
        settings.parent.mkdir()
        settings.write_bytes(b'{')
        self.assertNotEqual(self.install(check=False).returncode, 0)
        self.assertEqual(settings.read_bytes(), b'{')
        self.assertFalse((self.project / 'AGENTS.md').exists())
        self.assertFalse(self.profile.exists())
