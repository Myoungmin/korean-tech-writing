"""Windows 사용자 계정 또는 프로젝트에 한국어 기술 문서 교정 지침과 훅을 설치한다."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile


SOURCE = Path(__file__).resolve().parent / 'hooks'
ASSETS = ('Check-KoreanTerms.py', 'korean-terms.json', 'korean-term-review.md', 'korean-term-cases.md',
          'explanation-review.md')
# 프로젝트 설정을 공유하거나 하위 폴더에서 편집해도 각 PC의 같은 검사기를 호출한다.
COMMAND = ('py -3 -I -c "from pathlib import Path; from runpy import run_path; '
           "run_path(str(Path.home() / '.korean-tech-writing' / 'Check-KoreanTerms.py'), "
           "run_name='__main__')\"")
BEGIN = '<!-- korean-tech-writing -->'
END = '<!-- /korean-tech-writing -->'
RULE = f"""{BEGIN}
## 한국어 기술 문서

한국어 기술 문서와 채팅 설명에는 `~/.korean-tech-writing/korean-term-review.md`의 기준을 적용한다.
용어를 고를 때는 같은 폴더의 `korean-terms.json`을 통째로 읽지 말고 해당 단어로 검색한다.
설명문을 검토할 때는 `explanation-review.md`를 읽는다.
{END}"""


def with_rule(path, original):
    text = original.decode('utf-8')
    newline = '\r\n' if '\r\n' in text else '\n'
    block = RULE.replace('\n', newline)
    if BEGIN in text or END in text:
        if text.count(BEGIN) != 1 or text.count(END) != 1 or text.index(END) < text.index(BEGIN):
            raise ValueError(f'{path}의 교정 지침 시작·종료 표시를 확인하세요.')
        start = text.index(BEGIN)
        stop = text.index(END) + len(END)
        text = text[:start] + block + text[stop:]
    else:
        if text.strip('\ufeff'):
            text += newline if text.endswith('\n') else newline * 2
        text += block + newline
    return text.encode('utf-8')


def with_hook(path, original):
    try:
        config = json.loads(original.decode('utf-8-sig')) if original else {}
        groups = config.setdefault('hooks', {}).setdefault('PostToolUse', [])
        group = {'matcher': 'Write|Edit|MultiEdit',
                 'hooks': [{'type': 'command', 'command': COMMAND, 'timeout': 10}]}
        if group in groups:
            return original
        groups.append(group)
    except (ValueError, AttributeError, TypeError) as error:
        raise ValueError(f'{path}의 훅 설정을 읽을 수 없습니다. {error}') from error
    return (json.dumps(config, ensure_ascii=False, indent=2) + '\n').encode('utf-8')


def write_file(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as temp:
        temp_path = Path(temp.name)
    try:
        temp_path.write_bytes(content)
        os.replace(temp_path, path)
    finally:
        temp_path.unlink(missing_ok=True)


def install(project):
    home = Path.home()
    if project is None:
        codex = Path(os.environ.get('CODEX_HOME') or home / '.codex').expanduser()
        claude = Path(os.environ.get('CLAUDE_CONFIG_DIR') or home / '.claude').expanduser()
        instructions_dir = codex
        scope = '현재 Windows 사용자 계정 전체'
    else:
        project = project.resolve()
        if not project.is_dir():
            raise ValueError(f'프로젝트 폴더를 찾을 수 없습니다. {project}')
        codex, claude = project / '.codex', project / '.claude'
        instructions_dir = project
        scope = f'프로젝트 {project}'
    subprocess.run([sys.executable, '-I', str(SOURCE / ASSETS[0]), '--selftest'], check=True)
    destination = home / '.korean-tech-writing'
    plan = {destination / name: (SOURCE / name).read_bytes() for name in ASSETS}
    instructions = instructions_dir / 'AGENTS.override.md'
    if not instructions.is_file() or not instructions.read_text(encoding='utf-8-sig').strip():
        instructions = instructions_dir / 'AGENTS.md'
    settings = {
        instructions: with_rule,
        claude / 'rules/korean-tech-writing.md': with_rule,
        codex / 'hooks.json': with_hook,
        claude / 'settings.json': with_hook,
    }
    for path, update in settings.items():
        target = path.resolve()
        if project is not None and not target.is_relative_to(project):
            raise ValueError(f'프로젝트 밖의 파일을 가리키는 링크입니다. {path}')
        original = target.read_bytes() if target.exists() else b''
        plan[target] = update(target, original)
    changed = 0
    for path, content in plan.items():
        if not path.exists() or path.read_bytes() != content:
            write_file(path, content)
            changed += 1
    print(f'교정 환경 설치 완료 · 변경한 파일 {changed}개\n적용 범위 {scope}\n교정 자료 {destination}')
    print('Codex에서 /hooks 또는 설정 > Hooks를 열어 용어 검사기를 승인하세요.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    scope = parser.add_mutually_exclusive_group(required=True)
    scope.add_argument('--global', action='store_true', dest='global_install', help='현재 사용자의 모든 프로젝트에 적용')
    scope.add_argument('project', type=Path, nargs='?', metavar='프로젝트', help='교정을 적용할 프로젝트 루트')
    try:
        install(parser.parse_args().project)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(f'설치 중단 · {error}')
