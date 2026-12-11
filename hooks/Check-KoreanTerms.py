"""한국어 기술 문서의 용어를 검사한다. CLI와 Claude Code·Codex의 PostToolUse 훅에서 사용한다."""
import json
import os
import re
import subprocess
import sys

DICT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'korean-terms.json')
EXTENSIONS = ('.md', '.markdown', '.mdx')
SKIP_DIRS = {'.git', 'node_modules', 'Library', 'Temp', 'Logs', 'obj', 'bin', '.venv', 'venv',
             'Packages', 'UserSettings', 'Builds', '__pycache__'}
LINE_OK = '<!-- terms-ok -->'
FILE_OFF = '<!-- terms-off -->'
MAX_REPORT = 15
FENCE = re.compile(r'^\s{0,3}(`{3,}|~{3,})')
MASKS = [re.compile(p) for p in (
    r'<!--.*?-->',
    r'``.+?``', r'`[^`]+`',
    r'「[^」]{0,80}」', r'『[^』]{0,80}』', r'“[^”]{0,80}”', r'"[^"]{0,80}"',
    # 영문 단어 안의 아포스트로피는 인용 부호로 세지 않는다.
    r'‘(?:[^‘’]|(?<=[A-Za-z0-9])’(?=[A-Za-z0-9]))*’',
    r"(?<![A-Za-z0-9])'(?:[^']|(?<=[A-Za-z0-9])'(?=[A-Za-z0-9]))+'(?![A-Za-z0-9])",
    r'\]\([^)]*\)',
    r'[A-Za-z][\w+.-]*://\S+',
)]
INLINE_CODE = re.compile(r'``.+?``|`[^`]+`')
FILE_OFF_CASES = [('<!-- terms-off -->\n원판', True), ('파일 전체는 `<!-- terms-off -->`로 끈다', False),
                  ('```\n<!-- terms-off -->\n```', False)]
GENERIC_OK = ['`원판`은 쓰지 않는다', '「칸」 대신 필드를 쓴다', '"처리기"라고 적었다',
              '원판 <!-- terms-ok -->', '[문서](https://example.com/칸)', '```\n격자 칸마다\n```',
              '클릭 이벤트 처리기를 등록한다', '오류 처리기에서 다시 던진다', '처리기마다 로그를 남긴다',
              'C 전처리기가 매크로를 푼다', '처리기간은 3일이다', '처리기준을 정한다']


def load_terms():
    with open(DICT_PATH, encoding='utf-8-sig') as f:
        terms = json.load(f)['terms']
    for t in terms:
        t['re'] = re.compile(t['pattern'])
        t['except_re'] = [re.compile(p) for p in t.get('except') or []]
    return terms


def code_mask(lines):
    """True for lines inside fenced code blocks (fence lines included)."""
    out, fence = [], ''
    for line in lines:
        m = FENCE.match(line)
        if m and (not fence or (m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence)
                                and not line.strip()[len(m.group(1)):])):
            fence = '' if fence else m.group(1)
            out.append(True)
            continue
        out.append(bool(fence))
    return out


def file_off(content):
    """True when <!-- terms-off --> stands outside code; a mention in code does not turn the check off."""
    lines = content.splitlines()
    return any(FILE_OFF in INLINE_CODE.sub('', line) for line, code in zip(lines, code_mask(lines)) if not code)


def scan_line(line, terms):
    if LINE_OK in line:
        return []
    masked = line
    for pat in MASKS:
        masked = pat.sub(lambda m: ' ' * len(m.group(0)), masked)
    hits = []
    for t in terms:
        for m in t['re'].finditer(masked):
            if line[m.start():m.end()] != m.group():
                continue  # 공백으로 가린 코드나 인용문 양쪽을 한 표현으로 묶지 않는다.
            if any(e.start() < m.end() and m.start() < e.end()
                   for x in t['except_re'] for e in x.finditer(masked)):
                continue
            hits.append((t, m.start(), m.end()))
    return hits


def scan(lines, terms, only=None, wanted=None):
    """(line_no, line, term, start, end) for prose lines; only = term names, wanted = line indexes."""
    found = []
    for i, (line, code) in enumerate(zip(lines, code_mask(lines))):
        if code or (wanted is not None and i not in wanted):
            continue
        for t, s, e in scan_line(line, terms):
            if only is None or t['term'] in only:
                found.append((i + 1, line, t, s, e))
    return found


def counts(text, terms):
    c = {}
    for _, _, t, _, _ in scan(text.splitlines(), terms):
        c[t['term']] = c.get(t['term'], 0) + 1
    return c


def changes(tool, inp, resp):
    """(old, new) text pairs of this call. Write without originalFile counts as all new."""
    if tool == 'Write':
        orig = resp.get('originalFile') if isinstance(resp, dict) else None
        return [(orig if isinstance(orig, str) else '', inp.get('content') or '')]
    if tool == 'Edit':
        return [(inp.get('old_string') or '', inp.get('new_string') or '')]
    if tool == 'MultiEdit':
        return [(e.get('old_string') or '', e.get('new_string') or '') for e in inp.get('edits') or []]
    return []


PATCH_FILE = re.compile(r'^\*\*\* (Add|Update|Delete) File: (.+?)\s*$')
PATCH_EXIT = re.compile(r'^Exit code: (\d+)')


def patch_changes(patch):
    """Codex apply_patch text -> [(path, tool, pairs)] for added and updated files.
    Add File counts as Write ('' -> content). Update File counts as Edit with one (removed, added)
    pair per run of consecutive -/+ lines, so each added run can be found in the file."""
    out, cur, old, new = [], None, [], []

    def end_run():
        if cur and cur[1] == 'Edit' and (old or new):
            cur[2].append(('\n'.join(old), '\n'.join(new)))
        old.clear()
        new.clear()

    for line in patch.splitlines():
        if line.startswith('*** '):
            end_run()
            m = PATCH_FILE.match(line)
            if m:
                tool = {'Add': 'Write', 'Update': 'Edit'}.get(m.group(1))
                cur = [m.group(2), tool, [('', '')] if tool == 'Write' else []] if tool else None
                if cur:
                    out.append(cur)
            elif line.startswith('*** Move to: ') and cur:
                cur[0] = line[len('*** Move to: '):].strip()
            continue
        if not cur:
            continue
        if cur[1] == 'Write':
            if line.startswith('+'):
                cur[2][0] = ('', cur[2][0][1] + line[1:] + '\n')
        elif line.startswith('-'):
            old.append(line[1:])
        elif line.startswith('+'):
            new.append(line[1:])
        else:   # context line or @@ hunk header ends a run
            end_run()
    end_run()
    return [tuple(x) for x in out]


def targets(payload):
    """[(path, tool, pairs)] of the files this call wrote."""
    tool = payload.get('tool_name') or ''
    inp = payload.get('tool_input') or {}
    resp = payload.get('tool_response')
    if tool == 'apply_patch':   # Codex
        m = PATCH_EXIT.match(resp) if isinstance(resp, str) else None
        if m and m.group(1) != '0':   # the patch was not applied
            return []
        cwd = payload.get('cwd') or os.getcwd()
        return [(os.path.join(cwd, p), t, pairs) for p, t, pairs in patch_changes(str(inp.get('command') or ''))]
    return [(inp.get('file_path') or '', tool, changes(tool, inp, resp))]


def check(path, tool, pairs, terms):
    """Hits this call introduced in one file: [] when none, or the file is not checked."""
    if not path.lower().endswith(EXTENSIONS) or not os.path.isfile(path):
        return []
    content = read_lines_text(path)
    if file_off(content):
        return []
    introduced = set()
    for old, new in pairs:
        before = counts(old, terms)
        introduced |= {k for k, v in counts(new, terms).items() if v > before.get(k, 0)}
    if not introduced:
        return []
    # Whole file only when the written text cannot be located (e.g. replaced again since).
    return scan(content.splitlines(), terms, introduced, touched(content, tool, pairs) or None)


def touched(content, tool, pairs):
    """Indexes of file lines this call wrote."""
    lines = content.splitlines()
    if tool == 'Write':
        old = {l.rstrip() for l in pairs[0][0].splitlines()}
        return {i for i, l in enumerate(lines) if l.rstrip() not in old}
    out = set()
    for _, new in pairs:
        start = 0
        while new:
            idx = content.find(new, start)
            if idx < 0:
                break
            first = content.count('\n', 0, idx)
            out.update(range(first, first + new.count('\n') + 1))
            start = idx + len(new)
    return out


ADVICE = ('앞뒤 문장에서 대상과 동작을 확인하고, 문서에서 쓰는 용어로 뜻을 풀어 쓴다. '
          '원문 인용이나 고유명사라 그대로 둬야 하면 `백틱`이나 「」로 감싸거나 그 줄 끝에 <!-- terms-ok -->를 붙인다.')


def message(path, found, advice=True):
    out = [f'[한국어 용어 검사] {path}: 검토할 표현 {len(found)}곳']
    for no, line, t, s, e in found[:MAX_REPORT]:
        snippet = line[max(0, s - 20):e + 20].strip()
        out.append(f'  {no}행 「{line[s:e]}」 → {" · ".join(t["suggest"])}   | …{snippet}…')
    if len(found) > MAX_REPORT:
        out.append(f'  … 외 {len(found) - MAX_REPORT}곳')
    if advice:
        out.append(ADVICE)
    return '\n'.join(out)


def md_files(root):
    """Markdown files under root. In a git work tree: tracked and untracked files git does not ignore."""
    try:
        out = subprocess.run(['git', '-C', root, 'ls-files', '-z', '--cached', '--others', '--exclude-standard',
                              '--', *(f'*{e}' for e in EXTENSIONS)],
                             capture_output=True, check=True).stdout
        files = {os.path.join(root, p) for p in out.decode('utf-8').split('\0') if p}
        return sorted(p for p in files if os.path.isfile(p))   # --cached also lists deleted files
    except (OSError, subprocess.CalledProcessError):            # not a git work tree, or no git
        pass
    files = []
    for d, dirs, names in os.walk(root):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        files += [os.path.join(d, n) for n in names if n.lower().endswith(EXTENSIONS)]
    return sorted(files)


def sweep(roots, terms):
    total = n_files = 0
    for root in roots:
        for path in md_files(root):
            content = read_lines_text(path)
            if file_off(content):
                continue
            found = scan(content.splitlines(), terms)
            if found:
                total += len(found)
                n_files += 1
                print(message(path, found, advice=False))
    if not total:
        print(f'통과: {" · ".join(roots)}에 걸린 표현 없음')
        return 0
    print(f'합계 파일 {n_files}개, {total}곳. 고치는 기준은 {DICT_PATH}의 _comment를 따른다.')
    return 2


def emit(text):
    sys.stderr.buffer.write((text + '\n').encode('utf-8'))
    sys.stderr.flush()


def selftest(terms):
    errors, n = [], 0
    for t in terms:
        for s in t['examples'].get('hit', []):
            n += 1
            if not any(h[2] is t for h in scan(s.splitlines(), terms)):
                errors.append(f'놓침   {t["term"]}: {s}')
        for s in t['examples'].get('ok', []):
            n += 1
            if any(h[2] is t for h in scan(s.splitlines(), terms)):
                errors.append(f'오탐   {t["term"]}: {s}')
    for s in GENERIC_OK:
        n += 1
        if scan(s.splitlines(), terms):
            errors.append(f'오탐   (공통): {s!r}')
    for s, want in FILE_OFF_CASES:
        n += 1
        if file_off(s) != want:
            errors.append(f'terms-off {"인정해야" if want else "무시해야"} 함: {s!r}')
    print(f'selftest: 항목 {len(terms)}개, 예문 {n}개, 실패 {len(errors)}개')
    for e in errors:
        print('  ' + e)
    return 1 if errors else 0


def read_lines_text(path):
    with open(path, encoding='utf-8-sig', errors='replace') as f:
        return f.read()


def main(argv):
    sys.stdout.reconfigure(encoding='utf-8')
    terms = load_terms()
    if '--selftest' in argv:
        return selftest(terms)
    if '--dir' in argv:
        roots = argv[argv.index('--dir') + 1:]
        if not roots:
            print('--dir 뒤에 폴더를 하나 이상 준다')
            return 1
        return sweep(roots, terms)
    if '--text' in argv or '--file' in argv:   # manual check: everything, all terms
        if '--text' in argv:
            path, content = '<text>', argv[argv.index('--text') + 1]
        else:
            path = argv[argv.index('--file') + 1]
            content = read_lines_text(path)
        found = scan(content.splitlines(), terms)
        if not found:
            print('통과: 걸린 표현 없음')
            return 0
        emit(message(path, found))
        return 2

    payload = json.loads(sys.stdin.buffer.read().decode('utf-8-sig') or '{}')
    reports = [message(path, found, advice=False) for path, tool, pairs in targets(payload)
               for found in [check(path, tool, pairs, terms)] if found]
    if not reports:
        return 0
    emit('\n'.join(reports + [ADVICE]))
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
