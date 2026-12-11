# 한국어 기술 설명문 교정

## 처음 읽는 사람으로 다시 읽기

첫 문단과 각 절의 첫 두세 문장을 코드를 처음 보는 사람의 입장에서 읽는다. 다음 네 가지를 확인한다.

1. **주어.** 누가 하는지(서버 · 클라이언트 · 파서 · 화면 · 사용자)가 문장에 있다. 주어 자리에 변경이나 지시어가 오면 고친다.
   예: 「이번 변경으로 새 형식을 읽는다」 → 「이제 파서는 새 형식을 읽는다」.
2. **동사.** 무엇을 하는지 구체적이다. 「모은다」 · 「처리한다」 · 「다룬다」 · 「반영한다」 가 무엇을 하는지 가리면 실제 동작으로 바꾼다.
   예: 「설정별로 모은다」 → 「읽기 설정과 쓰기 설정을 따로 저장한다」.
3. **용어.** 처음 나온 클래스 · 필드 · 약어 · 메시지 이름을 그 자리에서 풀었다. 앞 절에서 푼 말은 다시 풀지 않는다.
4. **한 문장 한 사실.** 쉼표로 사실 둘을 이었으면 끊는다.

## 어색한 표현을 고칠 때

왼쪽 표현이 설명을 이해하는 데 걸림돌이 되면 오른쪽 예시를 참고해 고친다. 일반 문장에서도 자연스럽게 쓸 수 있는 표현이므로 앞뒤 문맥을 읽고 판단한다.

- 걸린 표현만 바꿔 끼우지 않는다. 그 문장이 말하려는 사실을 바로 쓴다. 고쳐도 어색하면 문단을 결론부터 다시 쓴다.
- 고친 뒤 이름 · 값 · 줄번호 · 링크가 빠지거나 바뀌지 않았는지 본다. 대조 · 되풀이 문장 · 줄표는 고쳐 쓰는 중에 다시 생기기 쉬우니 한 번 더 본다.
- 코드 · 로그 · 커밋 메시지 · 이슈를 원문 그대로 인용한 곳은 고치지 않는다.

### 번역투

| 걸리는 쓰임 | 고치는 방향 |
|---|---|
| 주어 없는 문장 머리 「이번 변경으로」 · 「이를 통해」 · 「이로 인해」 · 「이에 따라」 | 주어를 밝혀 쓴다: 「이제 파서는」 · 「그래서 서버는」 |
| 「~를 통해 ~한다」 (수단) | 「~로 ~한다」 · 「~해서 ~한다」 |
| 「~에 의해 ~된다」 · 「~되어진다」 (수동) | 능동: 「A 가 B 를 ~한다」 |
| 「~를 가진다」 · 「~를 갖는다」 (has) | 「~가 있다」 |
| 「~하는 것이 가능하다」 · 「~할 수 있게 된다」 (can) | 「~할 수 있다」 · 「~한다」 |
| 「~하게 된다」 · 「~것이다」 · 「~라고 할 수 있다」 맺음 | 「~한다」 · 「~다」 로 끝낸다 |
| 「~에 대한 처리 · 검사 · 확인을 수행한다 · 진행한다」 | 동사 하나: 「~를 검사한다」 |
| 「~의 ~의 ~」 명사 사슬 | 동사를 살려 풀어 쓴다 |
| 「한 벌」 · 「짝」 같은 일상어, 비유 | 「하나」 · 「축마다 하나」 처럼 사실 그대로 |
| 문장마다 붙는 「즉」 · 「다만」 · 「이때」 | 뜻이 없으면 지운다 |

### 내용 없이 반복하거나 강조하는 표현

사실은 더하지 않고 중요해 보이게만 만드는 문장이다. 문장마다 앞에 없던 사실을 하나 더하는지 본다.

| 걸리는 쓰임 | 고치는 방향 |
|---|---|
| 아무도 하지 않은 말을 부정하는 대조 「단순히 ~가 아니라 ~다」 · 「~하는 게 아니라 ~한다」 · 「~일 뿐 아니라」 | 뒤쪽 사실만 쓴다. 읽는 사람이 실제로 그렇게 오해할 만하거나, 전 · 후처럼 양쪽 다 사실일 때만 남긴다 |
| 내용 앞의 예고 · 강조 「먼저 ~부터 살펴보겠습니다」 · 「여기서 중요한 점은」 · 「핵심은 ~다」 · 「본질적으로」 · 「까다로운 부분은」 | 지우고 내용을 바로 쓴다. 「부분」 은 무엇인지 이름을 댄다 |
| 앞 문장 · 제목을 되풀이하는 문장 「이것이 이번 변경의 핵심이다」 · 「정리하면 ~」, 묶음 제목을 다시 말하는 첫 문장 | 지운다. 새 사실(사용자가 보는 결과 같은)이 있으면 그것만 남긴다 |
| 아무도 내지 않은 반론 · 대안 「~라고 생각할 수 있지만」 · 「~하면 될 것 같지만」 | 지운다. 코드 주석 · PR · 이슈에 실제로 나온 대안이면 출처 링크와 함께 쓴다 |
| 부풀린 효과 「중요한 역할을 한다」 · 「~를 보장한다」 · 「안정성을 높인다」 · 「효율적으로」 · 「원활하게」 · 「적절히」 | 그 줄이 실제로 하는 일과, 그래서 막히거나 줄어드는 것을 쓴다. 쓸 수 없으면 지운다 |
| 관계를 흐리는 말 「~와 관련된」 · 「~와 연관된」 · 「~와 연결된」 | 관계를 동사로 쓴다: 「~를 호출한다」 · 「~에서 읽는다」 · 「~에 저장한다」 |
| 「~의 역할을 한다」 · 「~로서 동작한다」 (이다) | 「~다」 |
| 셋씩 맞춘 나열 「안정성 · 성능 · 가독성을 높인다」 | 코드로 확인한 효과만 쓴다. 하나면 하나 |
| 본문 안의 짐작 「~로 보인다」 · 「~인 것 같다」 · 「아마」 · 「일반적으로 ~한다」 | 코드로 확인했으면 단정하고 링크를 단다. 확인할 수 없으면 무엇이 추론인지 밝힌다 |
| 글 자체를 설명하는 문장 「이 절에서는 ~를 살펴본다」 · 「아래 표는 ~를 비교한다」 · 「확인한 것만 적었다」 | 지우고 내용을 쓴다. 배경의 출처를 확인할 수 없었다는 설명은 남긴다 |
| 대화 꾸밈 「좋은 질문입니다」 · 「도움이 되었으면 합니다」 · 「더 궁금한 점이 있으면 말씀해 주세요」 | 지운다. 다음에 볼 코드가 있으면 마지막 줄에 적는다 |
| 절을 잇는 줄표(—, --) | 문장을 끊거나 쉼표 · 괄호를 쓴다. 코드 · 경로 안은 그대로 둔다 |
| 문장마다 붙는 굵은 글씨와 이모지 | `step-explain` 형식에서는 묶음 제목, **전**·**후** 표지, 추론의 첫 줄에만 굵은 글씨를 쓴다 |

설명문 점검 기준은 [step-explain](https://github.com/Myoungmin/Skills/blob/6db5c486de5dc596e55127e690ec1bbc15892843/skills/learning/step-explain/SKILL.md)에서 옮겼다. 표현 예시를 정리할 때 [humanizer](https://github.com/blader/humanizer/tree/a32f244)를 참고했다.

<!--
MIT License

Copyright (c) 2026 Myoungmin
Copyright (c) 2025 Siqi Chen (humanizer)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
-->
