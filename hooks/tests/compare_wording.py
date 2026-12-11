"""같은 기술 문장으로 용어 검사기의 경고와 im-not-ai의 어휘 힌트·이중 피동 지표를 비교한다."""
import argparse
import csv
from pathlib import Path
import runpy
from tempfile import NamedTemporaryFile


# (찾을 표현, 교정할 문장, 그대로 둘 문장). 한 문장에는 평가할 표현이 하나씩 있다.
# 정상 문장에는 교정한 문장뿐 아니라 같은 낱말을 실제 기술 용어로 쓰는 경우도 넣는다.
CASES = [
    ('되부름', '파일을 닫으면 등록된 되부름 함수가 실행됩니다.',
     '파일을 닫으면 등록된 콜백 함수가 실행됩니다.'),
    ('꾸러미', '배포 전에 패키지 관리자가 의존성 꾸러미를 내려받습니다.',
     '패키지 관리자가 내려받은 파일의 해시를 확인합니다.'),
    ('릴리스 범위를 잠급니다', '후보 버전을 만들기 전에 릴리스 범위를 잠급니다.',
     '수식을 수정할 수 없도록 셀 범위를 잠급니다.'),
    ('성공을 달성', '새 스크립트로 첫 무중단 배포 성공을 달성했습니다.',
     '부하 시험에서 목표 처리량을 달성했습니다.'),
    ('강력한 이해', '스케줄러를 수정하려면 우선순위에 대한 강력한 이해가 필요합니다.',
     '패키지 유지보수자 사이에 이해관계가 얽혀 있습니다.'),
    ('성능이라는 렌즈로', '두 직렬화 형식을 성능이라는 렌즈로 비교했습니다.',
     '카메라가 광각 렌즈로 촬영한 이미지를 입력으로 받습니다.'),
    ('가장 최적의', '배치 크기를 바꿔 가장 최적의 설정을 찾았습니다.',
     '이 칩에 가장 최적화된 구현을 선택합니다.'),
    ('배포하는 데 있어서', '앱을 배포하는 데 있어서 서명 키가 필요합니다.',
     '앱을 배포하는 데 3분이 걸렸습니다.'),
    ('오류 처리에 있어서', '오류 처리에 있어서 재시도 횟수는 호출자가 정합니다.',
     '오류 기록이 다른 디렉터리에 있어서 파일을 다시 열었습니다.'),
    ('메모리 할당에 있어서', '메모리 할당에 있어서 페이지 크기는 운영체제가 정합니다.',
     '페이지 크기를 변경하는 옵션이 고급 메뉴에 있어서 찾기 어렵습니다.'),
    ('이해를 구축', '이 예제를 실행하면 참조 수명에 대한 이해를 구축할 수 있습니다.',
     '이 예제를 실행하면 참조 수명이 언제 끝나는지 확인할 수 있습니다.'),
    ('이해를 구축', '실습에서 요청이 분배되는 방식에 대한 이해를 구축합니다.',
     '실습에서 요청을 분배할 테스트 환경을 구축합니다.'),
    ('실행 가능한 통찰', '진단 뷰는 느린 쿼리에 대해 실행 가능한 통찰을 제공합니다.',
     '진단 뷰에서 쿼리별 실행 시간과 읽은 행 수를 확인합니다.'),
    ('실행 가능한 통찰', '보고서는 장애 복구에 쓸 실행 가능한 통찰을 제시합니다.',
     '보고서의 명령 목록에는 현재 계정으로 실행 가능한 작업만 표시합니다.'),
    ('고민을 진행', '압축 형식을 선택하기 전에 호환성에 대한 고민을 진행했습니다.',
     '번역 테스트는 ‘고민을 진행했습니다’라는 문자열을 원문 그대로 비교합니다.'),
    ('지금 참인 문서', '설치 안내서에는 지금 참인 문서만 연결합니다.',
     "오류 메시지 '지금 참인 문서'가 출력되는지 확인합니다."),
    ('버그를 닫', '패치가 빈 설정 파일을 읽을 때 발생하던 버그를 닫았습니다.',
     '중복 신고를 정리하면서 이슈 추적기에서 해당 버그를 닫았습니다.'),
    ('지연 시간이 흔들렸습니다', '부하 시험에서 지연 시간이 흔들렸습니다(최소 8ms, 최대 25ms).',
     '흔들림 보정 옵션을 켠 뒤 센서의 소비 전력을 측정했습니다.'),
]


# 이중 피동 지표는 문장 안의 후보 수를 반환한다. 각 교정 문장에는 이중 피동이 한 곳만 있다.
PASSIVE_CASES = [
    ('설정되어진다', '시간대는 설치할 때 설정되어진다.',
     '시간대는 설치할 때 설정된다.'),
    ('분석되어지고', '수집한 오류 기록은 지역별로 분석되어지고 있습니다.',
     '지역별로 분석된 기록을 다시 읽습니다.'),
    ('차단되어질', '이 경로로 들어온 요청은 차단되어질 수 있다.',
     '요청이 차단될 수 있는 조건을 확인한다.'),
    ('부여되어짐', '임시 권한이 부여되어짐과 동시에 타이머가 시작된다.',
     '신청이 받아들여진 뒤에 임시 권한이 생긴다.'),
    ('닫혀졌습니다', '유휴 연결이 예정보다 일찍 닫혀졌습니다.',
     '기존 연결이 이미 닫혔는지 확인합니다.'),
    ('쓰여질', '재시도하면 같은 행이 두 번 쓰여질 수 있습니다.',
     '재시도하면 같은 행이 두 번 쓰일 수 있습니다.'),
    ('보여집니다', '인쇄 미리 보기에서 쪽 번호가 보여집니다.',
     '화면에 보이는 값과 인쇄된 값을 비교합니다.'),
    ('열려지는', '탭이 열려지는 순서를 사용자 설정에 저장한다.',
     '번역 테스트에서는 「탭이 열려진다」라는 원문을 보존한다.'),
]


def span_result(sentence, target, spans):
    evidence = ' / '.join(sentence[start:end] for start, end in spans)
    if not target:
        return bool(spans), evidence
    start = sentence.index(target)
    end = start + len(target)
    return any(left < end and start < right for left, right in spans), evidence


def compare(name, cases, check, report):
    detected = flagged = 0
    for target, original, control in cases:
        if original.count(target) != 1:
            raise ValueError(f'교정 대상이 문장에 한 번만 나와야 합니다. {target!r}, {original!r}')
        matched, evidence = check(original, target)
        detected += matched
        report.writerow([name, '교정', original, target, '찾음' if matched else '놓침', evidence])
        has_candidate, evidence = check(control, '')
        flagged += has_candidate
        report.writerow([name, '유지', control, '', '후보 있음' if has_candidate else '통과', evidence])
    print(f'{name} | 교정 대상 검출 {detected}/{len(cases)} | 정상 문장에 후보 표시 {flagged}/{len(cases)}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('reference', type=Path, help='im-not-ai 저장소 경로')
    args = parser.parse_args()
    hook = runpy.run_path(str(Path(__file__).resolve().parents[1] / 'Check-KoreanTerms.py'))
    terms = hook['load_terms']()
    lexical = runpy.run_path(str(args.reference / 'scripts' / 'lexical_layer.py'))
    entries = {entry['id']: entry for entry in lexical['load_lexicon']()['entries']}
    metrics = runpy.run_path(str(args.reference / 'skills' / 'humanize-korean' / 'references' / 'metrics_v2.py'))

    def warnings(sentence, target):
        spans = [(start, end) for _, _, _, start, end in hook['scan']([sentence], terms)]
        return span_result(sentence, target, spans)

    def hints(sentence, target):
        quotes = lexical['quote_spans'](sentence)
        spans = []
        for hint in lexical['find_hits'](sentence, genre='report'):
            # 힌트에는 예시 문자열만 있다. 같은 낱말이 두 번 나와도 실제로 표시한 위치를 센다.
            matches = lexical['_matches'](entries[hint['id']], sentence, detect=True)
            spans.extend(m.span() for m in lexical['_outside_quotes'](matches, quotes))
        return span_result(sentence, target, spans)

    def passive_counts(sentence, _target):
        count = metrics['double_passive_count'](sentence)
        return bool(count), f'이중 피동 후보 {count}곳' if count else ''

    with NamedTemporaryFile(mode='w', encoding='utf-8-sig', newline='', suffix='.tsv',
                            prefix='wording-', delete=False) as out:
        report = csv.writer(out, delimiter='\t')
        report.writerow(['검사기', '판정', '입력', '찾을 표현', '결과', '실제 후보'])
        compare('korean-tech-writing 어휘', CASES, warnings, report)
        compare('im-not-ai 어휘', CASES, hints, report)
        compare('korean-tech-writing 이중 피동', PASSIVE_CASES, warnings, report)
        compare('im-not-ai 이중 피동', PASSIVE_CASES, passive_counts, report)
    print(f'문장별 결과 {out.name}')


if __name__ == '__main__':
    main()
