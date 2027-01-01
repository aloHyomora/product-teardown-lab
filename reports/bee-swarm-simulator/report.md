# Bee Swarm Simulator

첫 의뢰는 꽃가루 100개, 다음은 250개다. 용량 200인 가방이 차면 벌을 늘릴지 가방을 키울지 고민하게 된다.

> **핵심 인사이트 · 첫 구매의 가치는 같은 밭에 돌아갔을 때 드러난다.** [해석] 가방은 왕복을 줄이고 벌은 다음 구역을 연다.

|결정|첫 버전의 범위|
|---|---|
|**먼저 제작**|꽃밭 두 곳과 벌집, 의뢰 두 건, 알과 가방 중 첫 구매|
|**비교 실험**|다음 의뢰에 필요한 가방 수와 문까지 남은 벌 수 안내|
|**보류**|대량의 벌집 조합, 유료 시간 단축, 상위권 전용 보상|

[공식 게임 · Onett](https://www.roblox.com/games/1537690962/Bee-Swarm-Simulator) · 2027년 1월 1일 UTC 조사 · [영상 52개 시점](explorer.html#csv-9) · [벌 1~50마리 비용](explorer.html#csv-10) · [실험 설계](#개발-순서)

## 첫 왕복

[![위와 등에 32/200, 왼쪽에 32/100, 노란 꽃 위에 0/40이 표시된 해바라기밭](images/counters.jpg)](images/counters.jpg)

*G4 · [All Things How의 신규 계정 기록](https://allthings.how/bee-swarm-simulator-beginner-guide-hive-honey-and-black-bear-s-first-quests/) · 2026년 11월. 왼쪽 의뢰는 32% 진행됐고 가방은 16% 찼다. 이미 가진 꿀 200은 이 장면의 잔고다.*

[관찰] 빈 벌집 앞에서 자리를 정한 뒤 인벤토리의 알을 칸에 끌어 놓고 부화를 승인한다. 기본 벌은 따라다니며 채집·변환·공격을 돕는다. 고유 능력은 아직 없다. PC에서 도구를 든 채 클릭을 유지하면 발밑 꽃에서 꽃가루가 쌓인다. [초반 조작과 Basic Bee 카드](https://allthings.how/bee-swarm-simulator-beginner-guide-hive-honey-and-black-bear-s-first-quests/)

**검은곰에게 가는 길과 벌집으로 가는 길은 다르다.** 검은곰은 지정한 꽃가루를 모았는지 보고 보상을 준다. 벌집은 지금 등에 멘 꽃가루를 꿀로 바꾼다. 같은 꽃을 딴 행동이 두 곳에서 각각 가치를 갖는다.

[![꽃밭에서 검은곰에게 보고하는 경로와 벌집에서 꿀로 바꾸는 경로가 지출로 이어지는 개념도](images/route.svg)](images/route.svg)

*행동 순서를 재구성한 동선도. 실제 거리나 필수 방문 순서를 나타내지 않는다.*

### 제출 안내부터 다음 의뢰까지 13초

- [A83 · 01:23](https://www.youtube.com/watch?v=i3-eV6o48gM&t=83s) 검은곰이 해바라기밭 꽃가루 100개를 요구한다. [01:30](https://www.youtube.com/watch?v=i3-eV6o48gM&t=90s)에 의뢰는 20/100, 가방은 20/200이다.
- [A96 · 01:36](https://www.youtube.com/watch?v=i3-eV6o48gM&t=96s) 의뢰가 초록색으로 바뀌고 제출 안내가 뜬다. 정면에는 다른 곰의 느낌표가 보인다. [01:39](https://www.youtube.com/watch?v=i3-eV6o48gM&t=99s) 플레이어는 먼저 엄마곰에게 간식을 받는다.
- [A102 · 01:42](https://www.youtube.com/watch?v=i3-eV6o48gM&t=102s) 벌집에서 간식 목록을 연다. [01:46](https://www.youtube.com/watch?v=i3-eV6o48gM&t=106s) 칸에 레벨 2가 보인다. [01:49](https://www.youtube.com/watch?v=i3-eV6o48gM&t=109s) 이미 이동 중인 화면에 첫 의뢰 완료, 꿀 200, 다음 민들레 의뢰가 함께 뜬다.

[해석] 완료 안내를 본 뒤에도 다른 목표를 선택할 수 있다. 첫 과제를 끝내고 바로 보고하지 않은 사람을 길을 잃은 사람으로 분류하면 이 행동을 놓친다. 13초는 편집된 영상의 시각 차이다. 실제 대기시간과 보고한 순간은 알 수 없다.

### 무과금 영상이 더 빠른 이유

[관찰] VitaminSleepy의 [00:44](https://www.youtube.com/watch?v=D6CYJq2h24c&t=44s)에는 꿀 500, [00:47](https://www.youtube.com/watch?v=D6CYJq2h24c&t=47s)에는 코드 보상 5,000과 잔고 5,500이 보인다. 첫 알을 놓으라는 지시가 아직 떠 있다. 이 한 번의 보상으로 첫 추가 알과 Jar를 동시에 사고도 남는다. 이 영상으로 일반 신규 이용자의 구매 소요 시간을 잡지 않았다. 당시 코드의 현재 유효성도 미확인이다.

## 첫 구매

[관찰] 초반 여섯 의뢰는 밭 하나를 지정한 뒤, 장소를 자유롭게 고르게 하고, 색과 여러 밭을 구분하도록 요구한다. 여섯 건의 확정 보상 합은 꿀 3,500과 은색 알 하나다. 꽃가루를 벌집에서 바꾼 꿀은 별도로 들어온다. [Black Bear 의뢰표](https://www.bsswiki.org/wiki/Black_Bear) · [BSSMeta 대조](https://bssmeta.org/database/npcs/black-bear)

|ID|수집 목표|보상 꿀|처음 배우는 선택|
|---|---|---:|---|
|Q01|해바라기 100|200|지금 보고하거나 더 채운다|
|Q02|민들레 250|400|중간에 비우거나 용량을 늘린다|
|Q03|아무 밭에서 500|500|가깝거나 다른 의뢰와 겹치는 밭을 찾는다|
|Q04|빨강 600|650|색이 많은 곳을 찾는다|
|Q05|파랑 1,000|750|같은 장비로 밭을 바꾼다|
|Q06|버섯·파란 꽃·클로버 각 1,000|1,000과 은색 알|세 밭을 도는 순서를 정한다|

[![첫 의뢰부터 세 번째 의뢰까지 필요한 가방 수가 1회, 2회, 3회로 늘어나는 비교](images/bags.svg)](images/bags.svg)

*빈 가방에서 시작해 용량 보정·즉시 변환·손실 없이 목표량을 담을 때의 계산이다. 빨강과 파랑은 목표색만 담는다고 가정한 최솟값이다. 마지막 가방을 비우기 전에 의뢰를 제출할 수도 있다. [의뢰별 계산](explorer.html#csv-13)*

[![두 번째 의뢰 완료 시 오른쪽 보상 400, 상단 잔고 1000과 빈 가방](images/reward.jpg)](images/reward.jpg)

*G6 · [민들레 의뢰 완료](https://allthings.how/bee-swarm-simulator-beginner-guide-hive-honey-and-black-bear-s-first-quests/). 이 순간 받은 꿀은 오른쪽의 400이다. 상단 1,000은 이전 수입을 포함한다.*

[추정] 잔고 0에서 시작해 두 의뢰 목표량만 1대1로 바꾸고 다른 수입과 지출을 전부 빼면 **100 + 250 + 200 + 400 = 950**이다. 첫 추가 알까지 50이 모자란다. 실제로는 조금 더 캐거나 근처 Bloom의 꽃잎을 챙길 수 있다. 예를 들어 G4의 레벨 2 꽃은 주변에서 40을 모으면 터지는 유형이다. 자료상 제한은 20초, 꽃잎 한 장은 최소 꿀 50이다. G4에서 꽃잎을 챙겼는지는 알 수 없다. [기본 배율](https://www.bsswiki.org/wiki/Ability_Rate) · [Bloom 규칙](https://www.bsswiki.org/wiki/Bloom)

### 꿀 1,000을 어디에 쓸까

- **Jar를 650에 사면** 350이 남고 용량은 200에서 750이 된다. 다음 목표 500을 모두 담는 데 필요한 가방 수가 세 개에서 한 개로 줄어든다. [B69 · 01:09](https://www.youtube.com/watch?v=D6CYJq2h24c&t=69s)의 Backpack은 구경한 상품이다. [B72 · 01:12](https://www.youtube.com/watch?v=D6CYJq2h24c&t=72s)에는 Jar 수령과 함께 잔고가 10,500에서 9,850으로 줄고 용량이 750이 된다. 화면 가운데 갈퀴는 다음 열람 상품이다. [가방 표](https://www.bsswiki.org/wiki/Bags)
- **Basic Egg를 1,000에 사면** 잔고는 0이다. 빈칸에 부화시키면 일손이 하나 늘고 첫 문까지 필요한 벌은 네 마리에서 세 마리로 줄어든다. 이때 가방은 여전히 200이다. 같은 자금으로 둘 다 사려면 650이 더 필요하다. [알 가격](https://www.bsswiki.org/wiki/Basic_Egg_Shop) · [5마리 문](https://www.bsswiki.org/wiki/Basic_Bee_Gate)

[![첫 추가 알 구입 후 꿀 0, 다음 가격 2500, 오른쪽 아래 알 한 개 획득 알림](images/egg.jpg)](images/egg.jpg)

*G14 · [알 구입 직후](https://allthings.how/bee-swarm-simulator-beginner-guide-hive-honey-and-black-bear-s-first-quests/). 빨간 구매 불가 문구는 다음 알에 적용된다. 직전 거래 성공은 오른쪽 아래에 작게 남는다.*

> **핵심 인사이트 · 첫 구매 직후에는 새로 할 수 있는 일을 보여 준다.** [해석] 잔고가 0이 된 이용자에게 알을 놓을 칸을 알려 주거나 다음 목표를 한 가방에 담을 수 있다고 알려 주면, 다음 가격만 커지는 경험을 줄일 수 있다.

## 동선과 조작

[![왼쪽 벌집과 오른쪽 일간 꿀 순위판 사이의 길 끝에 노란 느낌표가 있다](images/path.jpg)](images/path.jpg)

*A77 · [FWOG 01:17](https://www.youtube.com/watch?v=i3-eV6o48gM&t=77s). 회색 길을 따라가면 노란 느낌표에 닿는다. 오른쪽의 일간 순위판을 읽으려고 멈추지는 않는다.*

[관찰] 같은 E 키가 [빈 벌집 00:35](https://www.youtube.com/watch?v=qyfbaIMe9Ws&t=35s)에서는 자리 지정, [지정 직후 00:36](https://www.youtube.com/watch?v=qyfbaIMe9Ws&t=36s)에는 꿀 만들기, [곰 앞 01:20](https://www.youtube.com/watch?v=i3-eV6o48gM&t=80s)에서는 대화로 바뀐다. 노란 벌집, 파란 대화 발판, [빨간 상점 입구](https://www.youtube.com/watch?v=D6CYJq2h24c&t=66s)는 서로 다른 행동을 예고한다. 빈자리 위 붉은 화살표는 영상 해설로 분류했다.

[![알을 끌어 놓을 때 아래쪽 일부 벌집 칸에만 초록색 강조가 나타난다](images/hatch.jpg)](images/hatch.jpg)

*C112 · [BubbaTV24 01:52](https://www.youtube.com/watch?v=qyfbaIMe9Ws&t=112s). 아래쪽에 초록색 후보가 보인다. 상단 빈칸은 금색이다. [다른 영상 01:00](https://www.youtube.com/watch?v=D6CYJq2h24c&t=60s)에서는 부화 확인창과 함께 배경이 어두워진다.*

[![의뢰와 가방과 Bloom 게이지 위치를 구분한 화면 구조도](images/hud.svg)](images/hud.svg)

*G4에서 다시 그린 화면 구조. 팬 기록상 [12월 개편](https://www.bsswiki.org/wiki/Updates) 전 배치다. 현재 모바일 버튼 위치는 미확인이다.*

### 가방을 비우는 동안 무엇을 보나

[관찰] C는 용량 3,500 계정이다. [08:06](https://www.youtube.com/watch?v=qyfbaIMe9Ws&t=486s) 3,273에서 붉어진 막대를 보여 준다. [08:11](https://www.youtube.com/watch?v=qyfbaIMe9Ws&t=491s)에 이미 밭 가장자리로 향하고 [08:12](https://www.youtube.com/watch?v=qyfbaIMe9Ws&t=492s) 3,500에 찬다. 꽉 찼다는 경고가 최초 이동을 유발했다고 단정할 수 없다.

[08:16](https://www.youtube.com/watch?v=qyfbaIMe9Ws&t=496s) 파란 시작 버튼이 [08:17](https://www.youtube.com/watch?v=qyfbaIMe9Ws&t=497s) 빨간 중단 버튼으로 바뀐다. [08:19](https://www.youtube.com/watch?v=qyfbaIMe9Ws&t=499s)에도 가방은 가득 차 있다. 버튼이 먼저 입력 결과를 알리고 뒤이어 벌이 날아다니며 꽃가루가 줄어든다.

[![캐릭터와 벌 사이에 금빛 선이 보이고 위의 가방 게이지가 줄어드는 장면](images/convert.jpg)](images/convert.jpg)

*C506 · [08:26](https://www.youtube.com/watch?v=qyfbaIMe9Ws&t=506s). 금빛 선을 따라가면 어떤 벌이 일하는지 보인다. [08:29](https://www.youtube.com/watch?v=qyfbaIMe9Ws&t=509s) 재채집 문구가 떠도 벌은 여전히 움직인다. [08:35](https://www.youtube.com/watch?v=qyfbaIMe9Ws&t=515s)에는 의뢰 목록이 열린다.*

[관찰] 같은 영상의 [00:51](https://www.youtube.com/watch?v=qyfbaIMe9Ws&t=51s)과 [00:57](https://www.youtube.com/watch?v=qyfbaIMe9Ws&t=57s) 모두 가방은 0인데 꿀은 4,681에서 4,825로 늘었다. [해석] **변환 시작, 가방이 빈 순간, 꿀 증가가 끝난 순간, 다음 채집**을 따로 기록해야 대기와 준비를 구분할 수 있다. 잔고가 오른 원인별 기여량은 이 장면만으로 분해할 수 없다.

### 벌이 늘면 발걸음이 바뀐다

[관찰] Hasty Bee의 Haste는 이동속도를 20초간 10% 높이고 최대 10회 중첩된다. Shocked Bee의 Token Link는 다른 Link를 제외한 활성 능력 토큰을 모은다. [Hasty Bee](https://www.bsswiki.org/wiki/Hasty_Bee) · [Shocked Bee](https://www.bsswiki.org/wiki/Shocked_Bee)

[해석] 일일이 줍던 사람이 링크를 향해 방향을 틀면 벌 능력이 경로를 바꾼 것이다. 이 변화는 분당 생산량만 보면 잡히지 않는다. 토큰을 향해 이동한 거리와 획득 직전 포기한 토큰 수를 함께 본다. [설정 문서](https://beeswarmsimulatorwiki.com/wiki/system-page/index.html)는 음악을 꺼도 능력 토큰과 희귀 부화 효과음이 남는다고 설명한다. [미확인] 영상은 무음으로 판독했다. 소리가 복잡한 화면에서 목표를 찾게 하는지는 같은 밀도에서 효과음 유무별 회수율을 비교해야 한다.

## 성장 비용

[추정] 첫 알 하나는 무료, 이후 상점 Basic Egg만 사서 전부 빈칸에 놓는 계산이다. 기본 25칸 이후에는 자리도 산다. 장비·간식·재추첨과 보상 알은 제외했다. 실제 최소 비용이나 플레이 시간으로 읽을 수 없다. [알 단가](https://www.bsswiki.org/wiki/Basic_Egg_Shop) · [벌집 단가](https://www.bsswiki.org/wiki/Hive) · [50행 계산표](explorer.html#csv-10)

|벌 수|알 누적 비용|칸 누적 비용|합계 꿀|달라지는 선택|
|---:|---:|---:|---:|---|
|5|14,458|0|14,458|[거미·대나무·딸기밭](https://www.bsswiki.org/wiki/Basic_Bee_Gate)에 간다|
|10|153,354|0|153,354|[상위 가방](https://www.bsswiki.org/wiki/Bags)과 다음 알을 비교한다|
|20|9,295,289|0|9,295,289|개미 도전에서 부적을 노린다|
|25|50,925,817|0|50,925,817|기본 자리가 가득 찬다|
|28|80,925,817|25,312,500|106,238,317|추가 한 칸 값이 알 한 개 값을 넘는다|
|35|150,925,817|692,323,540|843,249,357|[Spirit Bear와 코코넛 구역](https://www.bsswiki.org/wiki/Windy_Bee_Gate)에 닿는다|
|50|300,925,817|3,421,214,977,088|3,421,515,902,905|마지막 칸만 전체 칸 비용의 63.4%다|

첫 5마리는 1,000 + 2,500 + 4,250 + 6,708이다. 그런데 Q06의 은색 알을 먼저 받아 한 칸을 채우면 네 번째 구입이 빠져 7,750으로 줄어든다. 25마리 기준으로는 상한가인 1,000만을 한 번 덜 낸다. **같은 보상 알의 절감액이 어느 마릿수를 목표로 잡느냐에 따라 달라진다.**

상점에서 21개까지의 합은 20,925,817이고 22번째부터 단가가 1,000만으로 고정된다. 반면 26·27·28번째 칸은 각각 300만, 775만, 14,562,500이다. 35마리는 구입한 알 34개 중 13개가 상한가다. 여기부터 알을 공짜로 받아도 놓을 자리를 구해야 한다.

### 한 칸을 키울지, 새 벌로 바꿀지

[관찰] 간식은 유대치(Bond)를 높인다. 레벨이 적보다 하나 낮을 때마다 일반 공격 명중률이 절반으로 떨어진다는 [유대치 자료](https://www.bsswiki.org/wiki/Bond)를 적용하면 레벨 12 적에게 10·11·12레벨 벌은 각각 25·50·100%다. 특수 능력에는 예외가 있다. 문을 통과해도 전투가 길어질 수 있다.

[관찰] [Royal Jelly](https://www.bsswiki.org/wiki/Royal_Jelly)로 기존 벌을 교체하면 [칸의 레벨과 유대치는 남고](https://www.bsswiki.org/wiki/Hive) Gifted 특성이나 변이는 사라질 수 있다. 상점가는 꿀 25만에서 1만씩 올라 76번째에 100만이다. [추정] 신화 등급 확률을 독립 시행당 1/25,000으로 두면 25,000회 후에도 한 번도 나오지 않을 확률은 (1−1/25,000)의 25,000제곱, 약 36.8%다. 전부 상한가로 사면 250억이다. 내부 난수와 보정은 미검증이며 특정 신화 벌의 성공률은 더 낮을 수 있다.

[해석] 확정 경로가 있으면 실패 뒤의 다음 목표가 남는다. 예컨대 [Petal Wand](https://www.bsswiki.org/wiki/Petal_Wand)는 꿀 15억과 Spirit Petal 1개, Star Jelly 10개, Glitter 25개, Enzymes 75개를 요구한다. 꿀이 충분해도 의뢰와 제작 재료가 남는다. 첫 버전에서는 확정 목표 하나와 필요한 재료의 획득처를 먼저 보여 준다.

## 위험과 협동

[![Vicious Bee 체력 47과 플레이어 주변의 붉은 바닥 원](images/danger.jpg)](images/danger.jpg)

*A728 · [FWOG 12:08](https://www.youtube.com/watch?v=i3-eV6o48gM&t=728s). 벌이 적 가까이에 있고 캐릭터는 붉은 원 밖으로 움직인다. 가방은 15,000/15,000이다.*

[관찰] [12:11](https://www.youtube.com/watch?v=i3-eV6o48gM&t=731s) 적 체력이 23으로 줄고 원이 늘었다. [12:15](https://www.youtube.com/watch?v=i3-eV6o48gM&t=735s) 처치 알림과 Fire Bee 레벨 3, Looker Bee 레벨 4, 꿀 10,900, 침 1개와 **일일 보너스 침 5개**가 따로 표시된다. 알림을 화면 가득 확대하는 것은 편집이다. [12:21](https://www.youtube.com/watch?v=i3-eV6o48gM&t=741s) 허브로 돌아와 [12:30](https://www.youtube.com/watch?v=i3-eV6o48gM&t=750s) 알 획득 두 줄, [12:34](https://www.youtube.com/watch?v=i3-eV6o48gM&t=754s) 희귀 Bomber Bee 카드가 이어진다. 편집 사이의 지출과 가방이 비워진 경위는 알 수 없다.

[해석] 회피에 성공한 긴장감이 레벨 상승과 새 벌의 공개로 이어진다. 짧은 공유 영상은 붉은 원에서 시작해 결과 카드의 ‘주변 꽃도 채집하는 폭탄’까지 보여 주면 다음 밭에서 무엇이 바뀔지 전달할 수 있다. 공유 효과는 측정하지 않았다.

### 실패 뒤 무엇이 남는가

[관찰] [초반 플레이 기록](https://allthings.how/bee-swarm-simulator-beginner-guide-hive-honey-and-black-bear-s-first-quests/)에서는 쓰러지면 미변환 꽃가루를 잃지만 의뢰 진척이 남는다. 체력 25만의 [코코넛 게](https://www.bsswiki.org/wiki/Mobs)는 [밭을 벗어나면 체력이 초기화된다는 사례](https://www.reddit.com/r/BeeSwarmSimulator/comments/1leqfu6)가 있다. 반면 체력 3천만의 [Stump Snail](https://bssdirectory.com/bosses/stump-snail)은 다음 접속에도 피해가 누적된다고 한다. 경계 판정은 미검증이다.

[해석] 체력이 120배인 적도 나눠서 잡을 수 있다면 짧게 접속한 사람이 시도하기 쉽다. 보스 체력을 조절하기 전에 이탈 시 잃을 진척을 보여 주고, 실패 후 같은 날 돌아온 비율과 다음 접속에서 재개한 비율을 나눠 본다.

|활동|진입과 시간|플레이와 복귀|남는 보상|
|---|---|---|---|
|[Ant Challenge](https://www.bsswiki.org/wiki/Ant_Challenge)|20마리 구역, 입장권 1장. 무료 기계 2시간 대기, 10장 이상 보유 시 제한. 별도 구매 10티켓|입장 시 가방 전환. 최대 5분간 채집해 다음 무리를 부르고 회피한다. 사망·이탈·시간 종료로 끝난다|개미 한 마리당 1점. 25·50·100·150점부터 은·금·다이아·최상급 부적. 기존 것 유지 또는 교체|
|[Puffshroom](https://www.bsswiki.org/wiki/Puffshroom)|자연 발생은 매시 15·45분으로 기록. 화분에서도 발생. 최초 버섯에 5분 타이머|근처에서 함께 채집해 게이지를 채운다. 포자가 옆 밭으로 가면 따라가고 끊기면 원래 의뢰로 돌아갈 수 있다|개인 전리품을 직접 회수한다. 티켓·젤리·재료 등. Token Link 제외|
|[Beesmas의 Honey Wreath](https://bssmeta.org/guides/beesmas)|2026년 12월 25일 공개 당시 별도 시즌 의뢰. 종료 시각 미확인|꿀 5,000 제작, 흰 꽃가루 2,500, 꽃잎과 꿀 토큰 각 25, 잎과 눈송이 각 10을 모아 보고|꿀 25,000·티켓 5·Field Dice 3·Royal Jelly 1·눈송이 10. 벌집 성장과 시즌 상점에 사용|

[관찰] 위 시간은 공략 문헌값이다. 같은 서버에서 두 차례 열리는 장면은 확인하지 못했다. 개미 도전은 많이 캘수록 상대할 적도 빨리 온다. 버섯은 [F58 · 00:58](https://www.youtube.com/watch?v=u2vtV3WgIiY&t=58s) 밭 가장자리에서 [01:07](https://www.youtube.com/watch?v=u2vtV3WgIiY&t=67s) 나무 옆으로 화면이 바뀐다. 동일 포자가 옮겨 간 것인지는 불명이다. 다른 방송의 [G103 · 01:43](https://www.youtube.com/watch?v=ZdU-vYRKqps&t=103s)에는 버섯 전리품이, [01:59](https://www.youtube.com/watch?v=ZdU-vYRKqps&t=119s)에는 남은 시간과 가방 포화 알림이 겹친다. 참여 인원별 기여도와 분배식은 화면에서 역산하지 않았다.

## 벌집 조합

**같은 다섯 마리라도 문을 여는 조건과 보너스를 여는 조건은 다르다.** [관찰] 첫 문은 마릿수를 본다. 2026년 12월 공개된 Hive Combos는 종류, 자리와 방향, 때로는 변이까지 맞춰야 한다. 최초 발견 보상과 배치를 유지하는 동안의 효과가 분리된다. [업데이트 이력](https://bssmeta.org/updates) · [조합별 조건과 보상](https://www.bsswiki.org/wiki/Hive_Combos)

[![왼쪽 Emboldening Song 설명에는 Melody가 있고 오른쪽 제작자 자막에는 용량 수치만 적혀 있다](images/combo.jpg)](images/combo.jpg)

*D167 · [Decco BSS 02:47](https://www.youtube.com/watch?v=Dzh5jtGUp40&t=167s). 왼쪽 게임 설명에서 Melody 조건을 읽어야 한다. 오른쪽 요약과 하단 자막은 제작자가 붙였다.*

|조합|추가로 갖춰야 하는 것|지속 효과와 첫 발견 보상|
|---|---|---|
|Basic Squad #191|Basic Bee 다섯 마리를 지정 모양으로 배치|Basic Bee 꽃가루 +20%, Star Jelly 1개|
|Emboldening Song #58|Buoyant·Bumble·Music을 맞춰 배치|Melody가 용량 +25% 부여, Whirligig 5개|
|[Unexpected Surprise #106](https://www.youtube.com/watch?v=Dzh5jtGUp40&t=173s)|Gifted Shy·Buoyant·Gifted Shocked 배치 및 치명타 확률 변이 조건|용량 +20% 등, White Balloon 1개|

[해석] 초반에는 중복 벌을 다른 종류로 교체하고 싶다. 조합이 열리면 약한 벌 하나를 바꾸기 전에 깨질 배열과 사라질 보너스를 확인해야 한다. [Slot-Swapper](https://www.bsswiki.org/wiki/Slot-Swapper)는 레벨과 변이를 유지하면서 두 벌의 자리를 서로 바꾼다. [시즌 가이드](https://bssmeta.org/guides/beesmas)와 위키가 판매처를 다르게 적어 위치는 보류했다.

[추정] 첫 5티켓에서 구매할 때마다 5씩 올라 100에서 멈춘다. 상점에서만 사면 10개가 5 × 55 = 275티켓, 20개가 5 × 210 = 1,050티켓이다. [Tabby Bee](https://beeswarmsimulatorwiki.com/wiki/tabby-bee/)의 500티켓과 비교하면 55%와 210%다. 선물이나 활동 보상으로 받은 물량을 빼야 실제 지출이 된다. 조합 조건 하나를 잘못 읽은 대가가 후반에 더 커진다.

### 푸른 벌집이 가방을 다시 고민하는 이유

[관찰] [Supreme Star Amulet](https://www.bsswiki.org/wiki/Star_Amulet)은 Gifted 40종을 발견한 뒤 기본 추첨에 꿀 100억이 든다. 보유 40마리와 다른 조건이다. [Pop Star](https://www.bsswiki.org/wiki/Pop_Star)가 붙으면 재사용 제한을 지난 뒤 Boost 토큰 30개로 45초간 거품을 터뜨릴 유인이 생긴다. [풍선](https://www.bsswiki.org/wiki/Balloon) 아래에서는 별도 저장 공간을 쓰고 나중에 벌집에서 바꾼다. 특정 조합이 필수이거나 추첨으로 보장된다는 근거는 없다.

[![소나무밭에 푸른 풍선 여러 개와 각 저장량, 능력 토큰, 획득 기록이 겹쳐 보인다](images/late.jpg)](images/late.jpg)

*D427 · [07:07](https://www.youtube.com/watch?v=Dzh5jtGUp40&t=427s). 상단 가방 외에 공중의 개별 게이지도 봐야 한다. [07:13](https://www.youtube.com/watch?v=Dzh5jtGUp40&t=433s)에는 바닥 토큰과 효과가 겹친다.*

> **핵심 인사이트 · 후반에도 “언제 돌아갈까”라는 질문은 남는다.** [해석] 처음에는 가방 하나가 기준이다. 후반에는 풍선에 얼마나 더 넣을지, 남은 효과 시간에 어느 토큰을 밟을지까지 생각하게 된다. 조합을 소개할 때도 다음 채집에서 확인할 변화를 하나씩 보여 주는 편이 낫다.

## 상품과 시간

[확인] Roblox의 [기존 게임패스 API](https://apis.roblox.com/game-passes/v1/universes/601130232/game-passes?passView=Full&pageSize=100)에 남은 네 상품은 모두 판매 꺼짐이며 가격은 비어 있었다. 무료 가격으로 계산할 수 없다. [관찰] [상점 기록](https://www.bsswiki.org/wiki/Robux_Shop)은 Shop 탭에서 거래 가능한 교환권을 별도로 설명한다. 아래 가격은 문헌상 Robux다. 지역별 결제 화면, 추천 팝업 조건과 실판매량은 미확인이다.

|ID|교환권|Robux|실제로 달라지는 구간|
|---|---|---:|---|
|P01|×2 Convert Speed|250|벌집에서 변환하는 속도|
|P02|×2 Bee Gather|400|벌이 직접 채집하는 몫|
|P03|Cub Buddy|600|토큰 회수와 간헐적 선물|
|P04|Bear Bee|800|변신 중 꽃가루 2배|
|P05|Ticket|400|100티켓으로 교환, 하루 한 장 사용|

[추정] 한 왕복 100초 중 변환이 20초이고 그 시간만 절반으로 줄어든다면 다음 왕복은 90초다. 같은 양을 버는 조건에서 시간당 증가율은 100 ÷ 90 − 1, 약 **11.1%**다. 이동이 길거나 변환 중 다음 의뢰를 고르던 사람은 체감이 더 작을 수 있다. 실제 효율을 알려면 가방을 비우기만 기다린 시간을 따로 재야 한다.

[관찰] [Beesmas 공개 당시 안내](https://bssmeta.org/guides/beesmas)와 [상점 대조표](https://www.bsswiki.com/wiki/shops/robux-shop)는 시즌 4종을 400·800·1,700·4,500 Robux로 기록한다. 단순 합은 7,400이다. 첫 묶음에는 자리 교환 도구 5개, 최고가에는 신화 벌 선택 알과 티켓 1,500 등이 포함된다. Snowy Starlight는 공개판 기록의 Star Egg를 사용했다. 테스트판 구성과 구분했다. [상품별 구성 및 기존 패스 ID](explorer.html#csv-11)

[해석] 교환권은 기다리는 시간, 시즌 묶음은 성장 재료와 배치 실험 비용에 영향을 준다. 무료 획득만으로도 배치 실수를 고칠 수 있는지 먼저 본다. 잘못된 칸을 알려 주지 않은 상태에서 교환 상품을 권하면 조작 혼란과 구매 의향을 구분하기 어렵다.

## 시장과 유저

[확인] 2027년 1월 1일 11:40:44 UTC 기준 누적 방문 4,905,923,969회, 동시 접속 215,872명, 즐겨찾기 6,674,637건, 서버 정원 6명이다. 긍정 3,118,870표를 전체 3,259,838표로 나누면 95.68%다. [Roblox 경험 정보](https://games.roblox.com/v1/games?universeIds=601130232) · [투표](https://games.roblox.com/v1/games/votes?universeIds=601130232)

2018년 3월 21일 생성된 게임이다. [Roblox의 2024년 Winter Spotlight](https://about.roblox.com/newsroom/2024/12/roblox-winter-spotlight)는 Bee Bear와 선물을 배달하고 산을 꾸미는 시즌 참여를 소개했다. [2026년 팬 기록](https://bssmeta.org/updates)은 12월 25일 Beesmas와 조합 도입을 함께 기록했다. 시즌 중 단일 접속 표본을 평시 규모로 놓거나 조합 출시 효과로 돌릴 수 없다.

|공식 Hive Combo 배지|발견 조건|누적 지급 건수|
|---|---:|---:|
|Cadet|5종|405,898|
|Hotshot|20종|136,112|
|Ace|50종|50,977|
|Master|100종|4,930|
|Grandmaster|200종|41|

[확인] [공식 배지 목록](https://badges.roblox.com/v1/universes/601130232/badges?limit=100&sortOrder=Desc)에서 12월 23일 생성된 배지의 지급 건수를 1월 1일 11:41 UTC에 읽었다. 200종 목표가 확인된다. 전체 **204종**은 [팬 집계](https://bssmeta.org/guides/hive-combos)다. 배지 생성일과 패치 공개일은 구분했다. 20종 지급 건수는 5종 건수의 33.5%지만, 같은 날 시작한 계정을 추적하지 않았으므로 전환율이나 이탈률을 알 수 없다. [지급 건수 및 꿀 배지 대조](explorer.html#csv-12)

### 함께 하는 편이 유리한가

[관찰] [일간 꿀 순위판](https://www.youtube.com/watch?v=i3-eV6o48gM&t=77s)과 [누적 순위판](https://www.youtube.com/watch?v=i3-eV6o48gM&t=741s)은 출발 동선에 있다. [순위표 문서](https://www.bsswiki.org/wiki/Leaderboards)는 일부 일간 상위 100명에 티켓 보상을 기록한다. 각 판의 실제 지급액과 초기화 시각은 미확인이다. 친구끼리 기록을 비교하는 장면도 확인하지 못했다. 같은 서버에서는 [이웃의 큰 벌집과 작은 내 벌집](https://www.youtube.com/watch?v=qyfbaIMe9Ws&t=36s)이 화면에 함께 잡혀 성장 차이를 볼 수 있다.

지난 시즌 Stick Bug 의뢰에서는 [혼자 도는 편이 좋다는 조언](https://www.reddit.com/r/BeeSwarmSimulator/comments/1qayap8/)과 [친구와 토템과 보스 토큰을 나누라는 조언](https://www.reddit.com/r/BeeSwarmSimulator/comments/1rl3mgx/)이 공존했다. 함께 잡으면 빨라도 내 몫을 놓칠 수 있다는 걱정이다. 이 경험을 현재 Puffshroom의 개인 보상 규칙으로 옮겨 해석하지 않았다.

### 돌아올 이유와 그만둘 이유

- **손으로 하는 재미와 반복 부담.** [2026년 1월 대화](https://www.reddit.com/r/BeeSwarmSimulator/comments/1qns1ef/)에는 직접 움직이는 편을 선호하는 사람과 자동화 없이 뒤처진다는 사람이 함께 등장한다. [12월 3일 글](https://www.reddit.com/r/BeeSwarmSimulator/comments/1ybjkuu/)에는 편의 개선에 돌아왔다가 장기 진행 부담을 느낀 사례가 있다. 접속 시간이 길어도 선택을 자주 한다고 볼 수 없다.
- **조합을 만들었는지, 만들면 무엇이 좋은지.** 12월 26일 [자리 이동 후에도 활성화되지 않았다는 질문](https://www.reddit.com/r/BeeSwarmSimulator/comments/1ytn8bv/)과 [조합을 늘려도 꿀 증가를 체감하지 못했다는 글](https://www.reddit.com/r/BeeSwarmSimulator/comments/1ytoo1i/)은 서로 다른 문제다. 전자는 조건 안내, 후자는 같은 밭에서 발동 전후의 변화 표시를 시험할 근거다.
- **기존 공략이 뒤집히는 재미.** [12월 말 토론](https://www.reddit.com/r/BeeSwarmSimulator/comments/1ywym6i/)에는 이른 시점부터 빨간 벌에 집중하는 선택과 시즌 스티커 과제에 대한 피로가 함께 보인다. 정답 조합이나 다수 의견을 판정할 표본은 아니다. [의도적으로 상반된 사례를 고른 7개 글](explorer.html#csv-16)

### 경쟁작과 같은 순간을 비교하면

[확인] [Pet Simulator 99의 Hatch Wars](https://www.biggames.io/post/pet-simulator-99-update-96)에서는 빛나는 원을 눌러 행운을 높이고 부화한 펫의 희귀도로 보스와 겨룬다. 승리하면 다음 구역으로 간다. 이 한정 모드에서 새 펫은 곧 대결 결과다. [해석] Bee Swarm에서는 새 벌이 낮은 등급이어도 5마리 문을 열거나 기존 배열의 빈자리를 메울 수 있다. 뽑은 직후 내다볼 쓰임이 더 많다.

[확인] [Grow a Garden](https://www.roblox.com/games/126884695634066/Grow-a-Garden)은 씨앗 재입고와 접속하지 않은 동안 자란 작물 수확을 소개한다. [해석] 돌아온 사람이 곧바로 수확 대상을 보듯이, Bee Swarm식 진행에는 마지막으로 하던 의뢰와 다음에 갈 밭을 보여 주는 복귀 화면을 시험할 가치가 있다. 두 작품의 매출이나 잔존율 우위를 추정하지 않았다.

## 개발 순서

[해석] **채집 → 의뢰 진척과 가방 증가 → 보고와 변환 → 지출 → 같은 밭에서 차이 확인**을 먼저 완성한다. 이 흐름이 작동하면 이동 경로를 바꾸는 능력 토큰 하나와 벌 수로 여는 문 하나를 더한다. 배치와 협동은 그 다음 단계다.

|순서|누구에게 무엇을 바꿀까|성공 지표|함께 지킬 조건|
|---|---|---|---|
|P0 첫 구매|신규 계정이 처음 꿀 1,000에 도달했을 때 가격만 표시하거나, 다음 의뢰의 가방 수와 문까지 남은 벌 수도 표시|배정된 계정 중 10분 내 구매하고 꽃가루 1개 이상 다시 모은 비율|미구매 종료율과 첫 5마리 도달 시간. 구매 상품별 편중 확인|
|P1 토큰|첫 능력 벌 부화 후 현재 표시와 만료 직전 테두리 강조 비교|첫 20개 능력 토큰 중 만료 전 회수 비율|채집 중단 시간과 화면이 복잡한 기기의 프레임 저하|
|P1 배치|첫 조합 메뉴 열람 때 목록만 제공하거나, 이동 전 부족한 종류·변이와 깨질 조합 표시|배정 후 10분 내 새 조합을 한 개 이상 발견한 계정 비율|발견당 교환 도구 소비와 실패 60초 안에 종료한 비율|
|P2 협동|서버별로 동일한 총 보상 안에서 기여자 최소 몫 유무 비교|기여 후 아무것도 못 받은 비율과 24시간 안에 같은 두 사람이 재참여한 비율|시간당 총지급량과 솔로 참여율|

무작위 배정 전에 코드·시즌 유입 여부, 기기와 보유 벌 수를 기록한다. 첫 구매 실험은 이미 가방이나 알을 산 사람을 따로 집계한다. 토큰 20개를 보기 전에 나간 사람의 노출 수도 남긴다. 함께 플레이하는 실험은 같은 서버에 두 조건을 섞지 않는다.

[추정] 첫 실험의 주지표가 40%라고 가정하면 43%와의 3%p 차이를 양측 5% 유의수준과 검정력 80%에서 비교하는 데 독립 계정 기준 한 집단에 약 4,230명이 필요하다. 두 비율의 정규근사 계획값이다. 실제 사전 표본으로 다시 산정한다. 95% 신뢰구간 하한이 0을 넘고 미구매 종료율이 1%p 이상 악화되지 않을 때 확대하는 기준을 제안한다. 서버 실험에는 이 표본 크기를 그대로 쓰지 않는다.

**보류를 푸는 조건**은 분명하다. 상품 실험은 변환 대기가 실제 종료와 겹치는지 확인한 뒤 시작한다. 순위 보상은 개인 최고 기록만 보여 주는 조건과 비교해 하위권 재도전이 줄지 않을 때 검토한다. 조합 수를 늘리기 전에 실패한 사람이 어느 조건을 고쳐야 할지 설명할 수 있는지 확인한다.

## Reference

[공식 페이지](https://www.roblox.com/games/1537690962/Bee-Swarm-Simulator) · Onett · Place 1537690962 · [Universe 601130232](https://apis.roblox.com/universes/v1/places/1537690962/universe) · 조사일 2027-01-01 UTC. [경험 API](https://games.roblox.com/v1/games?universeIds=601130232)의 갱신 시각은 이날 06:33 UTC다. 특정 기능 출시 시각이나 클라이언트 빌드 번호는 알 수 없다.

- **[확인]** Roblox 공식 설명·API와 비교작 개발사 발표. **[관찰]** 아래 영상의 화면, 기사, 팬 문서, 커뮤니티 게시물. 팬 문서는 서로 같은 자료를 인용할 수 있다. **[추정]** 공개 수치에 조건을 둔 계산. **[해석]** 설계 판단과 실험 제안. **[미확인]** 직접 플레이·결제, 음향, 현재 모바일 조작, 내부 확률, 매출·잔존율, 개별 이용자의 이탈 원인. 최신 개발자 Discord 공지 원문은 확보하지 못했다.
- **영상 표본**은 [A FWOG](https://www.youtube.com/watch?v=i3-eV6o48gM), [B VitaminSleepy](https://www.youtube.com/watch?v=D6CYJq2h24c), [C BubbaTV24](https://www.youtube.com/watch?v=qyfbaIMe9Ws), [D Decco BSS](https://www.youtube.com/watch?v=Dzh5jtGUp40), [F LusionBSS](https://www.youtube.com/watch?v=u2vtV3WgIiY), [G Banana](https://www.youtube.com/watch?v=ZdU-vYRKqps)다. 원본 시작을 00:00으로 놓고 장면을 선별 판독했다. 재생 시각은 초 미만을 버렸다. 초반 A·B·C와 버섯 F·G는 2026년 12월 조합 개편 전 자료다. D는 개편 뒤 해설이며 제작자의 시간당 수익 주장을 성과로 쓰지 않았다.
- **교차 검증**은 게임 기획, 화면·동선·연출, 경제·상품, 시장·행동 담당의 자료를 모아 별도 QA에서 장면과 합계를 다시 확인하는 방식으로 진행했다. 가방 0과 정산 완료를 나눴고, 35마리 계산에 필요한 상점 알을 34개로 검산했다. 본문의 사진은 해설을 위한 장면 인용이고 도식 세 장은 관찰을 재구성했다.
- **원자료**는 [영상](data/01-timeline.csv) · [성장](data/02-growth.csv) · [상품](data/03-products.csv) · [공식 수치](data/04-roblox.csv) · [의뢰](data/05-quests.csv) · [시스템](data/06-systems.csv) · [장면별 출처](data/07-scenes.csv) · [유저 반응](data/08-reactions.csv)이다. [데이터 탐색기](explorer.html#all)에서 A109, H35, P01 등의 ID를 검색하면 해당 출처와 본문으로 이동할 수 있다.
