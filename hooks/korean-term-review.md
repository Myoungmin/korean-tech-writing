# 한국어 기술 문서 교정 기준

한국어 기술 문서를 쓰거나 검토하다가 표현이 어색하면 해당하는 기준과 사례를 찾아본다. 각 표는 공개 한국어 문서에서 실제로 바뀐 문장이나 구절을 인용한다. 출처 링크에서 교정 전후 문장 전체와 주변 문맥을 확인할 수 있다.

문서와 채팅에서 기술 내용을 설명할 때는 해당 분야에서 쓰는 용어를 고르고, 같은 대상을 한 이름으로 부른다. 필드, 셀, 슬롯처럼 가리키는 대상이 다르면 문맥에 맞게 구별한다. 어색한 말을 발견하면 문장 전체가 무엇을 뜻하는지 확인한다. 예를 들어 「수확 체감이 크다」는 「더 모아도 효과가 줄어든다」로, 「문맥을 먼저 가른다」는 「문맥을 먼저 확인한다」로 풀어 쓴다. [용어 사전](korean-terms.json) · [설명문 교정 기준](explanation-review.md)

## 문서가 이미 이름을 정한 개념은 같은 이름으로 이어 쓴다

API 이름, 용어집, 같은 문서의 첫 정의를 먼저 찾는다. 첫 정의에 영문이나 한국어 풀이를 병기했다면 뒤에서는 채택한 이름을 쓴다. 같은 영어 단어라도 가리키는 대상과 프로젝트 관례에 따라 선택이 달라진다. 예를 들어 Kubernetes의 API 리소스는 ‘오브젝트’, JavaScript·Vue의 데이터 구조는 ‘객체’, HTTP 메시지 엔티티는 ‘개체/표현’으로 쓰며, 함수 선언부의 변수(‘매개변수/인자’)와 호출 시 전달하는 값(‘인수’)도 시점에 따라 구분한다.

‘속성’처럼 여러 대상을 가리키는 말은 코드에서 어떻게 접근하는지 확인한다. JavaScript 객체에서 점 표기법으로 읽는 프로퍼티와 HTML 마크업에 적거나 `getAttribute()`로 읽는 속성은 구별할 수 있다. 한국어 표기는 해당 프로젝트의 용어집을 따른다. 명령에 공식 별칭이 있으면 본문에는 예제에 나온 표기를 쓰고, 두 표기가 모두 나오면 같은 동작을 한다는 점을 밝힌다.

| 문맥 | 교정 전 | 교정 후 | 판단 근거와 출처 |
| --- | --- | --- | --- |
| Kubernetes 오브젝트 | 「클러스터의 상태를 나타내기 위해 이 개체를 이용한다.」 | 「클러스터의 상태를 나타내기 위해 이 오브젝트를 이용한다.」 | 앞에서 정의한 ‘쿠버네티스 오브젝트’를 다시 가리킨다. [Kubernetes 교정](https://github.com/kubernetes/website/commit/7de6672cc2464fed437aba6fb5878afadd653bcf#diff-b731dd7c2c3975a87418911373a2fa62d8a9574c4a6d4e8ac40bf06efb5c87ebR17) |
| 프로퍼티 접근자 제목 | 「프로퍼티 획득자와 설정자」 | 「프로퍼티 getter와 setter」 | 제목은 독자가 API에서 볼 이름을 쓰고, 본문 첫 정의에는 getter와 setter의 한국어 풀이도 남겼다. [모던 JavaScript 튜토리얼 교정](https://github.com/javascript-tutorial/ko.javascript.info/commit/ee0ab1b55f4a047df67ec0f82e9571a3cd9f7bc6#diff-9f4d8dd1091a97dd828baa24746f00c29eaa42fda622a2861063f341291ea19aR2) |
| 번역 저장소 만들기 | 「번역 리파지토리를 만들고 싶다면 원본 리파지토리를」 | 「번역 저장소(repository)를 만들고 싶다면 원본 저장소를」 | 처음에 원어를 병기하고 같은 문장 안의 두 번째 언급은 ‘저장소’로 줄였다. [모던 JavaScript 튜토리얼 교정](https://github.com/javascript-tutorial/ko.javascript.info/commit/e3a0d881107de5ad94ccece63f98087b680d032e#diff-b335630551682c19a781afebcf4d07bf978fb1f8ac04c6bf87428ed5106870f5R17) |
| 배열 결합 | 「스프레드 문법은 배열을 합칠 때도 활용할 수 있습니다.」 | 「전개 구문은 배열을 합칠 때도 활용할 수 있습니다.」 | 제목과 정의에서 고른 ‘전개 구문’을 사용 예에도 적용했다. [모던 JavaScript 튜토리얼 교정](https://github.com/javascript-tutorial/ko.javascript.info/commit/60c68d953b293ef5b5e44fe37c12e4965ddfd6f3#diff-e9e93fb65fe673c71780d0c3a2c3c5e1d222ebad3d689e794982abee9df0db02R182) |
| Vue 반응형 객체 | 「즉, 첫 번째 참조에 대한 반응성 연결이 끊어지기 때문에 반응성 개체를 쉽게 "대체(replace)"할 수 없습니다:」 | 「즉, 첫 번째 참조에 대한 반응성 연결이 끊어지기 때문에 반응성 객체를 쉽게 "대체(replace)"할 수 없습니다:」 | 아래 코드(`let state = reactive({ count: 0 })`)가 다루는 대상은 HTTP 엔티티(‘개체’)가 아니라 JavaScript 프록시 객체다. 다음에는 같은 `object/entity` 계열이라도 코드의 자료구조인지 통신 개체인지 확인하고, 프로젝트 관례(Vue·JS는 ‘객체’, Kubernetes는 ‘오브젝트’)를 따른다. (적용 범위: Vue·JS 문서) [Vue 교정](https://github.com/vuejs-translations/docs-ko/commit/5637658358a96d511c85c8931b9869f591f97468#diff-10d1e152d4720391d3e7f68135351884386b7007ecb67e43f266d39f5abfbbafR455) |
| 함수 매개변수와 인수 | 「매개변수(parameter)를 이용하면 임의의 데이터를 함수 안에 전달할 수 있습니다. 매개변수는 *인수(argument)* 라고 불리기도 합니다」 | 「매개변수(parameter)를 이용하면 임의의 데이터를 함수 안에 전달할 수 있습니다. 매개변수는 *인자(parameter)* 라고 불리기도 합니다.」 | 함수 선언 괄호 안의 변수(`parameter`)와 호출 시 넘기는 값(`argument`)은 가리키는 시점이 다르다. 다음에는 문맥이 함수 정의인지 호출인지 먼저 확인하고, 해당 문서 용어집이 정한 짝(이 문서는 선언부 ‘매개변수/인자’, 호출부 ‘인수’)을 적용한다. (적용 범위: 모던 JavaScript 튜토리얼 관례) [모던 JavaScript 튜토리얼 교정](https://github.com/javascript-tutorial/ko.javascript.info/commit/5930fc9fd926fc8f11c785b6d268c04fc6d101e0#diff-8f9d11b2a8e6c7e0e6fb5b1c16787a7460f53c784a98171434a7590cc2b325dfR140) |
| JavaScript에서 상속받은 프로퍼티 | 「그런 속성들을 "상속됐다"라고 표현하죠.」 | 「그런 프로퍼티들을 "상속됐다"라고 표현하죠.」 | 앞 예제의 `rabbit.eats`는 프로토타입인 `animal`에서 읽는 객체 프로퍼티다. ‘속성’을 만나면 마크업에 적는 이름인지 객체에서 읽는 이름인지 코드로 확인한다. 객체의 `property`를 ‘프로퍼티’, HTML의 `attribute`를 ‘속성’으로 부르는 것은 이 튜토리얼의 관례다. [프로토타입 상속 교정](https://github.com/javascript-tutorial/ko.javascript.info/pull/161/files#diff-efe4f46d1f0cd6db743244226e2252643e633254ce827ac4e6052c5ec4b9bf3aR73) · [속성과 프로퍼티 예제](https://ko.javascript.info/dom-attributes-and-properties) |
| `git diff` 옵션의 별칭 | 「Staged 상태인 파일은 `git diff --cached` 옵션으로 확인한다.」 | 「Staged 상태인 파일은 `git diff --cached` 옵션으로 확인한다. --staged와 --cached는 같은 옵션이다.」 | 앞 예제의 `git diff --staged`와 바로 아래의 `git diff --cached`는 모두 스테이징된 변경을 보여 준다. 명령 예제에 옵션 표기가 둘 이상 나오면 도움말에서 같은 명령의 별칭인지 확인하고, 독자가 두 예제를 연결해 읽을 수 있게 설명한다. [Pro Git 교정](https://github.com/progit/progit2-ko/pull/50/files#diff-4239cf37ac060759b765dec6df61456bc4f82cdbe95e3d02b2610ced8d48c3b4R546) · [Git 옵션 설명](https://git-scm.com/docs/git-diff) |

## 독자가 보게 될 기호나 수행할 작업을 이름에 드러낸다

표현만 읽고 예제에서 무엇을 찾거나 무엇을 해야 하는지 짚어 본다. 기호는 그 모양으로, 실습 제목은 실제 연산이나 동작으로 설명할 수 있다. 익숙한 용어가 여럿이면 예제와 독자층에 맞춰 고른다.

| 문맥 | 교정 전 | 교정 후 | 판단 근거와 출처 |
| --- | --- | --- | --- |
| Vue 템플릿 | 「머스태시는 HTML 속성 내부에서는 사용할 수 없습니다.」 | 「이중 중괄호는 HTML 속성 내부에서는 사용할 수 없습니다.」 | 독자가 코드에서 찾을 기호는 `{{ }}`다. Vue 문서는 첫 정의에 mustache도 병기했다. [Vue 교정](https://github.com/vuejs-translations/docs-ko/commit/a827d0468148b0fb564afe537bb6a8ea70b6ac5e#diff-d3c07819a70015ad1160740e12eda27f708f2296b7d3c23a173b6a6a81c9fac0R51) |
| 클로저 실습 제목 | 「클로져와 합계」 | 「클로저를 이용하여 합 구하기」 | 기술 이름의 표기를 다듬고 클로저로 구현할 동작을 제목에 넣었다. [모던 JavaScript 튜토리얼 교정](https://github.com/javascript-tutorial/ko.javascript.info/commit/d2bc1587bd48dd5b391b670027f5682ff709b459#diff-2a05ac52121568cc44d6fc6d2f0c6501527277cc1a86a4d5d1ed26027e232db2R4) |
| 재귀 실습 제목 | 「계승 계산」 | 「팩토리얼 계산하기」 | 본문의 `n!` 정의와 제목에 같은 이름을 썼다. 수학 문서에서 쓰는 ‘계승’도 유효하므로 이 선택은 해당 튜토리얼에 적용한다. [모던 JavaScript 튜토리얼 교정](https://github.com/javascript-tutorial/ko.javascript.info/commit/9c885eff9f67c0cad8b88b9508981357d5c9d833#diff-3de1e7004f1f1d67ade1b9c639549ce729404a586d14ff9f2f02dcb737d93958R4) |

## API가 저장하거나 반환하는 대상의 종류를 확인한다

컨테이너와 내용, 값과 참조, 연산자와 피연산자, 설정과 그 효과를 각각 구별한다. 정의문이나 동작 설명을 쓸 때는 해당 필드·매개변수·반환값에 실제로 무엇이 들어가고 무엇을 가리키는지 API 설명 또는 예제에서 확인한다.

| 문맥 | 교정 전 | 교정 후 | 판단 근거와 출처 |
| --- | --- | --- | --- |
| JavaScript 호출 프레임 | 「인수와 지역 변수를 포함하는 첫 번째 프레임」 | 「인수와 지역 변수에 대한 참조를 포함하는 첫 번째 프레임」 | 이 설명에서 프레임에 들어가는 것은 변수에 대한 참조다. ‘참조’를 빼면 저장 대상이 바뀐다. [MDN Web Docs 교정](https://github.com/mdn/translated-content/commit/04470c217d092aaccb052dd0c28d41fc96831330#diff-33c6bfd63d3478253000c3a4ab2e0e3cb251a323d8a74ceaa33f71817c35d3c3R40) |
| HTTP HEAD 응답 | 「개체 헤더가 메시지 바디에 있다.」 | 「메시지 본문 없이 표현 헤더가 응답에 포함되어 있다」 | 헤더가 포함되는 위치와 응답 본문의 유무를 각각 확인한다. [MDN Web Docs 교정](https://github.com/mdn/translated-content/commit/8ee3c5d1f89bf4329a5bdfcfa09ae66ee6596f64#diff-a88da48aecc80e149279d7a9b7be958e19c604fc65fa51cee145dc4d36708030R12) |
| CSS `no-preference` | 「적용될 스타일을 나타냅니다.」 | 「사용자가 시스템에 관련된 설정을 하지 않았다는 것을 의미합니다.」 | 이 값은 모션 감소에 관해 사용자가 표시한 선호를 설명한다. 적용할 스타일은 작성자가 정한다. [MDN Web Docs 교정](https://github.com/mdn/translated-content/commit/78d90302e9d8918d169da21defceb069fa3d37a5#diff-22988763793fc25db4c90cf3882bf6bcc7ab44d7712c7ecdba7d64ef902b7f56R23) |
| `Map.groupBy()` 반환 요소 | 「반환된 `Map`과 원본 순회 가능한 요소는 동일합니다. 깊은 복사가 아닙니다. 요소의 내부 구조를 변경하면 원본 순회 가능한 요소와 반환된 `Map`에 모두 반영됩니다.」 | 「반환된 `Map`에 들어 있는 요소와 원본 순회 가능한 객체의 요소는 같은 요소입니다(깊은 복사가 아닙니다). 요소의 내부 구조를 변경하면 원본 순회 가능한 객체와 반환된 `Map`에 모두 반영됩니다.」 | 예제(`inventory` 배열과 `result.get(restock)`)에서 공유되는 것은 컨테이너(`Map`과 원본 `iterable` 객체) 자체가 아니라 그 안에 담긴 요소 객체다. 다음에는 ‘원본과 반환값이 같다’고 쓰기 전에 컨테이너가 같은지, 내부 요소의 참조가 같은지 확인한다. [MDN Web Docs 교정](https://github.com/mdn/translated-content/commit/6b42e5b44933b51aafd08080081b0961bf85d211#diff-543bba4c0d0eb3b96e900b4b9b3132b36b8843089aecbaceab6deb117066e0cfR62) |
| 곱하기 연산자 설명 | 「곱하기 연산자(`*`)는 두 연산자의 곱을 구합니다.」 | 「곱하기 연산자(`*`)는 두 피연산자의 곱을 구합니다.」 | 예제 `3 * 4`에서 `*` 기호가 ‘연산자’이고 양옆의 `3`과 `4`는 ‘피연산자’다. 다음에는 연산이나 문법을 설명할 때 기호 자체를 가리키는지, 그 입력으로 받는 대상 값을 가리키는지 구분한다. [MDN Web Docs 교정](https://github.com/mdn/translated-content/commit/1ff64af31eef62af15209b22ad5f65ade29cb4ae#diff-5ebd08db78c97502af5da7c7c3cac8bedc7fd8bdc6a0c18682c21d54ed4e2268R8) |

### 명령 출력을 설명할 때

각 열의 값으로 무엇을 확인할 수 있는지 살펴본다. Kubernetes의 서비스 디버깅 안내서는 `kubectl get pods`의 `AGE`에 표시된 `1h`를 근거로 파드가 정상적으로 실행됐고 충돌도 없었다고 설명한다. 구현을 보면 `AGE`는 파드가 생성된 뒤 지난 시간이다. 같은 출력에서 현재 상태는 `STATUS`에, 컨테이너 재시작 횟수는 `RESTARTS`에 표시된다. [안내서의 출력과 설명](https://github.com/kubernetes/website/blob/8a1d8004bb13cdff2193739d6fe8fb1eab850c71/content/ko/docs/tasks/debug/debug-application/debug-service.md#L428-L443) · [파드 출력 열을 채우는 코드](https://github.com/kubernetes/kubernetes/blob/v1.34.0/pkg/printers/internalversion/printers.go#L1033)

이 예제의 설명은 이렇게 고쳐 쓸 수 있다. 「세 파드 모두 생성된 지 약 한 시간이 지났다. 현재 상태는 `Running`이고 컨테이너 재시작 횟수는 모두 0이다.」

## 동작의 주체, 대상, 방향을 코드에 대응시킨다

누가 무엇을 받아 어디에 적용하는지, 통신이나 관찰이 어느 쪽에서 시작해 무엇을 대상으로 하는지 먼저 적는다. 같은 단어(`initiated` 등)라도 동작의 성격과 방향에 따라 다르게 옮기며, 비유나 피동 표현 때문에 주체·대상이 흐려지면 코드의 식별자를 주어 또는 목적어에 놓고 동사까지 다시 고친다.

| 문맥 | 교정 전 | 교정 후 | 판단 근거와 출처 |
| --- | --- | --- | --- |
| rebase 예제 | 「`C3` 에서 변경된 사항을 Patch로 만들고 이를 다시 `C4` 에 적용시키는」 | 「`C4` 에서 변경된 사항을 Patch로 만들고 이를 다시 `C3` 에 적용시키는」 | 두 커밋 이름이 다 맞아도 방향은 틀릴 수 있다. 패치를 추출한 쪽과 다시 적용한 쪽을 그림에서 각각 확인한다. [Pro Git 교정](https://github.com/progit/progit2-ko/commit/f50647da032bf210ef91802290d60d05da1a9416#diff-889f777f6f259a3bdfc73f9126cb751d0f1d4b08bae791360473c7ffae840b5eR52) |
| `sendBeacon()` | 「사용자 에이전트가 할 수 있을 때 데이터가 비동기적으로 전송될 수 있게 합니다.」 | 「사용자 에이전트가 적절한 순간에 데이터를 비동기적으로 전송합니다.」 | 전송 시점을 판단하고 데이터를 보내는 주체를 문장에 드러냈다. [MDN Web Docs 교정](https://github.com/mdn/translated-content/commit/f31fe0d657d5ae5374cd47fbc45a34e191814924#diff-50c36d71e0561caa9943e7eeb7b54220a40b400c18065cd4e5b15b8f5ffbf0bbR50) |
| Vue 슬롯 함수 | 「컴포넌트가 기본 슬롯만 기대한다면」 | 「컴포넌트가 기본 슬롯만 받는다면」 | API가 받는 입력을 설명하는 문맥에서 ‘기대한다’를 구체적인 동사로 고쳤다. [Vue 교정](https://github.com/vuejs-translations/docs-ko/commit/6e646acb5687510feda533281faa546b26ea243c#diff-706c9542207b7ce94097d0981c76c3caa1ca20902a3ad009db3576780dfbb6adR33) |
| HTTP 요청의 시작 | 「클라이언트-서버 프로토콜이란 (보통 웹브라우저인) 수신자 측에 의해 요청이 초기화되는 프로토콜을 의미합니다.」 | 「클라이언트-서버 프로토콜이란 (보통 웹브라우저인) 수신자 측에 의해 요청이 시작되는 프로토콜을 의미합니다.」 | 여기서 `initiated`는 변수를 초기값으로 세팅하는 초기화(`initialized`)가 아니라 클라이언트가 요청을 처음 개시하는 동작이다. 다음에는 ‘초기화’를 쓰기 전에 상태·변수를 리셋하는지, 요청·통신을 새로 시작하는지 확인한다. [MDN Web Docs 교정](https://github.com/mdn/translated-content/commit/0737506a1ea5d00bf2eba47b995f05589a6dbb3f#diff-0ca2a9b119bd9fcab46a2620c9c3342e11db546ba5436c2fae7abb7c720f6a1bR7) |
| HTTP 서버 푸시 방향 | 「그것은 결코 서버가 될 수 없습니다(수년에 걸쳐 서버 초기화된 메시지를 시뮬레이션하기 위해 몇 가지 메커니즘이 추가되어 왔지만).」 | 「그것은 결코 서버가 될 수 없습니다(수년에 걸쳐 서버가 먼저 보내는 메시지를 시뮬레이션하기 위해 몇 가지 메커니즘이 추가되어 왔지만).」 | 같은 `initiated`라도 여기서는 클라이언트→서버 요청과 반대되는 통신 방향을 가리킨다. 다음에는 ‘X-initiated’ 같은 수식어를 만나면 어느 쪽이 먼저 동작을 시작하는지 주체와 방향을 풀어 써서 확인한다. [MDN Web Docs 교정](https://github.com/mdn/translated-content/commit/0737506a1ea5d00bf2eba47b995f05589a6dbb3f#diff-0ca2a9b119bd9fcab46a2620c9c3342e11db546ba5436c2fae7abb7c720f6a1bR31) |
| MutationObserver 콜백 | 「실제 변경이 생길 때마다 `callback`이 실행됩니다.」 | 「옵저버를 붙인 DOM 노드에 실제 변경이 생길 때마다 `callback`이 실행됩니다.」 | 앞의 `observer.observe(node, config)` 코드에서 콜백을 부르는 조건은 아무 변경이나가 아니라 옵저버를 등록한 `node`의 변경이다. 다음에는 콜백·핸들러의 실행 조건을 적을 때 어느 객체·노드를 대상으로 하는 동작인지 주어를 빠뜨리지 않았는지 확인한다. [모던 JavaScript 튜토리얼 교정](https://github.com/javascript-tutorial/ko.javascript.info/commit/2489814d15d09791bf6edfe00774ce0171e3bd1e#diff-d7ae7ffec390940c149055319685befe35b139583c3f4e64b2eab8e8bbc86265R35) |

## 제한이나 예외가 걸리는 범위를 확인한다

‘만’, ‘경우’, 부정 표현이 붙은 문장은 조건이 참일 때와 거짓일 때를 각각 읽어 본다. 나열된 조건에 부정이 붙었는지(`none` vs `none이 아님`), 언어·API가 ‘보장하는 항목’과 ‘위반하지 않는 항목’이 무엇인지도 구분하며, 예제에서 본 결과를 일반화하기 전에는 같은 결과가 성립하는 상태나 문서 형식을 명시한다.

| 문맥 | 교정 전 | 교정 후 | 판단 근거와 출처 |
| --- | --- | --- | --- |
| 게시물 상태 패턴 | 「`Draft` 상태일 때는 사용자들에게 텍스트 콘텐츠 추가만 허용하기.」 | 「`Draft` 상태일 때에만 사용자들에게 텍스트 콘텐츠 추가 허용하기.」 | 제한 조건은 게시물의 상태다. ‘만’이 동작에 붙으면 초안 상태에서 할 수 있는 일의 목록을 제한하게 된다. [Rust 프로그래밍 언어 교정](https://github.com/rust-kr/doc.rust-kr.org/commit/1d07d28a6338e9f782c627b9763f3d13272379af#diff-59811c45cb3b95e2a3dcf176bdf32eea5bf9428d20a8d790c595542cc43b4117R345) |
| Deployment 사용 권장 조건 | 「업데이트가 전혀 필요하지 않은 경우라면」 | 「업데이트가 전혀 필요 없는 경우가 아니라면」 | 원문의 두 예외는 별도 업데이트 오케스트레이션이 필요하거나 업데이트가 전혀 필요 없는 경우다. 예외에 해당하지 않을 때 Deployment 사용을 권장한다. [Kubernetes 교정](https://github.com/kubernetes/website/commit/ac0637f271db0816a03b5f1bf964aa8931466f12#diff-5af0ce0c2525ea78d4b77b5d25584e62e6f1bd98bf4539206785fa7fc8991f07R40) |
| `tagName` 반환 예 | 「XML/XHTML 및 HTML 문서에서 대소문자가 다르게 나올 수 있다」 | 「이것은 HTML인 경우에 대한 내용이고, XML/XHTML 문서에서는 대소문자가 다르게 나올 수 있다」 | 예제의 대문자 `IMG`가 나오는 환경을 HTML로 한정했다. [MDN Web Docs 교정](https://github.com/mdn/translated-content/commit/214122171c9a5b44306cc9d6b6409150ad7f5f0d#diff-362e9279cc029a4739bb3dbe03bf0bd8a0b9b0d3e7b582d7e487ea0830ee6d9fR8) |
| CSS `filter` 조건 | 「3. `filter` 속성이 `none`임. (Firefox에선 `will-change`가 `filter`일 때도 적용)」 | 「3. `filter` 속성이 `none`이 아님. (Firefox에선 `will-change`가 `filter`일 때도 적용)」 | 같은 목록의 1번(`transform`이나 `perspective` 속성이 `none`이 아님)과 나란히 성립하는 조건인데 부정(‘아님’)이 빠지면 뜻이 정반대가 된다. 다음에는 조건 목록의 `none`·`0`·`false` 같은 기본값 비교가 긍정인지 부정(`!= none`)인지 항목마다 대조한다. [MDN Web Docs 교정](https://github.com/mdn/translated-content/commit/45a3927e6352ea0812f0a1c9c869a962b2cf72c1#diff-0d6a98ba6ed754da5326f24703bcc85205607b7352752f6a55adb1596d3b0b06R36) |
| Rust 메모리 누수 | 「메모리 누수를 완전히 방지하는 것은 러스트가 보장하는 것 중 하나가 아닌데, 이는 메모리 누수도 러스트에서는 메모리 안정성에 포함됨을 의미합니다.」 | 「메모리 누수를 완전히 방지하는 것은 러스트가 보장하는 것 중 하나가 아닙니다. 다시 말해, 메모리 누수는 러스트의 메모리 안정성 보장을 위반하지 않습니다.」 | 메모리 누수는 러스트가 방지를 보장하는 대상은 아니지만, 그렇다고 안전성 보장의 일부가 아니라 ‘안전성 규칙을 위반하지 않아 허용되는 현상’이다. 다음에는 ‘보장하지 않음’과 ‘안전함’이 함께 나올 때 보장 항목인지 규칙 위반이 아닌지 구분한다. [Rust 프로그래밍 언어 교정](https://github.com/rust-kr/doc.rust-kr.org/commit/cbbea2ca830cb0c090651111b3a18f5d5beabace#diff-9e3a7925a3c5e9a9420a943d1dff9581a129f123e03b512f29179b1fc6e7b3e8R5) |

## 같은 단어라도 코드 값·고유 도구인지 일반 뜻인지 구별한다

본문 설명이나 출력 예시 안의 단어가 코드의 문자열 리터럴, 태그·식별자 이름, 특정 서비스·도구 이름이면 번역하지 않고 그대로 둔다. 일반 어휘 뜻으로 옮기기 전에 앞뒤 코드 블록에 같은 단어가 값이나 식별자로 등장하는지 먼저 대조한다. 문자열이 코드에 나오면 API가 요구하는 값인지 예제 작성자가 고른 값인지 확인한다. 이름을 자유롭게 정할 수 있으면 예제에 쓴 이름임을 밝히고 API가 그 값을 해석하는 규칙을 쓴다.

| 문맥 | 교정 전 | 교정 후 | 판단 근거와 출처 |
| --- | --- | --- | --- |
| React 로그 출력 예시 | 「2. `❌ https://localhost:1234에서 "일반" 방에서 연결 해제되었습니다.` *(개발 전용)*」 | 「2. `❌ https://localhost:1234에서 "general" 방에서 연결 해제되었습니다.` *(개발 전용)*」 | 바로 위 코드의 `useState('general')`, `<option value="general">`와 `console.log`가 출력하는 리터럴 문자열이므로 ‘일반’으로 번역하면 실제 화면 로그와 어긋난다. 다음에는 따옴표·백틱·출력 예시에 든 단어가 코드 속 상태값이나 선택지 리터럴인지 먼저 대조한다. [React 교정](https://github.com/reactjs/ko.react.dev/commit/759ab932c3b08cf0869da8c31af918feea62d4cc#diff-18e65fdfcb3d805e1753b765588456dff1db293fda202f42e36863d0e58607d7R278) |
| Vue 컴포넌트 태그 이름 | 「`<MyComponent>`는 한 글자(하이픈)가 아닌 두 글자(대문자 두 개)의 차이가 있기 때문에 `<내 컴포넌트>`보다 단일 단어 HTML 앨리먼트와 시각적으로 더 잘 구분됩니다.」 | 「`<MyComponent>`는 한 글자(하이픈)가 아닌 두 글자(대문자 두 개)의 차이가 있기 때문에 `<my-component>`보다 단일 단어 HTML 앨리먼트와 시각적으로 더 잘 구분됩니다.」 | `<my-component>`는 파스칼 케이스(`<MyComponent>`)와 케밥 케이스 표기 차이를 비교하기 위한 코드 태그 식별자다. 다음에는 꺾쇠나 백틱 안의 식별자가 표기법·문법을 비교하는 코드 토큰이면 번역하지 않고 그대로 두었는지 확인한다. (적용 범위: 스타일 가이드처럼 코드 표기 규칙을 비교하는 문맥) [Vue 교정](https://github.com/vuejs-translations/docs-ko/commit/5167fffb573a190a389666015a6ddba3b6f90876#diff-a7f9bac3d1d4e0eb0c1b5e2ff6cbcd597a49d0eb00a413a66ff4178c8c098b60R393) |
| 커뮤니티 공유용 `gist` | 「소셜 미디어에 공유할 요점을 게시하여 전문성을 강화하세요.」 | 「소셜 미디어에 공유할 gist를 게시하여 전문성을 강화하세요.」 | 여기서 `gist`는 일반 명사 ‘요점’이 아니라 GitHub Gist에 올리는 코드 조각 서비스를 가리킨다. 다음에는 ‘게시하다·공유하다’ 같은 동사 뒤에 오는 단어가 특정 서비스·도구 이름인지 일반 명사인지 확인한다. [Vue 교정](https://github.com/vuejs-translations/docs-ko/commit/b1de392776ea7cbcfa88381871193dd635b6d071#diff-29b19ef9b4a12994a98f18ef7dc79806c0605566c68cbf9a6047570c9123040cR66) |
| React `<link>`의 `precedence` 값 | 「값은 우선순위에 따라 `"reset"`, `"low"`, `"medium"`, `"high"`가 될 수 있습니다.」 | 「React는 먼저 발견한 `precedence` 값을 "낮은" 우선순위로, 나중에 발견한 값을 "높은" 우선순위로 추론합니다.」 | 스타일시트의 관계를 나타내는 `rel="stylesheet"`는 정해진 표기다. 같은 태그에서 `precedence`의 `"first"`와 `"second"`는 예제에서 붙인 이름이며, React는 값을 처음 발견한 순서로 우선순위를 정한다. 문자열을 나열하기 전에 API 명세와 이름을 바꿔 쓴 예제를 확인한다. [React 교정](https://github.com/reactjs/ko.react.dev/pull/1575/files#diff-a66ffa6d845b3ac6fd0aeb602ea6d30f69a6c4fdd417aacc2837e15534905c66R39) · [스타일시트 예제](https://ko.react.dev/reference/react-dom/components/link#controlling-stylesheet-precedence) |

## 링크에 보이는 이름과 이동할 제목의 ID를 함께 확인한다

문서의 제목이나 링크 문구를 고치면 링크 주소의 `#` 뒤가 실제 제목의 ID와 일치하는지 확인한다. 제목에 ID를 명시하는 문서는 제목과 링크 문구를 고쳐도 그 ID를 유지할 수 있다. 제목에서 ID를 자동으로 만드는 문서는 제목을 바꿀 때 그 절로 이동하는 링크도 확인한다. 다른 문서에서 연결하는 링크도 같은 ID를 가리켜야 한다.

| 문맥 | 교정 전 | 교정 후 | 판단 근거와 출처 |
| --- | --- | --- | --- |
| Vue 빠른 시작의 다음 단계 링크 | 「`[Next Steps >](#next-steps)`」 | 「`[다음 단계 >](#next-steps)`」 | 아래 제목도 ‘다음 단계’로 바꿨고 제목에 명시한 `{#next-steps}`는 그대로다. 화면에 보이는 링크 문구를 번역할 때 제목도 같은 이름을 쓰는지, 문서에 명시한 ID가 링크와 일치하는지 확인한다. `{#…}`는 Vue 문서에서 쓰는 제목 ID 표기다. [Vue 교정](https://github.com/vuejs-translations/docs-ko/pull/295/files#diff-8fc7fdbcc4eddb8033398c350ef28f4fd930c56da14005dbb06320c29b00f58bR163) |
| MDN `let` 설명에서 TDZ 절로 가는 링크 | 「또한 `let`은 `[파서가 구문을 평가해야만 변수를 값으로 초기화](#시간상_사각지대)`(아래 참고)한다는 점도 `var`와 다릅니다.」 | 「또한 `let`은 `[파서가 구문을 평가해야만 변수를 값으로 초기화](#일시적_사각지대)`(아래 참고)한다는 점도 `var`와 다릅니다.」 | 변수를 초기화하기 전에 읽으면 오류가 발생하는 이유를 설명하는 절의 제목을 ‘일시적 사각지대’로 고쳤다. MDN의 이 문서처럼 제목에서 ID를 만들면 링크 문구가 그대로여도 `#` 뒤를 새 제목에 맞추고, 같은 절을 가리키는 다른 문서의 링크도 확인한다. [MDN 교정](https://github.com/mdn/translated-content/pull/17880/files#diff-d60db45cb4412e1747e082ce15b3f82cd371b68d6a00a4de17d864a263070880R34) |
| Kubernetes 기능 게이트에서 파드 필드 설명으로 가는 링크 | 「``[파드의 `setHostnameAsFQDN` 필드](/ko/docs/concepts/services-networking/dns-pod-service/#파드의-sethostnameasfqdn-필드)``를 참고한다.」 | 「``[파드의 `setHostnameAsFQDN` 필드](/ko/docs/concepts/services-networking/dns-pod-service/#pod-sethostnameasfqdn-field)``를 참고한다.」 | 링크가 가리키는 절에는 파드 명세에서 `setHostnameAsFQDN: true`를 설정했을 때의 동작이 나온다. 교정에서는 제목에 명시한 ID의 공백을 고치고 링크 주소도 그 ID와 맞췄다. 다른 문서의 절로 연결할 때는 해당 제목에 명시한 ID를 직접 확인한다. [Kubernetes 교정](https://github.com/kubernetes/website/pull/27859/files#diff-c0276f283f0796d9137ee681f21995bc9dec29b59e9e30f4e03e6523c51a5affR788) |

## 어려운 한자어나 직역투 대신 바로 읽히는 쉬운 한국어로 풀어 쓴다

기술 용어가 아닌 일반 설명에서는 영어 관용구의 직역이나 낯선 음역·한자어 대신, 문맥에 맞는 일상 한국어를 고른다. 추상 명사를 늘어놓기보다 읽자마자 뜻이 들어오게 고친다.

| 문맥 | 교정 전 | 교정 후 | 판단 근거와 출처 |
| --- | --- | --- | --- |
| 커뮤니티 팀 여력 | 「사용자 수에 비해 대역폭이 제한되어 있기 때문에 이슈를 분류하는 것만으로도 팀에서 엄청난 노력을 기울여야 합니다.」 | 「사용자 수에 비해 팀의 여력이 제한되어 있기 때문에 이슈를 분류하는 것만으로도 팀에서 엄청난 노력을 기울여야 합니다.」 | 네트워크 대역폭을 다루는 문맥이 아니므로 `bandwidth`를 ‘대역폭’으로 직역하면 뜻이 막힌다. 다음에는 비유로 쓰인 영어 단어가 사람·시간·여유를 뜻하는지 실제 기술 수치인지 확인해 쉬운 말로 바꾼다. [Vue 교정](https://github.com/vuejs-translations/docs-ko/commit/b1de392776ea7cbcfa88381871193dd635b6d071#diff-29b19ef9b4a12994a98f18ef7dc79806c0605566c68cbf9a6047570c9123040cR50) |
| 렌더 파이프라인 개요 | 「높은 수준에서, Vue 컴포넌트(component)가 마운트될 때 다음과 같은 일이 일어납니다:」 | 「크게 보면, Vue 컴포넌트(component)가 마운트될 때 다음과 같은 일이 일어납니다:」 | ‘높은 수준에서’는 `At a high level`을 직역한 표현이라 무엇이 높다는 뜻인지 바로 읽히지 않는다. 다음에는 문장 첫머리의 영어 관용구를 직역하지 말고 한국어에서 바로 통하는 연결 말(‘크게 보면’, ‘전체 흐름은’)로 고친다. [Vue 교정](https://github.com/vuejs-translations/docs-ko/commit/b1de392776ea7cbcfa88381871193dd635b6d071#diff-08b62005185c5984c2a0acef2b8ff5e10685235269a55e07d63c5108c5c72adaR39) |
| SPA 상태 로직 | 「일부 애플리케이션은 풍부한 상호작용, 깊은 세션, 그리고 프론트엔드에서 비트리비얼한 상태 기반 로직이 필요합니다.」 | 「일부 애플리케이션은 풍부한 상호작용, 깊은 세션 단계, 그리고 프론트엔드에서 단순하지 않은 상태 기반 로직이 필요합니다.」 | ‘비트리비얼한’은 `non-trivial`을 그대로 소리 내어 적은 말이라 뜻을 다시 헤아려야 한다. 다음에는 영어 접두어가 붙은 음역 대신 ‘단순하지 않은’처럼 일상 한국어 형용사로 풀어 쓴다. [Vue 교정](https://github.com/vuejs-translations/docs-ko/commit/b1de392776ea7cbcfa88381871193dd635b6d071#diff-1c4da34ef08c9e5f7c7264572b6defe977f49d972b19fb8fd5f4c92dc591ca1dR17) |
| SSE 재연결 안내 | 「한번 완전히 닫힌 커넥션은 '다시 열' 방법이 없습니다.」 | 「한 번 완전히 닫힌 커넥션은 다시 여는 방법이 없습니다.」 | 영어 `no way to 're-open'` 어순을 따라 관형형과 따옴표를 어색하게 끊었다. 다음에는 동사구를 끊어 따옴표로 묶은 번역투가 보이면 자연스러운 서술형(‘다시 여는 방법이 없습니다’)으로 다듬는다. [모던 JavaScript 튜토리얼 교정](https://github.com/javascript-tutorial/ko.javascript.info/commit/6b0889a0f872d67debc5cb206c0332c835c153a6#diff-75acd45dc3e383b432d27d32a5eea91a8a361eff899db24b97455d8bb432baR119) |
