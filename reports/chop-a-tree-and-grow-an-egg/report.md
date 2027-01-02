# Chop a Tree and Grow an Egg

사과를 집으면 도망쳐야 한다. 숲을 빠져나오면 이번에는 알을 지금 꺼낼지, 바나나 한 개를 더 가져와 키울지 고른다. 펫이 벌어 주는 돈은 다음 벌목을 쉽게 만든다.

> **핵심 인사이트 · 귀환에 성공한 순간, 다음 왕복으로 무엇이 달라지는지 보여준다.** 화면에 179K/270K가 찍힌 알은 일반 사과 12개 또는 바나나 1개로 다음 단계에 닿는다. 먼 나무에 도전할 이유를 남은 경험치로 설명할 수 있다.

| 개발 결정 | 첫 버전에서 볼 행동 |
| --- | --- |
| **먼저 만들 것** | 가까운 나무와 먼 나무, 운반과 확보, 알을 꺼내는 선택, 첫 펫 수입과 훈련을 연결한다. 첫 수입 뒤 스스로 먼 나무를 찾아가는지 본다. |
| **비교 실험할 것** | 남은 XP만 보여 줄 때와 필요한 과일 수를 함께 보여 줄 때를 비교한다. 첫 운반 보호는 별도 실험으로 분리한다. |
| **보류할 것** | 유료 방어, 대규모 운영자 행사, 시간 순위 보상은 기본 반복과 첫 손실 후 행동이 확인될 때까지 미룬다. |

![크리스마스 맵에서 머리 위에 배를 든 채 숲 밖으로 달리라는 지시를 받는 화면](images/return.jpg)

*화면 1 · 상단의 탈출 지시, 중앙의 커다란 배, 우측 하단의 나무 재생 시각을 함께 본다. [All Things How 진행 가이드](https://allthings.how/chop-a-tree-and-grow-an-egg-how-to-play-in-roblox/)에 실린 CloudyHouse Studio 게임 화면이다.*

## 1. 게임 개요와 시장 성과

### 12월 24일의 최고 동접

[관찰] [RoTerminal](https://roterminal.co/g/10774649708-chop-a-tree-and-grow-an-egg)의 최고 동접은 2026년 12월 24일 미국 동부 시각 오전 8시 30분, 한국 시각 밤 10시 30분에 기록된 618,562명이다. 첫 행사 공지 시작 30분 뒤와 겹친다. 연휴와 추천 노출이 함께 작용할 수 있어 행사 때문에 늘어난 인원은 알 수 없다.

> **미조사** · 출시 이후 추이와 최근 4주 증감.

## 2. 핵심 재미와 반복 루프

### 지금 부화할까 한 번 더 먹일까

![알에 179K/270K가 쌓였고 오른쪽에는 Common 40퍼센트와 Rare 8.5퍼센트가 적힌 확률표가 보인다](images/sand.jpg)

*화면 2 · [초보자 가이드의 Sand Egg](https://allthings.how/how-to-play-chop-a-tree-and-feed-an-egg-in-roblox-beginner-guide/). 가운데 누적 XP와 꺼내기 조작, 오른쪽 결과 확률이 같은 화면에 있다.*

[관찰] 서로 다른 영상에서 표기 확률을 읽었다. 특히 C에서는 두 알이 나란히 있어 계정 차이를 줄여 비교할 수 있다. Rare는 해당 등급 하나의 표시값이다. 실제 당첨 빈도나 Rare 이상 합산값은 미확인이다.

| 알 | 화면상 레벨 | Common | Rare | 근거 |
| --- | --- | ---: | ---: | --- |
| Moss | 1/28 | 80% | 2.5% | [C 04:00 왼쪽](https://www.youtube.com/watch?v=-9InHd92Yu0&t=240s) |
| Sand | 2/28 | 40% | 8.5% | [B 03:22 오른쪽](https://www.youtube.com/watch?v=ZAVIb2tcCDQ&t=202s) |
| Wood | 4/28 | 15% | 38% | [C 04:00 오른쪽](https://www.youtube.com/watch?v=-9InHd92Yu0&t=240s) |

[해석] Moss에서 Sand로 가면 Rare 표시는 6%p 오른다. 그러나 이미 Sand를 가진 사람에게 이 차이는 과거의 이득이다. **지금 한 번 더 나갈 이유를 알려면 다음 단계까지의 비용이 필요하다.** [A 04:55](https://www.youtube.com/watch?v=1dGoSJaghvE&t=295s)에는 Stone 배너와 Water 조작 문구가 겹쳐 그 순간의 확률을 Stone 수치로 옮기지 않았다.

![기지에서 하단 4번 칸의 바나나에 180K XP가 붙어 있지만 우측 상단 퀘스트는 아직 0/1이다](images/banana.jpg)

*화면 3 · [바나나를 확보한 장면](https://allthings.how/how-to-play-chop-a-tree-and-feed-an-egg-in-roblox-beginner-guide/). 손에 들었어도 먹이기 목표는 0/1이다. 화면 2와 별도 장면이다.*

[추정] 화면 2의 잔여량은 약 91,000 XP다. [일반 과일 XP](https://allthings.how/chop-a-tree-and-grow-an-egg-how-to-play-in-roblox/)로 나눠 올림했다. 자동 XP, 변이, 보유분, 이동 시간, 실패를 빼고 한 번에 한 개를 확보한다고 가정했다.

| Sand에서 남은 양 | 사과 7,800 XP | 바나나 180,000 XP | 판단 |
| --- | ---: | ---: | --- |
| 270,000 XP부터 시작 | 35개 | 2개 | 다음 구역의 가치가 크다. |
| 91,000 XP 남음 | 12개 | 1개 | 사과 11개는 85,800으로 부족하다. |
| 7,800 XP 남음 | 1개 | 1개 | 이번 진화만 목표라면 가까운 나무가 유리할 수 있다. |

[추정] 사과 한 개를 확보하는 데 실패와 재시도를 포함해 평균 10초가 든다고 가정하자. 91K를 채우는 데 120초가 든다. 바나나 한 개를 얻는 평균 시간이 120초 미만이어야 더 빠르다. 잔여량이 7.8K라면 경계가 10초로 내려간다. **먼 곳에 갈 가치가 같은 알에서도 달라진다.** 초과 XP의 가치와 퀘스트 보상까지 고려하면 결과가 달라질 수 있다.

## 3. 첫 플레이

### 사과 한 개의 귀환

[확인] [CloudyHouse Studio의 Roblox 소개](https://www.roblox.com/games/86473586185495/Chop-a-Tree-and-Grow-an-Egg)는 8인 서버, 과일 운반 중 방망이와 덫, 알 성장, 오프라인 펫 수익과 거래를 명시한다. [관찰] [초보자 가이드](https://allthings.how/how-to-play-chop-a-tree-and-feed-an-egg-in-roblox-beginner-guide/)에는 도끼를 들고 사과나무를 처음 베면 Timber! 배지를 받고, 떨어진 과일을 집어 숲에서 나오는 순서가 나온다. 배지를 받았어도 과일은 아직 잃을 수 있다.

[관찰] 영상 A는 바나나 퀘스트와 기존 펫 수입이 있는 계정이다. 아래 시각은 같은 편집 영상에서 직접 확인한 위치다. 첫 접속부터 걸린 시간으로 사용할 수 없다.

| 영상 A | 화면에서 확인한 변화 | 플레이어가 다음에 할 일 |
| --- | --- | --- |
| [00:45](https://www.youtube.com/watch?v=1dGoSJaghvE&t=45s) | 사과를 머리 위로 들고 상단에 빨간 RUN!!!과 숲을 나가라는 지시가 뜬다. | 다른 과일 탐색을 멈추고 입구로 향한다. |
| [00:48](https://www.youtube.com/watch?v=1dGoSJaghvE&t=48s) → [00:49](https://www.youtube.com/watch?v=1dGoSJaghvE&t=49s) | 상단에 Base와 Farm이 돌아오고 초록색 Apple secured!가 보인다. 광장 쪽으로 사과를 들고 간다. | 기지로 돌아간다. 확보와 급여 사이에 이동이 남았다. |
| [00:51](https://www.youtube.com/watch?v=1dGoSJaghvE&t=51s) | 하단 4번 칸에 사과 +7.8K XP가 보인다. 바나나 목표는 0/1이다. | 지금 가진 과일의 가치와 퀘스트 조건을 구분한다. |
| [00:59](https://www.youtube.com/watch?v=1dGoSJaghvE&t=59s) | Sand Egg 배너와 Take egg 조작이 함께 보인다. | 알을 꺼내거나 한 번 더 먹인다. |
| [05:10](https://www.youtube.com/watch?v=1dGoSJaghvE&t=310s) | 같은 목록에서 Wood는 부화 가능하고 Ice는 4분 59초가 남았다. | 기다리는 동안 다른 알을 처리할 수 있다. |
| [07:18](https://www.youtube.com/watch?v=1dGoSJaghvE&t=438s) | Rare와 초당 수입이 한 화면에 표시된다. | 기존 펫과 비교해 우리에 넣을지 결정한다. 앞의 Ice와 동일한 알인지는 알 수 없다. |

#### 어디서 실패했는가

- **다른 유저와의 충돌** — [확인] 방망이와 덫이 운반을 방해한다. [관찰] [03:18](https://www.youtube.com/watch?v=1dGoSJaghvE&t=198s)에도 보라색 과일이 손에 보인다. [PlaySurge의 요약](https://playsurge.gg/breakdowns/chop-a-tree-and-grow-an-egg)만으로 이 사례를 강탈 성공에 넣지 않았다.
- **나무 재생** — [관찰] [진행 가이드](https://allthings.how/chop-a-tree-and-grow-an-egg-how-to-play-in-roblox/)는 30초와 10초 전 경고 뒤 숲 안에 남은 과일이 사라진다고 설명한다. 재생을 두 차례 연속 보지 못해 고정 주기는 미확인이다. 새 나무가 나오면 다시 베거나 남이 떨어뜨린 과일을 찾는다.
- **힘 차이** — [관찰] 같은 가이드에는 다른 사람이 벤 나무의 과일을 주울 수 있다는 설명이 있다. [해석] 강한 유저가 남긴 과일은 초보에게 지름길이 된다. 반대로 혼잡할 때는 나무가 먼저 소진된다. 혼자 벤 과일과 남이 벤 과일의 확보율을 따로 봐야 한다.

## 4. 화면·공간·연출

### 짐에서 확보로 바뀌는 화면

![기지와 과수원 사이의 경계, 안전선 안팎의 화면 변화와 귀환 방향을 나타낸 도식](images/route.svg)

*동선도 · [구역과 귀환 화살표](https://allthings.how/chop-a-tree-and-grow-an-egg-how-to-play-in-roblox/) 및 첫 플레이 절의 영상 A의 화면을 재구성했다. 경계는 확보 표시가 바뀌는 지점을 뜻한다. 실제 충돌 영역은 미확인이다.*

[해석] 같은 과일이 **남이 볼 수 있는 짐 → 내가 확보한 아이템 → 알의 경험치**로 바뀐다. 영상의 00:45와 00:49 사이 4초만 잘라도 위험과 해소를 전달할 수 있다. 이 차이는 보호 시간이나 평균 귀환 시간이 아니다. [03:16](https://www.youtube.com/watch?v=1dGoSJaghvE&t=196s)에는 다른 사람의 부화 알림이 탈출 지시와 겹친다. 작은 화면에서는 내 경고를 먼저 읽을 수 있도록 공지를 뒤로 미루는 쪽을 시험할 만하다.

> **미조사** · 맵 전체의 동선과 실제 축척, 효과음.

## 5. 성장과 경제

### 첫 펫의 수입이 바꾸는 것

[관찰] [초보 화면 기록](https://allthings.how/how-to-play-chop-a-tree-and-feed-an-egg-in-roblox-beginner-guide/)에서 받침대의 알을 꺼내 우리에 두면 부화 대기가 시작된다. 새 알을 키우면서 대기할 수 있다. 부화한 펫은 따로 배치한다. [확인] 공식 소개는 오프라인 수익과 펫·알·과일·현금 거래를 명시한다. [미확인] 오프라인 적립 한도, 운반 중 접속 종료 처리, 현재 환생·초기화 규칙은 확인하지 못했다.

![하단에 초당 12 캐시 펫과 우리 배치 지시가 있고 우측 훈련판에 힘 90에서 240과 가격 350K가 보인다](images/pen.jpg)

*화면 4 · [펫 배치 안내와 훈련장](https://allthings.how/how-to-play-chop-a-tree-and-feed-an-egg-in-roblox-beginner-guide/). 선택한 펫의 초당 12 캐시와 왼쪽 아래 기존 총수입을 구분한다.*

| 투자 | 관찰한 비용과 효과 | 선택을 바꾸는 조건 |
| --- | --- | --- |
| 훈련장 | 2→3단계 25K 캐시, 타격당 힘 30→90. 3→4단계 350K, 90→240 | 힘 10,000을 더 쌓는 가정에서 보너스 없이 334→112→42회가 된다. |
| 우리 | 1.2M 캐시로 5→7칸 | 여섯 번째 펫을 얻었다면 기존 최저 수입 펫을 팔지, 칸을 늘릴지 정한다. |
| 도끼 | 분당 1P, Lumberjack 15P | 잔액 0부터 다른 지출과 보너스가 없다면 15분이다. 펫 수입이 낮아도 쌓인다. |

[훈련장과 우리 비용](https://allthings.how/how-to-play-chop-a-tree-and-feed-an-egg-in-roblox-beginner-guide/) · [도끼와 추가 받침대](https://allthings.how/chop-a-tree-and-grow-an-egg-how-to-play-in-roblox/). 바나나 구역의 권장 힘은 [A 00:48](https://www.youtube.com/watch?v=1dGoSJaghvE&t=48s)과 초보 가이드에서 10K, 진행 가이드와 [과일 표](https://www.game.guide/chop-a-tree-and-grow-an-egg/fruits)에서 900이다. 위의 10,000은 계산용 증가량으로만 썼다. 권장치와 출입 제한도 구분했다.

[추정] 초보 가이드에 기록된 Sand 결과 중 비둘기는 초당 12, Giant 캥거루는 19,800 캐시다. 잔액 0, 한 마리만 배치, 초 단위 지급이라면 25K를 모으는 시간은 각각 34분 44초와 2초다. 종과 등급, 변이가 모두 달라 단일 효과를 분리할 수 없다. 퀘스트 보상이나 선물이 들어와도 이 차이는 줄어든다. **평균 첫 부화 시간만 보면 평범한 펫을 받은 유저가 다음 훈련 앞에서 멈추는지 놓친다.**

## 6. 수익화

### 돈을 쓰는 순간

[관찰] [영상 A 09:41](https://www.youtube.com/watch?v=1dGoSJaghvE&t=581s)에서 현재 힘은 7.72M이고 나무에 타격 숫자가 뜬다. 같은 화면 왼쪽에는 35 Robux에 힘 36.1M을 더하는 제안이 있다. [09:43](https://www.youtube.com/watch?v=1dGoSJaghvE&t=583s)에도 남아 있다. [해석] 벌목이 느릴 때 현재 힘의 약 4.68배에 해당하는 추가량을 보여 준다. 이것이 정확한 노출 조건인지, 구매가 일어났는지는 미확인이다.

| 막힌 지점 | 무료 선택 | 유료 선택과 관찰 범위 |
| --- | --- | --- |
| 나무를 오래 쳐야 한다 | 훈련장에 투자하거나 남은 과일을 찾는다. | 영상 속 35 Robux 추가량과 화면 4의 힘 2배 12 Robux는 별개다. |
| 첫 펫 수입이 작다 | 더 키운 알에서 펫을 얻어 바꾼다. | [Double Income](https://www.rolimons.com/gamepass/2075132356) 399 Robux, 펫 수입 2배 |
| 부화를 기다린다 | 다른 알에 과일을 먹인다. | [Quick Hatch](https://www.rolimons.com/gamepass/2075558346) 467 Robux, 부화 속도 2배 |
| 우리에 자리가 없다 | 펫을 팔거나 캐시로 확장한다. | [Bigger Pen](https://www.rolimons.com/gamepass/2075666351) 299 Robux, 5칸 추가 |

*2027년 1월 1일 [패스 목록](https://www.rolimons.com/game/86473586185495) 조회값이다. 영상 가격은 촬영 당시 표시다. 지역별 결제 가격과 패스 노출 시점은 미확인이다. [Infernal Dragon](https://www.rolimons.com/gamepass/2101884638)은 판매 중지로 표시돼 현행 가격 비교에서 제외했다.*

[해석] 첫 펫의 수입이 낮고 다음 나무도 느리다면 유저는 무료 대안을 찾지 못한 채 나갈 수 있다. 먼저 훈련 위치와 다음 단계까지 필요한 캐시를 보여 준다. 최저 수입 집단의 두 번째 벌목이 늘어나는지 확인한 뒤 판매 제안을 검토한다.

## 7. 유저 이해

### 선물과 희귀 펫을 둘러싼 말

- **친구와 낯선 사람** — [Jay의 첫 플레이 설명과 04:31 챕터](https://www.youtube.com/watch?v=kxYTHsvzfVw&t=271s)는 낯선 사람에게 받은 Leviathan을 반기면서, 변이 여덟 개를 모은 마지막 결과에는 실망을 표현한다. 선물로 출발한 계정의 성장 속도는 별도로 본다.
- **공유할 결과** — [AlphaShoe의 영상 설명](https://www.youtube.com/watch?v=Whdh8M0gfAI)은 여러 변이가 붙은 초당 527K 카피바라를 성과로 꼽는다. 두 제작자의 자기 보고다. 전체 이용자의 만족도나 일반 수입을 대표하지 않는다.

> **미조사** · 유저 연령대와 숏폼에서 실제로 퍼진 장면. 위 발언만으로는 나이를 알 수 없다.

## 8. 소셜과 커뮤니티 운영

### 친구와 경쟁자가 바꾸는 경로

[관찰] [배지 목록](https://www.rolimons.com/game/86473586185495)에서 훔친 과일을 기지에 가져오는 Fruit Thief는 누적 16,012,299회, 방망이로 상대를 넘어뜨리는 Bonk!는 6,247,021회 발급됐다. 두 조건은 서로 다르며 같은 유저가 두 배지를 모두 받을 수 있다. 이 수치로 공격자 비중을 구하거나 초보자의 피해율을 계산할 수 없다.

- **공개 비교** — [PlaySurge의 간접 기록](https://playsurge.gg/breakdowns/chop-a-tree-and-grow-an-egg)은 A의 05:39~05:48에 희귀 과일과 획득자 안내, 06:28과 07:36에 상위 3인 단상과 순위표를 기록한다. 친구 전용 순위, 서버·전체 집계 범위, 갱신 주기와 보상은 미확인이다. [A 03:16](https://www.youtube.com/watch?v=1dGoSJaghvE&t=196s)의 부화 공지는 직접 확인했다.

[해석] 선물로 좋은 펫을 받으면 이후 훈련 비용을 더 빨리 마련할 수 있다. 반대로 도움을 받아 어려운 구역의 과일을 직접 들고 오면 귀환 경험은 남는다. 두 경우를 함께 집계하면 협동이 무엇을 바꿨는지 놓친다.

> **미조사** · Discord와 Roblox 그룹 운영, 코드 배포, 제작자의 공지 주기.

## 9. 라이브 운영

### 크리스마스와 평소의 차이

[확인] [게임 소개](https://www.roblox.com/games/86473586185495/Chop-a-Tree-and-Grow-an-Egg)는 초콜릿 나무를 베어 시즌 상점에서 쓰는 행사를 1월 7일까지로 안내한다. 종료 시각은 명시하지 않았다. [관찰] [시즌 상점 가격표](https://techwiser.com/chop-a-tree-and-grow-an-egg-christmas-event-guide/)에서 초콜릿 250개는 힘 4배 순록 한 마리 값이다. 같은 양으로 도끼(초콜릿 100개)와 기지 스킨(150개)을 함께 살 수 있다. 도끼는 힘과 캐시 2.1배, 스킨은 부화 속도 +50%다. 벌목이 느린 유저와 부화를 기다리는 유저의 선택이 갈린다.

| 복귀 계기 | 시각 또는 조건 | 보상과 복귀 동선 |
| --- | --- | --- |
| 무료 알과 출석 | [A 00:59](https://www.youtube.com/watch?v=1dGoSJaghvE&t=59s)에 Abyss Egg 11:59:20. [간접 기록](https://playsurge.gg/breakdowns/chop-a-tree-and-grow-an-egg)은 12시간 무료 알과 7일차 펫을 설명한다. | 펫 수집과 배치로 연결된다. 무료 알의 준비 시각과 우리 안 부화 시간은 별개다. 반복 수령은 미검증이다. |
| 운영자 행사 | [12월 24일](https://www.roblox.com/events/7840575794020745807)과 [26일](https://www.roblox.com/events/170642369557955122)은 한국 시각 22~23시 공지. [25일 공지](https://www.roblox.com/events/3022711051530666597)는 업데이트를 겸한다. | [행사 기록](https://ropeaks.com/games/10774649708/chop-a-tree-and-grow-an-egg?tab=events)에 P 2배, 변이, 선물 예고가 있다. 실제 입장 제한, 지급량과 버프 지속 시간, 종료 직후 행동은 미확인이다. |
| 다음 업데이트 | [1월 2일 공지](https://www.roblox.com/events/828854510605697671)는 한국 시각 22시 시작 예정 | 조사일 이후의 일정이다. 고정 주간 행사로 계산하지 않았다. |

> **미조사** · 평소 업데이트 간격. 행사 전후의 동접 비교.

## 10. 경쟁작과 포지션

### 경쟁작과 비교

| 게임 | 12월 일평균 동접의 평균 | 12월 최고 동접 | 다음 행동을 만드는 자산 |
| --- | ---: | ---: | --- |
| [Snipe For Animals](https://www.roblox.com/games/134649509355224/Snipe-For-Animals) | 164,569명 | 1,166,128명 | 동물을 잡아 우리 수입을 늘리고 더 먼 표적을 노린다. |
| [Chop a Tree and Grow an Egg](https://www.roblox.com/games/86473586185495/Chop-a-Tree-and-Grow-an-Egg) | 116,152명 | 618,562명 | 과일 확보 뒤에도 알을 언제 꺼낼지 결정한다. |
| [Steal a Brainrot](https://www.roblox.com/games/109983668079237/Steal-a-Brainrot) | 108,014명 | 1,362,443명 | 수입을 만드는 자산을 사거나 훔치고 환생한다. |

[RoStats 2026년 12월 동일 차트](https://rostats.io/charts/2026-12)의 관측일 기준이다. Steal a Brainrot과 비교하면 최고 동접은 절반에 못 미치지만 일평균 동접의 평균은 8,138명 높다. 일평균에는 행사일도 들어간다. 평일 잔존율과 행사 효과를 알려면 행사 노출과 무관한 신규 유저 집단을 따로 추적해야 한다.

## 11. 제작 시사점

### 개발 순서와 검증

> **핵심 인사이트 · 첫 펫이 평범해도 다음 나무를 베러 가는지부터 본다.** 운반이 재미있어도 첫 수입이 다음 행동을 열지 못한다면 나무와 알의 종류를 늘려도 같은 곳에서 막힌다.

1. **혼자서 두 번 왕복한다.** 나무 두 종류, 알 성장과 꺼내기, 펫 배치, 캐시 훈련 한 단계를 만든다. 획득 → 확보 → 급여 → 알 이동 → 부화 → 펫 배치 → 첫 수입 → 다음 과일 확보를 기록한다. 중간에 종료한 사람까지 분모에 남긴다.
2. **필요한 과일 수를 비교한다.** 첫 Sand 도달자를 무작위로 나눠 XP만 표시하거나 일반 과일별 남은 개수를 보여 준다. 5분 안에 다음 진화에 도달한 비율을 비교한다. 알을 바로 꺼낸 사람의 첫 수입까지 늦어지면 숫자 표시를 재검토한다.
3. **첫 운반 보호를 시험한다.** 서버 단위로 첫 운반 중 공격 보호 유무를 배정한다. 신규 첫 습득자 중 10분 내 첫 펫 배치율과 첫 확보율을 본다. 손실 경험자의 60초 내 재습득은 원인별 보조 지표다. 보호 때문에 피해 집단 자체가 달라지므로 이 비율만으로 승자를 정하지 않는다.
4. **후반과 운영은 분리한다.** 도감 완성, 변이 조합, 거래, 순위와 시즌 보상을 추가할 때 평소와 행사일의 다음 날 재방문을 분리한다. 선물·과금·첫 펫 수입·서버 인원별 분포와 긴 대기 구간을 함께 본다.

[해석] 적재 게임에 적용한다면 쌓아 둔 상자를 지금 발사할지, 한 번 더 쌓아 다음 목표물의 파괴 기준을 넘길지 보여 주는 실험이 적합하다. 발사 전 예상 피해와 남은 상자 수를 함께 보여 주고, 첫 파괴 후 다시 쌓기 시작하는 비율과 발사 전 이탈을 함께 본다.

---

## Reference

- **대상과 범위** · 2027년 1월 1일 한국 시각 조사. CloudyHouse Studio, [Place 86473586185495 · Universe 10774649708](https://www.roblox.com/games/86473586185495/Chop-a-Tree-and-Grow-an-Egg?placeId=86473586185495&universeId=10774649708). 크리스마스판 공식 설명은 17구역, 알 17종, 변이 14종, 탈것 18종이다. 화면 2에는 레벨 2/22와 변이 0/14, 영상 B에는 2/28과 0/17이 보인다. 종류 수와 진행도 분모의 관계, 현행 상한은 미확인이다.
- **판독** · [A 중반 플레이](https://www.youtube.com/watch?v=1dGoSJaghvE&t=45s), [B 유료 성장](https://www.youtube.com/watch?v=ZAVIb2tcCDQ&t=202s), [C 장시간 플레이 편집본](https://www.youtube.com/watch?v=-9InHd92Yu0&t=240s)의 정지 장면을 직접 비교했다. [CalcPaw](https://calcpaw.com/chop-a-tree-and-grow-an-egg/eggs/)와 [PlaySurge](https://playsurge.gg/breakdowns/chop-a-tree-and-grow-an-egg)는 장면을 찾는 데 참고했다. 직접 플레이, 효과음의 출처, 입력 지연, 실제 뽑기 분포, 매출과 리텐션은 미확인이다.
- **근거 구분** · [확인]은 공식 명시, [관찰]은 영상·이미지·공개 통계와 출처를 밝힌 간접 기록, [추정]은 가정한 계산, [해석]은 설계 판단, [미확인]은 보류한 주장이다. 스크린샷 4장은 All Things How의 [초보 가이드](https://allthings.how/how-to-play-chop-a-tree-and-feed-an-egg-in-roblox-beginner-guide/)와 [진행 가이드](https://allthings.how/chop-a-tree-and-grow-an-egg-how-to-play-in-roblox/)에 실린 장면이다.
- **원자료** · [플레이 시각](data/timeline.csv) · [시스템](data/systems.csv) · [성장 계산](data/economy.csv) · [상품](data/products.csv) · [시장과 행사](data/market.csv) · [출처와 화면](data/sources.csv)
