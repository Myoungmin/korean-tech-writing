# 한국어 기술 문서 교정

README, API 설명, 개발 가이드, 장애 분석에서 용어와 문장을 다듬을 때 쓰는 교정 기준과 검사기입니다. [교정 기준](hooks/korean-term-review.md)에는 용어와 문장을 고를 때 확인할 내용이, [교정 사례](hooks/korean-term-cases.md)에는 실제 공개 문서의 수정 전후 문장과 출처가 있습니다. [용어 사전](hooks/korean-terms.json)에는 문맥별 권장 표현과 예외가 있습니다.

예를 들어 「칸」이 스프레드시트의 셀을 뜻하면 ‘셀’, 설정의 입력 필드를 뜻하면 ‘필드’가 더 정확합니다. 「두 칸 이동한다」처럼 수를 세는 문장에서는 그대로 씁니다.

이 도구는 기술 문서를 쓰면서 프로젝트 용어를 일관되게 쓰고, 코드나 명령 출력에 맞게 설명할 때 사용합니다. 완성한 글에서 상투어나 반복되는 문장 구조를 다듬고 싶을 때는 [im-not-ai](https://github.com/epoko77-ai/im-not-ai)를 사용할 수 있습니다.

## 교정 기준을 고칠 때

문서나 채팅에서 실제로 고쳐 쓴 문장을 기준으로 삼습니다. 수정에 코드나 출력 예제가 필요했다면, 다음에 무엇을 확인할지 교정 사례로 남깁니다. 예를 들어 파드를 만든 뒤 얼마나 지났는지와 컨테이너가 몇 번 재시작됐는지는 서로 다른 열에서 확인합니다. [명령 출력 교정 예시](hooks/korean-term-cases.md#명령-출력을-설명할-때)

같은 실수를 반복했고 그대로 써야 하는 용례와 구별할 수 있다면 편집 훅에 경고를 추가합니다. 교정할 문장과 그대로 둘 문장을 함께 검사하세요.

| 고칠 내용 | 원본 |
| --- | --- |
| 기술 문맥에서 자동으로 찾을 수 있는 용어, 예외, 검사 예문 | [용어 사전](hooks/korean-terms.json) |
| 문맥을 살펴야 고를 수 있는 용어와 문장의 판단 기준 | [기술 문서 교정 기준](hooks/korean-term-review.md) |
| 공개 문서에서 실제로 고친 문장과 출처 | [기술 문서 교정 사례](hooks/korean-term-cases.md) |
| 설명을 듣는 사람이 이해하기 어려운 문장, 주어·동사·번역투 | [설명문 교정 기준](hooks/explanation-review.md) |

원본 수정과 공개는 개인 PC에서 진행합니다. 회사에서는 공개 문서나 내려받은 파일을 참고할 수 있습니다.

## Windows에서 한 번에 설치하기

Python 3.9 이상과 Windows Python 실행기(`py -3`)가 필요합니다. 공개 저장소의 **Code → Download ZIP**으로 받아 압축을 풀거나 Git으로 복제하세요. 압축을 푼 폴더에서 PowerShell을 열고 적용 범위를 선택하세요.

**현재 사용자의 모든 프로젝트에 적용하려면** 아래 명령을 한 번 실행하세요.

```powershell
py -3 .\install.py --global
```

**한 프로젝트에만 적용하려면** 해당 프로젝트의 루트 경로를 지정하세요.

```powershell
py -3 .\install.py "D:\work\my-project"
```

두 명령 모두 사전 예문을 검사하고 Claude Code와 Codex를 함께 설정합니다. 두 도구는 사용자 홈의 `.korean-tech-writing` 폴더에 설치된 검사기, 사전, 교정 기준, 교정 사례를 공유합니다.

| 용도 | 전역 설치 기본 경로 | 프로젝트 설치 경로 |
| --- | --- | --- |
| Codex 교정 지침 | `~/.codex/AGENTS.md` | `AGENTS.md` |
| Codex 편집 훅 | `~/.codex/hooks.json` | `.codex/hooks.json` |
| Claude Code 교정 지침 | `~/.claude/rules/korean-tech-writing.md` | `.claude/rules/korean-tech-writing.md` |
| Claude Code 편집 훅 | `~/.claude/settings.json` | `.claude/settings.json` |

전역 설치는 `CODEX_HOME`과 `CLAUDE_CONFIG_DIR`에 지정된 설정 폴더를 따릅니다. Codex 지침 폴더에 내용이 있는 `AGENTS.override.md`가 있으면 그 파일에 추가합니다. 전역 설정 파일이 심볼릭 링크이면 링크가 가리키는 원본에 교정 항목을 추가합니다.

프로젝트 설치를 먼저 했다면 전역 설치 후 그 프로젝트에서 같은 훅이 두 번 실행될 수 있습니다. 이때는 위 표의 프로젝트 편집 훅 설정 두 곳에서 `Check-KoreanTerms.py`를 실행하는 항목만 제거하세요.

설치 후 해당 프로젝트에서 새 세션을 여세요.

- **Claude Code**에서 `/hooks`를 열고 `PostToolUse` 목록에 `Check-KoreanTerms.py`를 실행하는 훅이 있는지 확인할 수 있습니다. [Claude Code 훅 문서](https://code.claude.com/docs/en/hooks)
- **Codex**에서는 신뢰하는 프로젝트에서 처음 한 번 `/hooks` 또는 설정 → Hooks를 열고 같은 용어 검사 명령을 승인하세요. [Codex 훅 문서](https://developers.openai.com/codex/hooks)

같은 설치 명령으로 재설치하거나 새로 받은 버전으로 업데이트할 수 있습니다. 설치가 끝나면 다운로드 폴더를 지워도 됩니다.

## 동작 확인

PowerShell에서 아래 두 줄을 각각 실행하세요. 첫 문장은 경고와 종료 코드 2, 고친 문장은 종료 코드 0이 나옵니다.

```powershell
py -3 "$env:USERPROFILE\.korean-tech-writing\Check-KoreanTerms.py" --text "Jenkins 판 실패 가르기"
py -3 "$env:USERPROFILE\.korean-tech-writing\Check-KoreanTerms.py" --text "Jenkins 빌드 실패 원인 분석"
```

에이전트의 편집 훅은 `.md`, `.markdown`, `.mdx`에서 이번 편집에 추가된 표현을 검사합니다. 셸이나 편집기로 직접 쓴 문서는 `--file README.md` 또는 `--dir docs`로 검사할 수 있습니다. 일반 글도 함께 두는 프로젝트에서는 해당 파일 본문에 `<!-- terms-off -->`를 넣으면 편집 훅과 폴더 검사에서 제외됩니다.

## im-not-ai와 어휘·이중 피동 검출 비교

두 저장소를 내려받은 뒤 이 저장소에서 실행합니다. 마지막 인자는 로컬에 있는 im-not-ai 폴더입니다.

```powershell
py -3 .\hooks\tests\compare_wording.py D:\im-not-ai
```

교정할 문장과 그대로 둘 문장을 한 쌍으로 검사합니다. 어휘 비교에서는 이 검사기의 경고와 im-not-ai의 보고서용 어휘 힌트가 지정한 표현의 위치와 겹치는지 확인합니다. 정상 문장에서는 후보가 하나라도 나온 문장 수를 셉니다.

이중 피동은 별도 예문으로 비교합니다. im-not-ai의 이중 피동 지표는 후보 개수를 반환하므로 교정할 문장에 이중 피동을 한 곳씩만 넣었습니다. 인용문이나 정상적인 피동형까지 세는지도 확인합니다. 두 비교 모두 모델이 윤문하기 전의 검사 결과입니다.

실행할 때마다 문장별 결과를 임시 폴더의 TSV 파일에 저장하고 경로를 출력합니다. [비교 예문](hooks/tests/compare_wording.py)에는 두 도구가 다루는 범위를 확인하려고 「실행 가능한 통찰」처럼 일반 산문에 쓰이는 표현도 남겨 두었습니다. 훅을 수정한 뒤에는 같은 예문으로 검출 위치와 정상 문장에 새로 뜬 경고를 확인하세요.
