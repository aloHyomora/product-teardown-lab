# Steal An Egg

무거운 알을 들면 느려진다. 빈손으로는 쉽게 닿았던 둥지에서 어떤 알을 골라야 살아 돌아올까? 이 판단이 속도를 더 키울 이유가 된다.

> **핵심 인사이트 · 결론**
> [해석] 한 번의 성공을 두 번에 나눠 보여준다. 안전선을 넘으면 추격이 끝나고, 기지에서 알을 깨면 펫의 가치가 드러난다. 다음 도전의 목표는 방금 포기한 큰 알이다.

| 결정 | 첫 버전에서 확인할 행동 |
|---|---|
| **먼저 만들 것** | 가까운 둥지와 먼 둥지에 가벼운 알과 무거운 알을 둔다. 첫 귀환 후 펫 수입으로 훈련한 사람이 같은 둥지에서 더 무거운 알에 도전하는지 본다. |
| **비교 실험할 것** | 도주 전에 펫을 보여주는 경우와 귀환 후 공개하는 경우를 비교한다. 보상과 경로는 고정한다. |
| **보류할 것** | 초보자 공격, 전 서버 순위 보상, 유료 대기 단축. 먼저 수호자에게 잡힌 사람이 다음에 무엇을 바꿀지 이해하는지 확인한다. |

![추격 중 상단 RUN 경고와 화면 가장자리의 붉은색, 아래쪽 Drop 버튼](images/run.png)

*그림 1 · [관찰] 알을 든 순간의 화면. 위에는 달리라는 경고, 아래에는 직접 내려놓을 선택지가 있다. 가운데는 돌아갈 길을 볼 수 있도록 비웠다.* [All Things How · 2026년 11월](https://allthings.how/steal-an-egg-how-to-make-fast-progress-with-egg-runs-and-speed-training/)

[확인] [Roblox 원작](https://www.roblox.com/games/107778070777162/Steal-An-Egg) · and Collect Rare Pets · Place 107778070777162 · Universe 10563114921 · 2027년 1월 1일 한국 시각 조사. [데이터 탐색기](explorer.html)에서 아래 관찰 번호를 검색할 수 있다.

**추가 분석에서 더해진 판단**

- [A1. 유저 연령대와 커뮤니티 운영](#a1-유저-연령대와-커뮤니티-운영) · 매주 일요일 0시로 시각을 고정해 행사마다 수백만 건의 알림 신청을 받는다. 예고한 곳에 연기 소식도 함께 알리는 원칙을 더한다.

## 1. 게임 개요와 시장 성과

### 월별 동시 접속

[관찰] RoStats는 표본이 있는 날의 평균 동시 접속자 수를 다시 월별로 평균한다. [공식 API](https://games.roblox.com/v1/games?universeIds=10563114921)의 조사 표본은 누적 방문 14,500,781,954회, 접속 716,422명이다. 누적 방문에는 반복 접속이 포함될 수 있다.

| 2026년 | 월평균 동접 | 월 최고 동접 | 평균 기준 순위 |
|---|---:|---:|---:|
| [10월](https://rostats.io/charts/2026-10) | 1,341,295명 | 12,443,225명 | 1위 |
| [11월](https://rostats.io/charts/2026-11) | 793,987명 | 7,622,107명 | 1위 |
| [12월](https://rostats.io/charts/2026-12) | 679,411명 | 6,275,619명 | 2위 |

[추정] 10월에서 12월까지 월평균은 49.35% 줄었고, 12월 최고치는 그달 평균의 9.24배다. [Rolimon’s](https://www.rolimons.com/game/107778070777162)와 [RoStats](https://rostats.io/games/10563114921)가 집계한 역대 최고치는 9월 19일 14,293,524명과 14,313,917명으로 20,393명 다르다. L05의 Sammy 방문 공지와 날짜는 겹치지만 그 행사가 기록을 만들었는지는 알 수 없다. 동접 변화로 개인별 잔존율을 계산할 수 없다.

## 2. 핵심 재미와 반복 루프

### 갈 때와 돌아올 때

[관찰] 처음에는 닭이 지키는 숲에 들어간다. 자는 동물 옆에서 알을 집고, 뒤돌아 추격을 피해 안전선까지 달린다. 울타리 안에 알을 놓고 성장시키면 부화시킬 수 있다. 펫이 돈을 벌기 시작하면 그 돈으로 러닝머신을 개선하고, 걸음마다 속도를 얻는다. [초보 안내](https://stealanegghub.wiki/guide/beginners/) · [경로와 안전선](https://allthings.how/steal-an-egg-how-to-make-fast-progress-with-egg-runs-and-speed-training/)

![기지에서 숲과 호수를 거쳐 사막으로 가는 경로와 귀환 후 선택을 재구성한 그림](images/route.svg)

*그림 2 · [해석] 초반 네 공간의 순서와 이동 방향을 재구성했다. 실제 거리 비율은 생략했다.*

**표지판을 넘었다고 성공한 것은 아니다.** [관찰] 아래 화면의 플레이어는 속도 10M으로 18M 권장 표지 앞에 있다. 같은 기사에는 13.8M으로 둥지까지 갔다가 티렉스에게 잡힌 별도 사례가 나온다. [8월 공략](https://bloxodes.com/articles/steal-an-egg-beginners-guide)은 17M을 적었다. [11월 표지](https://allthings.how/steal-an-egg-how-to-make-fast-progress-with-egg-runs-and-speed-training/)와 [12월 표](https://www.gamesnews.gg/guides/steal-an-egg-guide-biomes-speed-fuse-machine-mutations)가 가리키는 18M을 비교 기준으로 채택했다. 실제 입장 차단 여부는 지역별로 검증해야 한다.

![현재 속도 10M과 티렉스 둥지 앞 18M recommended 표지](images/sign.jpg)

*그림 4 · [관찰] 현재 속도와 권장치의 위치를 함께 보자. 표지에 도달한 장면만으로 운반 성공을 판정할 수 없다.* [All Things How](https://allthings.how/steal-an-egg-how-to-make-fast-progress-with-egg-runs-and-speed-training/)

| 상황 | 관찰한 규칙과 실패 | 다음에 바꿀 선택 [해석] |
|---|---|---|
| 처음 온 구역 | 알 무게가 늘면 복귀가 느려진다. 수호자에게 붙잡히면 운반이 중단된다. | 작은 알로 돌아와 추격 간격을 파악한다. |
| 희귀 알에 사람들이 모임 | 다른 유저의 방망이나 함정으로 이동이 끊길 수 있다. | 직선으로 달릴지, 사람이 없는 쪽으로 돌아갈지 고른다. |
| 알 교체가 가까움 | 공략은 갱신 전 남은 시간을 확인하라고 한다. | 이번에는 가까운 곳으로 가거나 다음 갱신 직후 출발한다. |
| 기지 도착 | 안전선을 넘은 뒤에도 내 우리를 찾고 빈자리에 놓아야 한다. | 출발 전에 빈칸을 확인한다. 도착과 배치 실패를 따로 기록한다. |

자료는 [무게와 우회](https://games.gg/steal-an-egg/guides/how-to-get-big-eggs-in-steal-an-egg-on-roblox/), [방해 도구](https://bloxodes.com/articles/steal-an-egg-beginners-guide), [우리와 장착](https://mmorocks.com/games/steal-an-egg/beginners-guide/)을 대조했다. [미확인] 갱신 때 이미 든 알의 처리, 방해 후 재획득 유예, 기지 펫 영구 강탈 여부는 판단을 유보했다.

## 3. 첫 플레이

### 도감이 바꾸는 훈련량

[관찰] 같은 종을 또 얻으면 더 좋은 개체를 남길 수 있다. 처음 얻은 종은 도감에서 돈과 속도까지 한 번 받는다. [도감 공략](https://timesaver.gg/blog/steal-an-egg-index)은 같은 종의 다른 변이가 새 칸을 채우지 않는다고 설명한다. [닭](https://www.game.guide/steal-an-egg/pets/chicken)과 [개](https://www.game.guide/steal-an-egg/pets/dog)의 첫 배치 수치와 도감 보상을 한 번씩만 계산했다.

![호수 도감 2/8과 개구리, 새끼 오리, 실루엣 여섯 개, 방망이와 일괄 수령](images/egg-lake.jpg)

*그림 5 · [관찰] Lake의 2/8과 아래쪽 Claim All (17)은 다른 수치다. 오른쪽은 미발견 종을 선택한 상태라 보상을 개구리나 오리에게 붙일 수 없다.* [Timesaver · 2026년 10월](https://timesaver.gg/blog/steal-an-egg-index)

| 기본 개체 | 성장 시간 | 초당 수입 | 최초 수령 Cash | 최초 수령 Speed |
|---|---:|---:|---:|---:|
| Chicken | 10초 | $1 | $100 | +420 |
| Dog | 15초 | $2 | $200 | +460 |

![도감 보상이 없으면 450걸음, 닭을 처음 수령하면 240걸음, 닭과 개를 수령하면 10걸음](images/steps.svg)

*그림 6 · [추정] 남은 걸음은 (목표 속도 − 이미 받은 속도)를 걸음당 증가량으로 나눠 올린 값이다. 음수면 0으로 둔다.* [훈련 수치](https://www.gamesnews.gg/guides/steal-an-egg-guide-biomes-speed-fuse-machine-mutations)

**두 번째 알에서 무엇이 나오는지가 중요하다.** [추정] 닭을 두 번 얻고 최초 보상만 받으면 (900−420)÷2 = 240걸음이 남는다. 두 번째가 첫 개라면 (900−420−460)÷2 = 10걸음이다. 알 속 종을 미리 고를 수 있다고 가정하지 않았다. 두 결과의 차이인 230걸음은 부화 운과 도감 수령이 만든 차이다. 훈련기 이용 가능, 속도 0 출발, 이동 중 획득분과 무료 선물 제외 조건이다.

[해석] 신규 유저가 훈련을 오래 했다고 훈련 자체를 즐겼다고 단정하면 안 된다. 중복 부화자와 도감 미수령자가 섞인다. [무료 선물 공략](https://rbxpedia.com/steal-an-egg/eggs/free-eggs/)의 +10,000 Speed까지 수령했다면 사막 표지에 바로 닿는다. 해당 선물의 현행 지급 여부는 별도 확인이 필요하다.

> **미조사** · 신규 계정의 첫 접속부터 첫 부화까지 이어지는 무편집 기록.

## 4. 화면·공간·연출

### 알을 집는 입력

![잠든 고래 옆의 알 위에 흰 E 원형 게이지가 떠 있다](images/hold.jpg)

*그림 3 · [관찰] 고래가 지키는 바다 구역. 왼쪽 아래 속도는 13.7M이다. PC 화면의 원형 입력 표시가 끝나면 추격에 대비해야 한다. 그림 1과 별도 표본이다.* [입력 장면](https://allthings.how/steal-an-egg-how-to-make-fast-progress-with-egg-runs-and-speed-training/)

### 영상으로 본 보상 순서

[관찰] 서로 다른 제작자 세 명의 원본 영상에서 아래 시점을 직접 확인했다. 초반 두 편은 훈련으로 넘어가는 순간을, 숙련 계정은 부화 후 무엇을 보는지 보여준다. 각 시각은 편집된 영상의 경과 시간이다.

| 관찰 | 영상에서 보이는 변화 | 판단의 한계 |
|---|---|---|
| A01–02 · JONA G. [00:40](https://www.youtube.com/watch?v=In3KKjPwVKM&t=40s) → [00:50](https://www.youtube.com/watch?v=In3KKjPwVKM&t=50s) | Golden Dog의 $19/s와 훈련 안내가 한 화면에 뜬다. 러닝머신에 올라가자 신발과 +2가 반복된다. | 개 한 마리의 표본이다. 일반 개의 기본 수입과 다르다. |
| A03–05 · [01:01](https://www.youtube.com/watch?v=In3KKjPwVKM&t=61s) → [01:18](https://www.youtube.com/watch?v=In3KKjPwVKM&t=78s) → [01:24](https://www.youtube.com/watch?v=In3KKjPwVKM&t=84s) | 잠든 백조 옆의 E 입력, 기지의 $15K 업그레이드판, 외형이 바뀐 기계의 +5 순으로 보인다. | 편집 구간에 생긴 잔액 변화 전체를 한 번의 귀환에 귀속할 수 없다. |
| B01–03 · BlackCarnageX [01:36](https://www.youtube.com/watch?v=DAZGbtOYD0w&t=96s) → [02:02](https://www.youtube.com/watch?v=DAZGbtOYD0w&t=122s) → [02:11](https://www.youtube.com/watch?v=DAZGbtOYD0w&t=131s) | 검은 껍질 조각 사이에 금빛 동물이 나타난다. 이후 훈련 중 +2와 성장 가속 제안, 기계 옆 느낌표와 $15K가 보인다. | 얼굴 화면이 일부 메뉴를 가린다. 버튼 노출만 확인했다. |
| C01–02 · KroBlox [01:46](https://www.youtube.com/watch?v=4eu0K2QTLVA&t=106s) → [01:51](https://www.youtube.com/watch?v=4eu0K2QTLVA&t=111s) | 거대한 펫의 $148M/s와 서버 명단이 보인다. 합성기 0/3과 판매대가 인접해 있다. | 합성 성공이나 서버 전체의 수익 분포를 보여주는 장면은 아니다. |
| C03–05 · [02:05](https://www.youtube.com/watch?v=4eu0K2QTLVA&t=125s) → [02:10](https://www.youtube.com/watch?v=4eu0K2QTLVA&t=130s) → [02:15](https://www.youtube.com/watch?v=4eu0K2QTLVA&t=135s) | 알에 다가가면 E와 Hatch가 겹쳐 뜬다. 조각이 흩어진 자리에 푸른 사슴이 보이고, 울타리 밖에서 Stag와 $317M/s를 확인한다. | 5초 간격으로 살핀 장면이다. 입력 잠금이 풀린 프레임이나 동일 개체의 연속성은 미확인이다. |

[해석] 추격 장면의 질문은 “저 선까지 갈까?”이고, 부화 장면의 질문은 “이 펫이 얼마를 벌까?”다. 긴 길과 좁아지는 추격 간격을 한 장면에 담고 이어서 껍질이 깨지며 수입이 드러나는 순간을 보여주면, 짧은 영상에서도 무엇을 얻었는지 설명할 수 있다. 실제 공유율은 알 수 없다.

[관찰] [A의 00:25](https://www.youtube.com/watch?v=In3KKjPwVKM&t=25s)에 보이는 좌우 비교와 화살표는 제작자 편집이다. [추격 공략](https://allthings.how/steal-an-egg-how-to-make-fast-progress-with-egg-runs-and-speed-training/)은 사이렌을 언급한다. [미확인] 세 영상에서 게임 원음과 편집 음향을 분리하지 못해 효과음의 시점과 길이는 판단하지 않았다.

## 5. 성장과 경제

### 성장과 합성

[관찰] 펫이 벌어들인 Cash는 훈련 효율과 수입을 늘릴 자리에 쓰인다. 러닝머신을 사도 실제로 올라가야 걸음당 보상이 생긴다. [장비 표](https://www.gamesnews.gg/guides/steal-an-egg-guide-biomes-speed-fuse-machine-mutations)와 [A05](https://www.youtube.com/watch?v=In3KKjPwVKM&t=84s)의 +5, 다음 단계 $250K가 일치한다.

| 장비 | 표기 비용 | 걸음당 Speed | 0에서 900까지 [추정] |
|---|---:|---:|---:|
| 기본 | 무료 | 2 | 450걸음 |
| 기본과 Grey Trail | $100 | 2 × 1.5 | 300걸음 |
| Sci-Fi | $15,000 | 5 | 180걸음 |
| Flame | $250,000 | 12 | 75걸음 |

[추정] 장비가 준비된 상태에서 다른 보상 없이 계산했다. 트레일은 12월 공략의 훈련 배수를 적용했다. 필드에서 실제 이동 속도도 높이는지는 [9월 공략](https://allthings.how/steal-an-egg-how-to-get-max-speed-fast-on-a-new-account/)과 설명이 달라 실험이 필요하다.

![활성 펫 13마리와 장착 한 칸에 500B, Bronto 세 마리의 서로 다른 초당 수입](images/equip.png)

*그림 7 · [관찰] 장착 한도 13/13과 한 칸 추가 비용 $500B. 한 계정의 상태로, 모든 단계의 가격을 뜻하지 않는다.* [MMORocks · 2026년 10월](https://mmorocks.com/games/steal-an-egg/beginners-guide/)

**세 마리를 합치기 전에 무엇을 잃는가?** [추정] 그림의 Bronto 세 마리가 벌던 수입은 1.6 + 1.4 + 1.3 = 초당 $4.3M이다. [동종 세 마리와 비용을 넣고 한 알을 받는 방식](https://games.gg/steal-an-egg/guides/how-to-get-big-eggs-in-steal-an-egg-on-roblox/)이라면, 새 펫과 빈자리에 채울 두 마리의 수입 합계가 이 금액을 넘어야 시간당 손실을 줄일 수 있다. 수수료와 성장 대기 중 잃는 수입까지 회수하려면 더 오래 걸린다. 실제로 이 세 마리를 합친 장면은 확인하지 않았다.

[관찰] [개체 비교 사례](https://allthings.how/how-to-get-the-biggest-eggs-in-steal-an-egg-server-hopping/)에서 약 800만 kg인 Bronto는 초당 $37.3M, 더 작은 Secret T-Rex는 $179M이었다. 전자 네 마리도 $149.2M이다. [해석] 무게는 운반 난도를 짐작하게 한다. 종이 다른 펫의 수입은 부화 후 다시 비교해야 한다.

## 6. 수익화

### 무료와 유료 선택

[확인] [공식 패스 목록](https://apis.roblox.com/game-passes/v1/universes/10563114921/game-passes?pageSize=100&passView=Full)의 두 항목은 조사일에 판매 중이었다. 가격 단위는 Robux다. 게임 안에서 벌어들이는 Cash와 구분한다.

| 상품 | 가격 | 바뀌는 과정 | 대안과 한계 |
|---|---:|---|---|
| [X2 MONEY!](https://www.rolimons.com/gamepass/1935039424) | 299 | 돈 수입 2배 | 펫 교체와 장착 확장으로도 수입을 늘린다. 도감 일회 보상 적용은 미확인이다. |
| [X2 GROWTH SPEED!](https://www.rolimons.com/gamepass/1931468161) | 467 | 알 성장 속도 2배 | 기다리는 동안 훈련할 수 있다. 단독 선형 적용이면 300초가 150초로 줄지만 운반 시간은 별개다. |

![기지 알 위에 14분 59초와 E Skip Growth가 겹쳐 있다](images/egg-skip.jpg)

*그림 8 · [관찰] 대기를 처음 체감하는 알 바로 위에 건너뛰기 선택지가 있다. 이 화면에는 결제 금액이 없다.* [All Things How · 2026년 9월](https://allthings.how/steal-an-egg-how-to-get-max-speed-fast-on-a-new-account/)

![훈련 중 신발 +700과 하단 Watch Now 알 성장 두 배 5분 제안](images/watch.jpg)

*그림 9 · [관찰] 좌측 속도 제안과 하단 알 성장 2배 5분 시청 제안이 동시에 보인다. 가운데 +700은 훈련 보상이다.* [11월 장면](https://allthings.how/steal-an-egg-how-to-make-fast-progress-with-egg-runs-and-speed-training/) · [다른 계정 02:02](https://www.youtube.com/watch?v=DAZGbtOYD0w&t=122s)

[해석] 알이 자라기를 기다리는 동안 훈련하면 기다림에도 보상이 생긴다. 이때 부화를 앞당기면 다음 도전까지 필요한 훈련을 덜 하고 떠날 수도 있다. 가속 실험에서는 부화 시간과 함께 다음 귀환 성공률을 본다. [미확인] 시청 완료 보상, 배수 중첩, 국가별 실구매가, 소비성 상품 전수와 매출은 공개 패스 목록으로 알 수 없다.

## 7. 유저 이해

### 방해, 정체, 짧은 방문에 관한 말

- [관찰] [한 토론의 상반된 경험](https://www.reddit.com/r/StealAnEggRoblox/comments/1whrh1n/why_are_the_players_here_so_greedy/)에서 글쓴이는 반복 타격 때문에 Divine 알을 얻지 못했다고 했다. 반대로 한 고속 유저는 후반 알을 초입까지 가져다준다고 했다. 공격을 전부 없애거나 초보와 숙련자를 완전히 분리하면 서로 돕는 장면까지 줄 수 있다.
- [관찰] [중반 정체를 호소한 글](https://www.reddit.com/r/StealAnEggRoblox/comments/1yfs5fk/quitting_steal_an_egg_because_midgame_progression/)은 콘텐츠가 열려도 필요 재료를 구하기 어렵다고 지적했다. 글쓴이는 며칠 뒤 돌아오겠다고도 했다. 불만을 영구 이탈로 집계할 수 없는 사례다.
- [관찰] [크리스마스 광산 후기](https://www.reddit.com/r/StealAnEggRoblox/comments/1ykvvxe/im_really_enjoying_the_christmas_update/)에서는 공부하다 30분마다 들르는 즐거움과 숙련자에게 낮은 수입이 함께 언급됐다. 이 간격은 개인 습관이다.
- [관찰] [영상의 서버 명단](https://www.youtube.com/watch?v=4eu0K2QTLVA&t=106s)에는 돈과 속도가 보인다. [순위에 관한 이용자 대화](https://www.reddit.com/r/StealAnEggRoblox/comments/1yszcj9/got_this_crazy_egg_during_the_first_christmas/)에는 수입 패스가 없어 어렵다는 의견이 있다. [미확인] 전 서버 순위의 집계식과 지급 보상은 확인하지 못했다.

**이어서 볼 추가 분석** · [A1. 유저 연령대와 커뮤니티 운영](#a1-유저-연령대와-커뮤니티-운영)

> **미조사** · 이 게임의 유저 연령 비율과 숏폼에서 실제로 퍼진 장면. 위 발언만으로는 나이를 알 수 없다.

## 8. 소셜과 커뮤니티 운영

### 경쟁과 협력

[확인] [공식 정보](https://games.roblox.com/v1/games?universeIds=10563114921)상 서버 정원은 7명이다. 이 작은 집단에서 타인의 속도는 내 귀환 성공에 직접 관여할 수 있다.

[미확인] [Wotpack](https://www.wotpack.ru/en/kak-vorovat-yaytsa-v-ukradi-yaytso-iz-biomov-i-u-drugih-igrokov/)과 [GameBoost](https://gameboost.com/blog/steal-an-egg-pvp-guide)는 기지 내 탈취 가능 여부를 다르게 설명한다. 두 계정으로 운반 중, 안전선 직후, 우리 배치 후, 부화 후에 각각 상호작용 가능 여부와 재접속 후 소유자를 확인해야 한다. 수호자 피격 후 알이 사라지는지, 다시 집을 수 있는지도 구역 경계 안팎에서 나눠 봐야 한다.

**이어서 볼 추가 분석** · [A1. 유저 연령대와 커뮤니티 운영](#a1-유저-연령대와-커뮤니티-운영)

> **미조사** · X와 Discord의 공지 원문, 부정행위 제재 기준.

## 9. 라이브 운영

### 라이브 운영

[확인] [공식 행사 24건](https://apis.roblox.com/virtual-events/v1/universes/10563114921/virtual-events)에서 2026년 8월 22일부터 12월 19일까지 18주 연속 토요일에 새 공지 기간이 시작됐다. 날짜는 UTC 기준이다. 공지 기간과 실제 플레이 시간은 다르다. [전체 일정 CSV](data/06-events.csv)

| 구간 | 공지 또는 공략에서 확인한 내용 | 다시 접속할 이유 [해석] |
|---|---|---|
| L09–10 · 10월 17일과 24일 | 핼러윈 차원에 이어 저택 뒤 포털을 예고했다. | 앞서 본 공간을 다시 찾아볼 단서가 된다. |
| L16–18, L21 · 12월 5일부터 25일 | 눈과 발자국, 겨울 세계 포털, 성 돌파, 친구와의 결전 순서다. | 같은 사건의 다음 장면을 친구와 확인할 이유가 생긴다. |
| L23 · 새해 | 현지 1월 1일 자정에 Firework 변이를 예고했다. 두 번째 기회는 한국 1월 2일 0시경이고 양쪽에 참여하면 총 두 개를 예고했다. | 처음 놓친 사람도 다시 참여할 수 있다. |
| L24 · 한국 1월 3일 0시경 | 수정 동굴과 새 알, 펫 공개 예정. | 조사 시점에 실제 진입 가능한 지역 목록에서 제외했다. |

[관찰] [12월 업데이트 19 보도](https://hindi3.sportskeeda.com/roblox-news/steal-an-egg-update-19-patch-notes)는 매시 15분과 45분의 선물, 부품 30개로 펫 한 마리, Gift Rush 중 드롭 속도 3배를 설명한다. [미확인] 현재 서버에서 두 차례 연속 발생하는 모습, 입장 마감과 실제 지속 시간은 확인하지 못했다. 지도 알 갱신이나 새해 행사와는 따로 봤다.

## 10. 경쟁작과 포지션

### 알과 펫을 다루는 네 게임

| 게임 | 플레이어가 먼저 아는 것 | 실험에 가져올 차이 [해석] |
|---|---|---|
| [Steal An Egg](https://www.roblox.com/games/107778070777162/Steal-An-Egg) | 들고 갈 알의 외형과 도주 위험 | 귀환 후에도 부화라는 두 번째 결과가 남는다. |
| [Break and Steal an Egg](https://www.roblox.com/games/114326934417838/Break-and-Steal-an-Egg) | 곡괭이로 알을 깨고 나온 동물을 데리고 탈출한다. | 결과를 알고 달리면 실패했을 때 무엇을 잃었는지도 선명해진다. |
| [Steal a Brainrot](https://www.roblox.com/games/109983668079237/Steal-a-Brainrot) | 돈을 생산하는 대상을 사거나 타인에게서 빼앗는다. | 상대와 생산 자산을 두고 경쟁할 때의 손실 부담을 비교한다. |
| [Adopt Me!](https://www.roblox.com/games/920587237/Adopt-Me) | 펫을 돌보고 교환하며 수집한다. | 공격이 없는 환경에서도 빈 도감이 재방문을 만드는지 비교한다. |

## 11. 제작 시사점

### 개발 검증

> **핵심 인사이트 · 결론**
> [해석] 첫 실험에서 볼 행동은 훈련 후 아까 실패한 둥지에 다시 가는 것이다. 러닝머신 위에서 보낸 시간만으로는 새로 얻은 속도를 써 보고 싶었는지 알 수 없다.

| 우선순위 | 바꾸는 조건 | 판단 기준 [제안] |
|---|---|---|
| 1 · 운반 | 첫 수호자 실패 시 일반 안내와 가벼운 알 또는 훈련을 안내하는 문구 비교 | 첫 실패자 중 90초 내 재집기 비율과 5분 내 같은 구역 배치 성공률을 함께 본다. 쉬운 곳으로만 옮겼다면 재도전 효과를 다시 본다. |
| 2 · 보상 공개 | 같은 결과를 미리 정하고 공개 시점만 집기 직후 또는 귀환 후로 배정 | 최초 집기 유저 중 10분 안에 두 번째 알을 배치한 비율을 비교한다. 실패 후 60초 내 종료가 늘면 확대를 보류한다. |
| 3 · 도감 | 첫 수령 뒤 다음 표지까지 남은 속도와 빈칸을 보여준다. | 최초 수령자 중 5분 내 다음 구역에서 귀환한 비율을 본다. 무료 선물과 속도 배수 사용자를 분리한다. |
| 4 · 경쟁 | 첫 운반만 타격 면제하는 서버와 자유 경쟁 서버 비교 | 첫 운반자 중 5분 내 부화율, 반복 피격 후 종료, 다른 사람이 운반하던 알을 초입에서 받은 건수를 함께 본다. |
| 5 · 복귀 | 동일 행사에 알림을 무작위로 노출한다. | 배정 집단 전체에서 행사 종료 후 24시간 내 일반 둥지 귀환 비율을 비교한다. 행사 참가자만 골라 비교하면 동기가 강한 사람이 섞인다. |

[제안] 한 번 집을 때마다 시도 번호를 붙이고 구역, 무게, 출발 속도, 갱신 잔여 시간, 수호자와 플레이어 피격, 안전선 통과, 배치, 부화, 수입 시작을 순서대로 기록한다. 알이 떨어지면 원래 시도를 닫고 재획득한 새 시도에 같은 알 번호를 남긴다. 보관함이 꽉 찬 경우를 추격 실패로 세지 않는다. 서버 내 간섭이 있는 실험은 서버별 무작위 배정과 서버 단위 오차 추정을 쓴다. 기준 전환율을 모른 채 성공 기준 수치를 정하지 않는다.

---

## 추가 분석

---

### A1. 유저 연령대와 커뮤니티 운영

*요청일 2027-01-02 · 질문: 미조사로 남은 유저 연령대, 커뮤니티 운영 부분도 분석해*

> **핵심 인사이트 · 이 질문의 결론** [해석] 이 게임의 커뮤니티는 대화방보다 **매주 같은 시각에 열리는 약속**에 가깝다. 한국 시각 일요일 0시 행사에 수백만 명이 알림을 신청한다. 약점은 일정이 바뀔 때 드러났다. 거래 도입을 그룹에 예고하고 연기는 Discord에 알려, 그룹만 보는 유저에게는 소식이 닿지 않았을 수 있다.

#### 유저 연령대는 어디까지 알 수 있나

[확인] Roblox가 공개하는 나이 비율은 **플랫폼 전체** 값뿐이다. 게임별 비율은 제작자만 볼 수 있다.

| 연령대 | 비율 | 세대로 보면 |
|---|---:|---|
| 13세 미만 | 34% | 모두 알파세대 |
| 13~17세 | 37% | 13세는 알파세대, 14세부터 Z세대 |
| 18세 이상 | 29% | 30세까지 Z세대 |

[확인] 2026년 9월 30일까지 7일 동안 나이를 확인한 일일 이용자를 나눈 [회사 추정치](https://s27.q4cdn.com/984876518/files/content_files/Q3-2026-Earnings-Shareholder-Letter.pdf)다. 나이를 확인한 사람은 전체의 64%다. 세대는 2027년 1월의 나이로 나눴다. 이 비율을 이 게임의 비율로 옮겨 쓰면 안 된다.

[확인] 콘텐츠 등급은 Minimal이라 등급만 보면 5세부터 이용할 수 있다. 이 게임의 유저 나이를 직접 밝힌 자료는 찾지 못했다. [관찰] [2026년 호주 플레이 시간 순위](https://www.digitalreviews.net/news/industry-news/australia-most-played-roblox-games-2026/)에서는 전체 6위였지만 성인 상위 2위 안에는 없었다. 성인 순위의 나머지는 공개되지 않아 어린 유저가 더 많다고 말할 수 없다.

#### 소식이 닿는 곳

| 채널 | 규모 | 맡은 역할 |
|---|---:|---|
| [Roblox 그룹](https://www.roblox.com/communities/825735094) | 137,755,792명 | 8월 24일부터 12월 19일까지 공지 15건. 업데이트 내용과 명절 일정을 알린다. |
| 공식 이벤트 | 7월 이후 24건 | 주간 업데이트 알림을 신청받는다. |
| [공식 Discord](https://discord.gg/eggs) | 689,968명 | [공식 굿즈 상점](https://playsae.com/)이 이 서버로 연결한다. |
| 공식을 내세운 다른 Discord 두 곳 | 347,446명 · 44,609명 | 공식 연결 근거가 없다. 한 곳은 게임보다 8개월 먼저 생겼다. |

[확인] 2026년 6월 30일부터 [외부 소셜 링크는 나이를 확인한 16세 이상에게만 보인다](https://devforum.roblox.com/t/roblox-kids-and-select-global-launch-upcoming-updates-to-eligibility-ads-manager-and-expedited-review/4685717). [해석] Discord 회원이 69만 명이어도 그보다 어린 유저에게는 그룹과 이벤트가 먼저다.

#### 업데이트를 알리는 리듬

| 시작(한국 시각) | 행사 | 등록 시점 | 알림 신청 |
|---|---|---:|---:|
| 9월 20일(일) 00:00 | 🕸️ SAMMY IS COMING 🕸️ | 5일 전 | 19,266,625 |
| 9월 27일(일) 00:00 | DR. SCRAMBLE’S REVENGE 🧪 | 7일 전 | 20,966,569 |
| 10월 4일(일) 00:00 | NEW BIOME IS COMING... | 7일 전 | 17,687,595 |
| 12월 27일(일) 00:00 | Christmas Admin Abuse #3 | 7일 전 | 6,106,932 |
| 1월 2일(토) 00:00 | NEW YEARS PARTY 🥳 | 39시간 전 | 5,552,327 |
| 1월 3일(일) 00:00 예정 | New Biome is Coming! | 8일 전 | 8,529,970 |

[확인] 2026년 7월 이후 시작하는 [공식 이벤트 24건](https://apis.roblox.com/virtual-events/v1/universes/10563114921/virtual-events)을 조회했다. 행사가 많아 신청이 가장 많은 세 건과 최근 세 건만 골랐다. 시작일 간격의 중앙값은 7일, 등록 시점의 중앙값은 7일 전이다. 알림 신청은 1월 2일 오후 2시 무렵의 누적 값이며 실제 참여 인원이 아니다. [전체 기록](explorer.html#file-community-ops)

[확인] 행사는 대체로 한국 시각 일요일 0시에 시작했고, 예고는 시작 약 일주일 전에 올라왔다. 알림 신청은 9월 27일 행사에서 20,966,569건으로 가장 많았다. 12월 명절 행사는 이틀 이상 이어 열면서 각각 470만~610만 건이었다. [추정] 명절에는 행사가 몰려 한 번에 모이는 관심이 나뉘었을 수 있다. 게임 전체의 유저 변화도 함께 작용했으므로 행사 간격만의 효과로 볼 수는 없다.

#### 코드 대신 행사와 굿즈

[관찰] 12월 5일 상점 아래에 코드 입력칸이 생겼지만 [확인된 무료 코드는 없다](https://eggping.com/codes). 공식 상점의 인형 구매자에게 펫을 주는 1회용 코드만 확인했다. 그 사이 다른 알 게임의 코드를 섞은 [가짜 목록](https://www.gamsgo.com/blog/steal-an-egg-codes)이 돌았다. [해석] 입력칸을 먼저 열었다면 "지금은 무료 코드가 없다"는 한 줄도 같이 보여 주는 편이 낫다.

#### 문제가 생겼을 때

| 시점 | 일어난 일과 대응 | 배울 점 |
|---|---|---|
| 8월 24일 | 게임이 내려간 날 소유자가 [그룹에](https://www.roblox.com/communities/825735094) 중단 사실과 Roblox와 협의 중임을 알렸다. | 이유를 모를 때도 사실부터 알렸다. |
| 8월 25일 | Roblox가 [영상 시청에 보상을 거는 피드](https://devforum.roblox.com/t/roblox-kids-and-select-new-restrictions-on-reward-driven-media-feeds/4829188)를 16세 미만 계정에서 막았다. 공지에 이 게임의 이름은 없다. | 중단 원인으로 단정할 수 없지만, 같은 기능은 피해야 한다. |
| 12월 16~18일 | 그룹에 [주말 거래 도입](https://www.roblox.com/communities/825735094)을 예고한 뒤, [Discord에서 연기했다고 전해진다](https://timesaver.gg/blog/steal-an-egg-trading). 그룹에는 연기 글이 없다. | 예고한 곳마다 연기도 알려야 한다. |

#### 우리 게임에 적용한다면

| 결정 | 만들 것과 판단 기준 |
|---|---|
| 먼저 만들 것 | 시각을 고정한 주간 업데이트와 일주일 전 이벤트 등록. 알림 신청자 중 시작 1시간 안에 접속한 비율을 본다. |
| 비교 실험할 것 | 명절 행사를 사흘 연속 여는 방식과 일주일 간격으로 여는 방식. 행사 7일 뒤 다시 접속한 비율을 비교한다. |
| 보류할 것 | 거래 기능 예고. 복제와 사기 대응이 준비되고 날짜를 확정한 뒤 알린다. |

---

## Reference

조사일은 2027년 1월 1일이다. [대상과 제작자](https://games.roblox.com/v1/games?universeIds=10563114921), [판매 패스](https://apis.roblox.com/game-passes/v1/universes/10563114921/game-passes?pageSize=100&passView=Full), [행사 공지](https://apis.roblox.com/virtual-events/v1/universes/10563114921/virtual-events)를 우선했다. 공식 API의 마지막 수정 표시는 2026년 12월 31일 UTC다. 과거 영상 및 기사와 동일한 빌드라는 보장은 없다.

- [확인]은 공식 자료, [관찰]은 영상·사진·공략·통계·유저 글, [추정]은 조건부 계산, [해석]은 설계 판단, [미확인]은 근거 부족이나 충돌을 뜻한다. 제안 지표는 자체 실험용이다.
- [JONA G.](https://www.youtube.com/watch?v=In3KKjPwVKM)와 [BlackCarnageX](https://www.youtube.com/watch?v=DAZGbtOYD0w)의 초반, [KroBlox](https://www.youtube.com/watch?v=4eu0K2QTLVA)의 후반 장면을 표본 판독했다. 연속 무편집 세션, 동일 계정 장기 추적, 직접 플레이나 결제는 수행하지 않았다. 커뮤니티 글은 상반된 사례를 골랐다.
- 사진 7장의 출처와 관찰 위치는 [그림 자료](data/07-images.csv), 영상 13개 시점은 [타임라인](data/01-play.csv)에 있다. [구역](data/02-biomes.csv), [경제](data/03-economy.csv), [상품](data/04-products.csv), [시장](data/05-market.csv), [행사](data/06-events.csv)는 각각 원문과 본문으로 연결된다.
- [미확인] 계정 초기화와 환생, 오프라인 정산과 저장 범위, 실제 추첨 확률, 순위 보상, 매출, 구매율, 일주일 후 복귀율과 내부 구현은 추론에서 제외했다. 같은 이름을 사용한 다른 제작자의 게임 규칙은 적용하지 않았다.
- **추가 분석 A1**의 조사일은 2027년 1월 2일이다. 그룹 회원과 행사는 오후 2시 무렵 Roblox 공개 API에서, Discord 인원은 초대 정보에서 읽었다. 서버에 들어가거나 코드를 입력하지는 않았다. X 게시물과 로그인이 필요한 공식 링크는 확인하지 못했다. 항목별 출처와 한계는 [연령대와 커뮤니티 운영 자료](explorer.html#file-community-ops)에 있다.
