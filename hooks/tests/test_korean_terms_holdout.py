import json
import runpy
import unittest
from pathlib import Path


HOOK_PATH = Path(__file__).resolve().parents[1] / 'Check-KoreanTerms.py'

# 공식 용례를 참고해 새로 작성한 문장입니다. 각 문장을 사전 전체로 검사합니다.
CASES = {
    # https://learn.microsoft.com/ko-kr/vcpkg/troubleshoot/build-failures
    '빌드 실패': {
        '교정': (
            'Jenkins 판은 NuGet 피드 인증이 만료되어 복원 단계에서 중단됐습니다.',
            '릴리스 빌드가 참조하는 의존성 꾸러미의 버전을 확인합니다.',
            '빌드 오류 가르기는 실패한 작업이 처음 출력한 오류에서 시작합니다.',
            '컴파일 단계가 남긴 첫 번째 오류를 갈무리해 이슈에 첨부합니다.',
        ),
        '통과': (
            '빌드 로그에서 처음 실패한 작업의 이름과 종료 코드를 확인합니다.',
            '상세 로그를 남기도록 설정하고 동일한 빌드 명령을 다시 실행합니다.',
            '설치 프로그램의 배포판을 바꾼 뒤부터 서명 단계에서 오류가 발생했습니다.',
            '판독 오류가 계속되면 장치에서 꺼낸 원판을 검사합니다.',
        ),
    },
    # https://docs.unity3d.com/kr/current/Manual/event-functions.html
    # https://docs.unity3d.com/kr/2023.2/Manual/UIE-Events-Handling.html
    # https://github.com/mdn/translated-content/pull/28396/files
    '코드 변경': {
        '교정': (
            '텍스트 입력 이벤트에 등록한 되부름 함수가 편집을 취소할 때도 실행됐습니다.',
            '재시도 횟수 칸이 비어 있으면 직렬화 코드에서 기본값을 사용합니다.',
            '버튼의 이벤트 처리기가 반환되기 전에 포커스 상태를 갱신합니다.',
            '곱셈 기호 왼쪽의 연산자가 정수일 때 해당 값을 그대로 반환하도록 바꿨습니다.',
        ),
        '통과': (
            '`OnEnable` 이벤트 함수에서 변경 콜백을 등록합니다.',
            '구성 파일에 필드를 추가하고 기존 파일을 읽을 때는 기본값을 적용합니다.',
            '분기 조건을 바꿔 캐시가 비어 있을 때만 조회합니다.',
            '곱셈 연산자 양쪽의 피연산자가 모두 정수일 때만 이 분기로 진입합니다.',
        ),
    },
    # https://docs.github.com/ko/pull-requests/reference/managing-and-standardizing-pull-requests
    # https://kubernetes.io/ko/docs/contribute/localization_ko_best_practice/
    '도구 절차': {
        '교정': (
            '작업 갈래 이름을 정한 뒤 `git switch -c`를 실행합니다.',
            '원격 저장소로 밀어 넣은 뒤 GitHub에서 변경 내역을 확인합니다.',
            '출력 본보기 코드에서 서버 주소를 자신의 환경에 맞게 변경합니다.',
            '명령줄 도구 설치 길잡이를 열고 운영 체제에 맞는 패키지를 선택합니다.',
        ),
        '통과': (
            '끌어오기 요청에서 파일별 diff를 열고 검토할 코드에 댓글을 남깁니다.',
            '보호된 분기에는 필수 검사를 통과한 변경만 병합합니다.',
            '`kubectl` 출력에서 이미지 태그와 컨테이너 이름을 확인합니다.',
            '점검을 끝내면 보조 배터리를 보관함 오른쪽 칸에 넣습니다.',
        ),
    },
    # https://github.com/vuejs-translations/docs-ko/blob/67d4ee79f666f0393cd82eb53883600c3177821e/src/guide/essentials/reactivity-fundamentals.md#L201
    '기능 설명': {
        '교정': (
            '값을 읽을 때 getter를 거치면 라이브러리가 접근 시점을 추적할 수 있게 해줍니다.',
            '클라이언트가 응답 데이터에 대한 검증을 수행한 뒤 목록을 갱신합니다.',
            '렌더링 비용이라는 렌즈로 보면 두 구현의 차이가 드러납니다.',
        ),
        '통과': (
            'getter를 사용하면 라이브러리가 값에 접근한 시점을 추적할 수 있습니다.',
            '입력값을 검증해야 하는지 여부는 호출자가 정합니다.',
            '프로젝터 렌즈로 본 이미지에서 가장 밝은 영역을 찾습니다.',
            '부하 테스트에서 목표 처리량을 달성했습니다.',
            '백업에 실패할 수 있으므로 복구 절차를 미리 시험하기를 권장합니다.',
        ),
    },
}

# 최초 검토 판정은 위에 보존합니다. 아래 문장은 문맥에 따라 교정 여부가 달라집니다.
# Windows Forms는 버튼 콜백을 이벤트 처리기라고 부릅니다.
# https://learn.microsoft.com/ko-kr/dotnet/desktop/winforms/controls/how-to-add-an-event-handler
REVIEW_ONLY = {
    '버튼의 이벤트 처리기가 반환되기 전에 포커스 상태를 갱신합니다.',
    '곱셈 기호 왼쪽의 연산자가 정수일 때 해당 값을 그대로 반환하도록 바꿨습니다.',
}


class KoreanTermsHoldoutTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        hook = runpy.run_path(str(HOOK_PATH))
        cls.scan = staticmethod(hook['scan'])
        cls.terms = hook['load_terms']()

    def test_documentation_examples(self):
        for topic, expectations in CASES.items():
            for expectation, sentences in expectations.items():
                for sentence in sentences:
                    with self.subTest(topic=topic, expectation=expectation, sentence=sentence):
                        hits = self.scan([sentence], self.terms)
                        found = [line[start:end] for _, line, _, start, end in hits]
                        should_report = expectation == '교정' and sentence not in REVIEW_ONLY
                        self.assertEqual(bool(found), should_report, found)

    def test_additional_examples(self):
        path = Path(__file__).with_name('korean-terms-holdout.json')
        with path.open(encoding='utf-8') as f:
            cases = json.load(f)
        for case in cases:
            with self.subTest(case=case['id'], sentence=case['text']):
                hits = self.scan([case['text']], self.terms)
                found = [line[start:end] for _, line, _, start, end in hits]
                should_report = case['flag'] and 'review_only' not in case
                self.assertEqual(bool(found), should_report, found)

    def test_protected_spans_separate_phrases(self):
        for protected in ('`SHA-256`', '「선택적」'):
            with self.subTest(protected=protected):
                line = f'무결성에 대한 {protected} 검사를 수행한다. 가장 최적의 방식을 고른다.'
                hits = self.scan([line], self.terms)
                self.assertEqual([line[start:end] for _, _, _, start, end in hits], ['가장 최적의'])

    def test_single_quotes_leave_surrounding_prose_visible(self):
        for line in ("‘원판’을 출력한 뒤 원판을 저장한다.", "'원판'을 출력한 뒤 원판을 저장한다.",
                     "로그에 'don't 원판'을 출력하고 원판을 저장한다.",
                     "로그에 ‘don’t 원판’을 출력하고 원판을 저장한다.", "don't 원판 can't"):
            with self.subTest(line=line):
                hits = self.scan([line], self.terms)
                expected = line.rindex('원판')
                self.assertEqual([(start, end) for _, _, _, start, end in hits],
                                 [(expected, expected + len('원판'))])

    def test_comparison_scores_only_the_marked_occurrence(self):
        score = runpy.run_path(str(Path(__file__).with_name('compare_wording.py')))['span_result']
        sentence = '파일이 복제되어짐과 동시에 권한이 부여되어짐과 같은 사건을 기록한다.'
        target = '부여되어짐'
        occurrence = '되어짐과'
        first = sentence.index(occurrence)
        last = sentence.rindex(occurrence)
        self.assertFalse(score(sentence, target, [(first, first + len(occurrence))])[0])
        self.assertTrue(score(sentence, target, [(last, last + len(occurrence))])[0])


if __name__ == '__main__':
    unittest.main()
