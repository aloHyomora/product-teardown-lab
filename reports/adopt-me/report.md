# Adopt Me!

> **핵심 인사이트 · 다 키운 펫과 계속 놀아도 다음 펫이 자란다.** 좋아하는 펫을 데리고 다니며 얻은 우정 보상을 다른 펫에 쓸 수 있다. 반면 거래에 올린 순간부터 그 펫과 함께할 기회를 잃는다.

| 결정 | 첫 버전에서 확인할 행동 |
| --- | --- |
| **먼저 만들 것** | 한 마리의 요청을 읽고 해결한 뒤, 다 키운 그 펫으로 얻은 경험치를 두 번째 펫에 써 본다. |
| **비교 실험할 것** | 중복 펫을 얻었을 때 보유 수만 보여 주는 경우와 합성까지 남은 수·보존할 속성까지 보여 주는 경우를 비교한다. |
| **보류할 것** | 공개 거래소와 친구 요청 보상. 직접 기르는 재미와 거래 안전을 검증한 뒤 판단한다. |

[우정 규칙](https://upliftgames.zendesk.com/hc/en-us/articles/39521550936468-Friendship-Bar) · [다른 펫에 물약 쓰기](https://www.playadopt.me/news/birthday-magic-notes) · [거래 중 장착 제한](https://www.playadopt.me/news/trading-hub-notes) · [개발팀이 밝힌 친구 요청 부작용](https://about.roblox.com/newsroom/2026/08/optimize-testing-live-updates-roblox-analytics-experimentation-platform)

[Roblox에서 보기](https://www.roblox.com/games/920587237/Adopt-Me) · Uplift Games · Place 920587237 · Universe 383310974 · 2027년 1월 1일 한국 기준 조사

**추가 분석에서 더해진 판단**

- [A1. 유저 연령대와 커뮤니티 운영](#a1-유저-연령대와-커뮤니티-운영) · 요일마다 다른 약속을 두고 2주 먼저 등록한다. 작은 팀은 한 요일부터 시작한다.
- [A2. 동접 추이와 업데이트, 숏폼 확산](#a2-동접-추이와-업데이트-숏폼-확산) · 30분 행사는 사람을 세 배로 모으지만 세 시간 뒤에는 남지 않는다. 행사 직후 할 일을 먼저 만든다.

## 1. 게임 개요와 시장 성과

### 누적 방문

[확인] 2025년 8월 1일 제작사는 누적 방문 400억을 기념했고 2026년 8월 24일 Roblox는 444억을 언급했다. [관찰] 조사 중 열람한 Rolimon’s는 약 460.8억을 표시했다. 집계 시각이 불명확해 증가 속도를 계산하지 않았다. 누적 방문은 한 사람이 여러 번 들어온 횟수도 포함하므로 고유 이용자나 잔존율은 알 수 없다. [400억](https://www.playadopt.me/news/wagon-and-trading-servers) · [444억과 개발자 인터뷰](https://about.roblox.com/newsroom/2026/08/optimize-testing-live-updates-roblox-analytics-experimentation-platform) · [통계 페이지](https://www.rolimons.com/game/920587237) · [운영 기록](data/06-live.csv)

[관찰] 2026년 12월 5일부터 2027년 1월 1일까지 평균 동접은 약 42.8만 명이다. 앞선 4주보다 45.5% 많지만, 늘어난 사람은 12월 첫 주에 몰렸다. 마지막 주 평균은 그 주의 절반 아래로 내려왔다. [월·주별 기록](explorer.html#file-player-trend)

**이어서 볼 추가 분석** · [A2. 동접 추이와 업데이트, 숏폼 확산](#a2-동접-추이와-업데이트-숏폼-확산)

## 2. 핵심 재미와 반복 루프

### 한 마리에서 다음 목표로

[해석] 첫 펫을 다 키운 날이 가장 좋은 설계 시험대다. 새 펫만 성장한다면 가장 마음에 드는 펫을 가방에 넣는 편이 유리하다. Adopt Me!에서는 성체와 계속 보내는 시간도 **다음 펫에 쓸 수 있는 보상**이 된다. 같은 종이 또 나오면 상황이 바뀐다. 키워서 합칠지, 다른 사람이 원하는지 알아볼지, 바로 방생할지 고른다.

![성체가 된 뒤 동행, 합성, 거래, 방생을 선택하는 구조](images/choices.svg)

*분석 도식. 화살표는 가능한 선택을 나타낸다. 하나의 펫을 여러 경로에 동시에 쓸 수는 없다.* [합성 조건](https://upliftgames.zendesk.com/hc/en-us/articles/39521502096660-Neon-Making) · [방생표](https://www.playadopt.me/news/pet-releaser-changes-notes)

**[확인] 성장이 끝나면 보상 방식이 바뀐다.** 나이가 오를 때는 생일 연출과 함께 여러 선물 중 하나를 받는다. 성체의 우정 단계가 오르면 같은 연출 뒤에 XP 물약이 확정된다. 평소 기본 요청 30회, 2배 주말에는 15회로 한 병을 얻는다. 사용 효과는 양쪽 모두 기본 요청 30회분이다. 2026년 11월에 Age-Up Potion이 XP Potion으로 개명됐다. [생일 보상](https://www.playadopt.me/news/birthday-magic-notes) · [우정 FAQ](https://upliftgames.zendesk.com/hc/en-us/articles/39521550936468-Friendship-Bar) · [2배 주말](https://upliftgames.zendesk.com/hc/en-us/articles/39562318582548-What-are-2x-Weekends) · [명칭 개정](https://www.playadopt.me/news/quality-of-life-improvements)

**[해석] 같은 30회라도 선택이 달라진다.** 평소라면 새 펫을 직접 돌볼 때와 비슷한 성장량을 나중에 옮길 수 있다. 대신 물약을 받기 전까지 기다리고, 그동안 마음에 드는 펫과의 우정 기록을 쌓는다. 이 선택이 실제 복귀를 늘리는지는 알려지지 않았다.

## 3. 첫 플레이

### 첫 알과 다음 구매

[관찰] 외부 공략은 처음 받은 무료 Starter Egg에 기본 돌봄 세 번을 완료하면 개나 고양이가 나온다고 설명한다. 2026년 가이드 두 편은 알 부화, 알 구매, 과제판 과제 완료에 각각 **한 번만 받는 Guide 보상 355 Bucks**를 소개한다. 공략끼리 같은 자료를 인용했을 수 있다. 신규 계정에서 어느 목표가 먼저 열리는지는 미확인이다. [첫 알](https://www.gamersberg.com/adopt-me/wiki/eggs/starter-egg) · [10월 공략](https://dzikshop.pl/blog/adopt-me-poradnik-dla-poczatkujacych) · [12월 공략](https://gamerguidebooks.com/blog/roblox-adopt-me-how-to-get-bucks-fast/)

| 단계 | 유저의 다음 행동 | 조건부 잔액 변화 |
| --- | --- | ---: |
| P01 | 무료 알을 받고 돌봄을 해결한다 | 시작 잔액과 돌봄 수입은 계산에서 제외 |
| P02 | 부화가 Guide에 인정되면 보상을 받는다 | +355 Bucks |
| P03 | Nursery에서 Cracked Egg를 산다 | 355 − 350 = 5 |
| P04 | 구매 과제도 인정되면 보상을 받는다 | 5 + 355 = 360 |
| P05 | 같은 가격의 알을 한 번 더 산다 | 360 − 350 = 10 |

[추정] 두 과제의 조건과 수령 순서가 맞으면 첫 부화 뒤 추가 돌봄 수입 없이 두 번 구매할 수 있다. **두 번째 구매부터 반복 보상이 끊기는 지점**을 따로 봐야 한다. 첫 알이 과제에서 제외되거나 보상 수령을 놓치면 이 계산은 성립하지 않는다. [Cracked Egg 가격](https://www.gamersberg.com/adopt-me/wiki/eggs/cracked-egg) · [장면별 기록](data/01-play.csv)

## 4. 화면·공간·연출

### 집에서 섬까지

![펫 중심에 펼쳐진 식사와 이동 요청, 양옆에 배치한 조작](images/focus.png)

*화면 1 · Uplift Games의 2024년 돌봄 개편 예시. 강아지 주위의 큰 원은 요청, 가장자리의 작은 버튼은 꾸미기·재주·안기·탑승·비행이다. 하단 배낭이 물건 선택으로 이어진다.* [공지와 원본](https://www.playadopt.me/news/pet-needs-revamp)

[확인] 요청이 모두 같은 난이도로 남지 않는다. 플레이어의 누적 해결 수가 50회에 도달하면 셋 중 하나를 고르는 요청이, 100회에 도달하면 특정 물건을 찾는 요청이 등장할 수 있다. 후자에 XP와 Bucks가 세 배로 붙는다. 알에서 해결하지 않은 요청은 부화 후 이어진다. [돌봄 개편 규칙](https://www.playadopt.me/news/pet-needs-revamp)

![집과 펫, Nursery, 동굴 및 이벤트로 이어지는 기능별 이동 경로와 조작 순서](images/routes.svg)

*동선과 UI를 다시 그린 도식. 위쪽은 장소를 고르는 방법, 아래쪽은 요청을 읽고 물건을 선택하는 순서다. 실제 거리나 건물 배치를 표현하지 않는다.* [빠른 이동 FAQ](https://upliftgames.zendesk.com/hc/en-us/articles/39534126015252-How-can-I-quickly-travel-to-areas-in-Adopt-Me) · [동굴 탑뷰 05:47](https://www.youtube.com/watch?v=7CW9_cD15CE&t=347s) · [시스템 기록](data/02-systems.csv)

![Nursery로 이동할지 묻는 빨강 No와 초록 Yes 버튼](images/nursery.png)

*화면 2 · 배낭의 펫 분류에서 +를 누르면 나타나는 이동 확인창이다. Yes를 눌러 도착한 뒤에도 알을 고르고 구매해야 한다.* [Uplift Games 빠른 이동](https://upliftgames.zendesk.com/hc/en-us/articles/39534126015252-How-can-I-quickly-travel-to-areas-in-Adopt-Me)

[해석] 집에서 나가지 않고 해결할 요청도 있고, 특정 장소로 갈 이유가 되는 요청도 있다. 예를 들어 캠핑장에서는 병을 받아 반딧불을 잡을 때마다 보상이 붙는다. 이벤트 과제판에서는 경로 안내와 바로 이동을 고를 수 있다. 그래서 이동 편의는 목적지 도착률과 **도착 후 실제 행동률**을 짝지어 평가해야 한다. [캠핑의 추가 행동](https://www.playadopt.me/news/active-needs-notes) · [이벤트 길 안내](https://upliftgames.zendesk.com/hc/en-us/articles/39534126015252-How-can-I-quickly-travel-to-areas-in-Adopt-Me)

[확인] 집 앞 Pet Pen에는 기본 네 마리를 맡길 수 있다. 도입 당시 접속 중에는 시간당 800 XP, 미접속 중에는 200 XP였다. 한 단계가 오르면 다시 방문해야 성장하고, 우정은 오르지 않는다. [해석] 보관한 펫은 다음 방문 이유를 만들고, 함께 다니는 성체는 직접 돌볼 이유를 남긴다. [Pen 도입](https://www.playadopt.me/news/pet-pen-and-pet-releaser-features-notes) · [다섯 번째 칸](https://www.playadopt.me/news/active-needs-notes)

### 돌봄과 합성 장면

[관찰] 서로 다른 제작자 영상 세 편에서 아래 시점의 화면을 직접 확인했다. A는 두 마리를 동반한 안내 영상이고 B와 C는 2025년 동굴 개편 무렵의 편집 영상이다. 초보자의 실제 경과 시간은 계산하지 않았다.

| 관찰 | 시작 | 선택과 피드백 | 확인 가능한 끝점 |
| --- | --- | --- | --- |
| A · I'm Renee Yall | [06:58](https://www.youtube.com/watch?v=8_o1yHffHss&t=418s) Reborn 위에 식기와 E 표시 | [07:01](https://www.youtube.com/watch?v=8_o1yHffHss&t=421s) 펫 확대와 요청 선택 → [07:11](https://www.youtube.com/watch?v=8_o1yHffHss&t=431s) 음식 가방과 컵케이크 정보 | [07:18](https://www.youtube.com/watch?v=8_o1yHffHss&t=438s) 두 마리가 보이고 식기가 남는다. [07:20](https://www.youtube.com/watch?v=8_o1yHffHss&t=440s) 다시 확대 |
| B · Ellen cyng | [00:36](https://www.youtube.com/watch?v=pkjw3vBXOq8&t=36s) 제단에 Place Pet 표시 | [01:12](https://www.youtube.com/watch?v=pkjw3vBXOq8&t=72s) 빛과 입자 → [01:14](https://www.youtube.com/watch?v=pkjw3vBXOq8&t=74s) 보라색 원 안에 투칸과 Friend 0 | [01:31](https://www.youtube.com/watch?v=pkjw3vBXOq8&t=91s) 안기·탑승·비행 메뉴가 보인다 |
| C · Cookie Cutter | [01:17](https://www.youtube.com/watch?v=7CW9_cD15CE&t=77s) 주황색으로 빛나는 날개와 뿔 | [05:47](https://www.youtube.com/watch?v=7CW9_cD15CE&t=347s) 위에서 내려다본 중앙과 주변 받침대, 열린 펫 가방 | 다른 영상에서도 제단과 개체 선택이 같은 화면에 보인다 |

**[해석] 평소에는 필요한 행동을 작게 표시하고, 긴 육성의 결과는 다른 사람이 한눈에 알아볼 만큼 크게 보여 준다.** B에서 공유하기 좋은 순간은 펫이 빛 안에 단독으로 뜨는 01:14다. 2026년 11월에는 네온 연출을 건너뛸 수 있게 됐다. 첫 합성 때의 감상과 숙련자의 반복 속도를 함께 고려할 근거다. [동굴 개편](https://www.playadopt.me/news/pet-paints-notes) · [생략 기능](https://www.playadopt.me/news/quality-of-life-improvements)

[미확인] A의 20초 간격 안에 지급 여부는 확인되지 않았다. B의 배치 표시부터 공개까지 38초, 공개부터 메뉴까지 17초는 영상 시각 차이다. 최초 조작 가능 시점과 강제 대기 시간은 별도 계측이 필요하다. [A의 붉은 강조선](https://www.youtube.com/watch?v=8_o1yHffHss&t=437s)과 [B의 삽입 영상](https://www.youtube.com/watch?v=pkjw3vBXOq8&t=108s)은 편집 요소로 분류했다. 원음과 추가 효과음을 분리할 수 없어 소리의 출처·길이는 판정하지 않았다.

## 5. 성장과 경제

### 네 마리의 비용

[확인] 같은 종의 성체 네 마리를 네온 한 마리로 합친다. 같은 종의 다 자란 네온 네 마리를 합치면 메가 네온이 된다. 처음부터 직접 모으면 기본 개체가 16마리 필요하고 네온으로 만든 뒤에도 성장 단계가 남는다. [공식 합성 안내](https://upliftgames.zendesk.com/hc/en-us/articles/39521502096660-Neon-Making)

| 등급 | 주니어 → 프리틴 → 틴 → 포스트틴 → 성체 각 구간 | 한 마리 | 네온 한 마리까지 |
| --- | --- | ---: | ---: |
| 일반 | 2 + 3 + 4 + 6 + 10 | 25 | 100 |
| 고급 | 3 + 5 + 7 + 9 + 12 | 36 | 144 |
| 희귀 | 5 + 7 + 9 + 13 + 20 | 54 | 216 |
| 초희귀 | 7 + 10 + 17 + 27 + 46 | 107 | 428 |
| 전설 | 10 + 17 + 29 + 48 + 79 | 183 | 732 |

[추정] 2025년 9월 성장표의 기본 요청 1회분을 100 XP로 환산했다. 부화 직후 개체 네 마리에 필요한 양은 전설이 일반의 7.32배다. 전설 한 마리는 마지막 두 구간에 127/183, 약 69.4%가 몰린다. 첫 세 단계를 넘어도 남은 양이 더 많다. 주니어부터 단계마다 남은 XP를 보이는 실험이 유효하다. 획득·부화, 배율, 물약, 병행 성장과 대기 시간은 제외했다. [성장표 원본](https://cdn.sanity.io/images/d4ypzn9i/production/adcdc04dfbc9bf5cd843d6078082ab93a95c2d1e-1080x1080.png?w=700) · [공식 공지](https://www.playadopt.me/news/pet-pen-and-pet-releaser-features-notes) · [구간별 CSV](data/03-growth.csv)

#### 중복을 바로 방생할까

[확인] 2026년 2월 방생은 7분을 기다리던 방식에서 바로 티켓을 받는 방식으로 바뀌었다. 기본 알은 400장, 크리스털 알은 4,000장이다. 4월에는 장난감과 유모차 등도 티켓으로 교환할 수 있게 됐다. [방생 개편](https://www.playadopt.me/news/pet-releaser-changes-notes) · [아이템 교환](https://www.playadopt.me/news/seans-sale-and-item-releaser-notes) · [등급별 티켓](data/04-tickets.csv)

| 출발점 | 바로 방생 | 합성 후 방생 | 추가로 얻는 기본 알 환산량 |
| --- | ---: | ---: | ---: |
| 같은 일반 펫 4마리 | 4 × 100 = 400장 | 네온 1 × 2,000 = 2,000장 | 4개 |
| 같은 일반 네온 4마리 | 4 × 2,000 = 8,000장 | 메가 1 × 10,000 = 10,000장 | 5개 |

[해석] 비행·탑승 옵션이 없고 방생 가능한 경우다. 첫 합성의 티켓 배수는 5배인데 두 번째는 1.25배다. 절대 차이는 오히려 두 번째가 더 크다. 메가까지 가는 이유를 설명하려면 티켓만 보지 말고 **완성 뒤 실제로 데리고 다니거나 전시하는지** 확인해야 한다. 거래 시세와 방생 티켓의 교환 비율은 알 수 없다.

#### 합성하기 전에 알려야 할 손실

[확인] 합성하면 비행·탑승 능력과 완료한 우정 레벨은 이어진다. 절반씩 찬 게이지 둘은 한 레벨로 합쳐지지 않는다. 새 네온이 다 자라면 합산한 레벨을 볼 수 있다. 잠금은 먼저 해제해야 한다. 거래 불가 개체를 섞으면 결과도 거래할 수 없다. 다른 사람에게 거래하면 우정은 0이 되며 돌려받아도 복구되지 않는다. [합성](https://upliftgames.zendesk.com/hc/en-us/articles/39521502096660-Neon-Making) · [우정 보존](https://upliftgames.zendesk.com/hc/en-us/articles/39521550936468-Friendship-Bar) · [잠금과 거래 제한](https://www.playadopt.me/news/new-weather-needs)

### 돌봄과 직업으로 버는 재화

[확인] 2025년 도움말 기준으로 수면 8, 식사·음료 10, 샤워 12, 캠핑 15 Bucks다. 낮에 직업을 택하면 분당 15, 최대 50 Bucks를 벌지만 일하는 동안에는 돌봄을 할 수 없다. 돌봄과 직업은 10분 합산 250 Bucks 한도를 공유하고 과제판 등 일부 수입은 제외된다. 계정 실험에 따라 값이 다를 수 있다. [수입과 한도](https://upliftgames.zendesk.com/hc/en-us/articles/39559905397908-Making-Bucks)

[추정] Nursery의 750 Bucks 테마 알을 식사 보상만으로 산다면 75회분이다. 배고픔이 언제 돌아오는지와 동시 요청을 고려하지 않은 가격 비교다. 부족한 금액을 채우면 기존 구매 단계로 돌아갈 수 있다. 무료 경로에선 다른 활동을 고르고 유료 경로에선 잔액을 채우는 지점이 만난다. [알과 가구](https://upliftgames.zendesk.com/hc/en-us/articles/39562225995924-Where-can-I-spend-my-Bucks) · [구매 흐름 변경](https://www.playadopt.me/news/new-weather-needs)

## 6. 수익화

### 재화와 상품

| ID | 구매를 고민하는 순간 | 공개 당시 선택지 | 기준 |
| --- | --- | --- | --- |
| E05 | 출석을 놓칠 것 같다 | 하루 별 1개. 5개로 24시간 보호, 14개로 Royal Fairytale Egg, 28개로 Gemstone Egg | [2026.09](https://www.playadopt.me/news/new-star-rewards) |
| E07 | 집 앞 네 칸이 찼다 | Pen 다섯 번째 칸 295 Robux | [2025.11](https://www.playadopt.me/news/active-needs-notes) |
| E08 | 매월 혜택과 출석 보호가 필요하다 | 게임 상점의 Pets Plus 월 299 Robux, 구독 중 보호 | [2026.04](https://www.playadopt.me/news/sugarfest-choccybunny-patch-notes) · [출석 FAQ](https://upliftgames.zendesk.com/hc/en-us/articles/39533852927892-Daily-Streak-FAQ) |
| E09 | 전설 펫 한 마리의 나이를 바로 올린다 | 당시 한 주만 Super 물약 18,300 XP에 225 Robux. 네 병 900 Robux에 펫 가격은 별도 | [2026.05](https://www.playadopt.me/news/new-weather-needs) |
| E10 | 세 번째 매물을 올린다 | 기본 동시 두 건, 건당 100 Bucks. 추가 한 칸 49 Robux | [2026.07](https://www.playadopt.me/news/trading-hub-notes) |
| E11 | 색을 바꿔 전시한다 | 일반 페인트 500~5,000 Bucks. 신규 메가 네온 색 일곱 종 각 49 Robux | [2026.11](https://www.playadopt.me/news/quality-of-life-improvements) |
| E12 | 상점에서 수입 배율을 산다 | 2배 Bucks 물약 27 Robux. 별 보상의 2배 XP·Bucks 물약과 구분 | [2026.11](https://www.playadopt.me/news/quality-of-life-improvements) |

[해석] 별 14개를 가진 사람이 5개를 보호에 쓰면 28개까지 필요한 접속 일수가 14일에서 19일로 늘어난다. 다른 수입과 소비가 없을 때다. 출석을 지키는 비용을 다음 알의 지연 일수로도 보여 줄 필요가 있다. 표는 공지가 기준이다. 조사일 실결제 가격·전환율은 미확인이다. [가격 차이 안내](https://upliftgames.zendesk.com/hc/en-us/articles/39531955767188-Premium-Purchases) · [경제와 상품 CSV](data/05-shop.csv)

## 7. 유저 이해

### 보상과 희소성을 두고 갈린 반응

[관찰] 첫 주 토론에는 져도 보상받아 만족했다는 댓글이 있다. 다른 이용자는 허브에서 메가 펫을 쉽게 보게 되자 키울 동기가 줄었고, 숨바꼭질 한 판과 스케이트 뒤 Pen만 확인하고 종료한다고 썼다. 성탄 이후에는 사진 촬영을 계속 남겨 달라는 의견과 상자 중복에 대한 불만이 함께 보였다. 자발적으로 참여한 두 토론의 사례다. [첫 주 토론](https://www.reddit.com/r/AdoptMeRBX/comments/1yh14k2/are_you_enjoying_christmas_in_adm_so_far/) · [성탄 이후 토론](https://www.reddit.com/r/AdoptMeRBX/comments/1yty8kq/whats_the_consensus_on_this_years_christmas_event/)

**이어서 볼 추가 분석** · [A1. 유저 연령대와 커뮤니티 운영](#a1-유저-연령대와-커뮤니티-운영) · [A2. 동접 추이와 업데이트, 숏폼 확산](#a2-동접-추이와-업데이트-숏폼-확산)

[미확인] 이 게임 유저의 연령 비율. 제작자 인터뷰와 외부 조사를 다시 찾았지만 비율을 밝힌 자료가 없었다. 제작자 전용 통계를 받아야 알 수 있다.

## 8. 소셜과 커뮤니티 운영

### 거래와 집의 가치

[확인] 프로필은 원하는 물건과 보유한 물건을 나눠 보여 준다. 저널에서는 종별 보유 수를 읽고, 배운 재주를 프로필과 집 전시대의 포즈로 쓴다. 상대의 목표를 이해하는 데 전체 순위가 없어도 된다. 할로윈 공지에 등장한 Leaderboard는 110 Bucks 가구 목록에 있다. 이번 조사에서 상시 전 서버 육성 등수와 보상은 확인하지 못했다. [프로필](https://www.playadopt.me/news/profiles) · [저널과 포즈](https://www.playadopt.me/news/quality-of-life-improvements) · [할로윈 가구](https://www.playadopt.me/news/halloween-stitches-spotlight-notes)

![거래 양쪽의 빈칸과 하단 관전자 수 및 반응 아이콘](images/trade.png)

*화면 3 · Uplift Games 거래 관전 화면. 오른쪽 아래 눈 옆 숫자와 중앙 하단 반응 버튼을 본다. 빈칸 개수로 거래 한도를 추정하지 않았다.* [거래 안전 가이드](https://upliftgames.zendesk.com/hc/en-us/articles/39521894817812-Trading-Safety)

| 선택 | 조건과 실패 | 다시 할 수 있는 일 |
| --- | --- | --- |
| 면허 따기 | Safety Hub의 Jake가 내는 세 문제를 모두 맞혀야 초희귀·전설 펫과 집 거래 가능 | 오답이면 횟수 제한 없이 재시도 |
| 허브에 등록 | 7월 공개 조건은 플레이 2시간·면허·첫 네온 보유 후 Guide에서 휴대전화 해금 | 매물이나 제안을 철회하면 펫 장착·수정 제한을 풀 수 있다 |
| 제안 확인 | 심하게 불균형한 교환을 일부 차단한다. 공정한 가격 보장은 없다 | 실수는 체결 전에 취소한다. 단순 후회로는 복구하기 어렵다 |

[면허와 신고](https://upliftgames.zendesk.com/hc/en-us/articles/39522591429524-Trade-License-Trade-Reporting-FAQ) · [7월 허브 규칙](https://www.playadopt.me/news/trading-hub-notes) · [실수 처리](https://upliftgames.zendesk.com/hc/en-us/articles/39521932900244-Trading-Problems) · [지역별 제한](https://www.playadopt.me/news/tux-and-shepherd-on-the-stray-case-notes)

[해석] 처음에는 매물을 올리러 허브까지 가야 했다. 2026년 11월에는 섬에서도 휴대전화로 검색하고 등록할 수 있게 됐다. **거래 상대를 찾으러 이동할 비용은 줄어도, 등록한 펫과 놀지 못하는 비용은 남는다.** 같은 공지에서 허브와 기존 거래 서버를 비교한다고 밝혔다. 조사일의 계정별 배정과 실제 변경 효과는 미확인이다. [11월 개편](https://www.playadopt.me/news/quality-of-life-improvements)

![우편함 오른쪽에 붉은 FOR TRADE 표지를 세운 집](images/house.jpg)

*화면 4 · Uplift Games 주택 거래 안내. 왼쪽 우편함 옆의 붉은 표지가 관람할 집을 알려 준다. 가운데 숫자는 로그인 연속 기록이다.* [집 거래 안내](https://upliftgames.zendesk.com/hc/en-us/articles/39521788449044-House-Trading)

[확인] 집을 두 채 이상 가진 유저는 대상 집을 공개하고 방문자는 실내를 살핀 뒤 펫 등으로 값을 제안한다. VIP 집과 집끼리의 교환은 제외된다. 주인이 집을 수정하면 거래는 취소되고 전시된 펫은 집과 함께 넘어가지 않는다. 인수한 기존 가구의 처분액은 0 Bucks다. [해석] 꾸미기 시간이 다른 이용자에게 가치 있는 결과물이 되지만 가구를 다시 팔아 현금화하는 경로는 제한된다. [거래 조건과 예외](https://upliftgames.zendesk.com/hc/en-us/articles/39521788449044-House-Trading)

**이어서 볼 추가 분석** · [A1. 유저 연령대와 커뮤니티 운영](#a1-유저-연령대와-커뮤니티-운영) · [A2. 동접 추이와 업데이트, 숏폼 확산](#a2-동접-추이와-업데이트-숏폼-확산)

[미확인] Discord 공지 원문. 서버에 들어가야 읽을 수 있어 열지 않았다. 서버 참가자가 공지 채널을 날짜별로 옮겨 적으면 공식 사이트 글과 비교할 수 있다.

## 9. 라이브 운영

### 겨울 시즌에 이어지는 활동

[확인] 2026년 겨울에는 주마다 다른 행동이 같은 시즌 재화인 진저브레드로 이어졌다. 섬의 종 위에 표시되는 다음 날씨·업데이트 등까지의 카운트다운과 개별 미니게임 대기열은 구분해야 한다. [카운트다운 공지](https://www.playadopt.me/news/new-weather-needs)

| 공지 | 들어가서 할 일 | 실패와 보상 |
| --- | --- | --- |
| [12월 5일](https://www.playadopt.me/news/christmas-mistletoe-mimics-notes) | Mistletoe Mimics에서 소품으로 숨는다. 자동 도발로 위치가 드러날 수 있다 | 잡히면 술래 편에 합류한다. 별도 선물 활동은 다른 유저의 트리에 선물을 주고 진저브레드를 받는다 |
| [12월 11일](https://www.playadopt.me/news/christmas-holiday-pix-notes) | Holiday Pix에서 다음 지역과 전설 펫을 미리 보고 썰매에서 정면·중앙을 노려 촬영한다 | 모든 펫을 찍으면 가이드에게 12,000개를 받는다. Reindeer Dragon 가격 150,000개의 8%다 |
| [12월 18일](https://www.playadopt.me/news/christmas-frosting-frenzy-notes) | Frosting Frenzy는 첫 20초 동안 방을 관찰한다. 이후 서로 옮길 가구가 겹치지 않게 재배치한다 | 20초는 관찰 구간이다. 같은 날 공개한 Gingerbread Friend는 32,000개다 |
| [12월 24일](https://www.playadopt.me/news/christmas-celebrations-notes) | 집 앞 Pen 트리에서 받은 선물을 연다 | 수량에 따라 재화와 장신구를 받는다. 미발송 소형·대형 선물은 각각 500·1,000 진저브레드로 환급됐다 |

[미확인] 공지별 도입일만으로 반복 주기를 정할 수 없다. 각 게임의 입장 가능 시간과 실제 한 판 길이, 승패별 지급량 및 종료 뒤 돌봄 복귀율은 별도 관찰 대상이다. 두 번 이상 입장 공지를 기록하고 시작·종료·첫 일반 요청 완료 시각 및 그 사이의 잔액 변동을 분리한다.

**이어서 볼 추가 분석** · [A1. 유저 연령대와 커뮤니티 운영](#a1-유저-연령대와-커뮤니티-운영) · [A2. 동접 추이와 업데이트, 숏폼 확산](#a2-동접-추이와-업데이트-숏폼-확산)

## 10. 경쟁작과 포지션

### 다른 게임에서 같은 수집은 무엇이 되는가

| 사례 | 다른 사람이 보게 되는 것 | 개발 판단 |
| --- | --- | --- |
| [Pet Simulator 99의 PSX Classic](https://www.biggames.io/post/pet-simulator-99-update-99) | 신규 펫 발견이 클랜에 기여하고 개인 상위 20명에게 보상이 돌아간다 | 한정 순위가 목표일 때 후발 참여와 상위권 집중을 함께 본다 |
| [Brookhaven RP의 새해 소개](https://www.roblox.com/games/4924922222/Brookhaven-RP) | 집 파티와 새해 행사에 모여 역할을 나눈다 | 친구의 집에 들어온 뒤 같이 한 행동을 본다 |
| [Adopt Me! 프로필](https://www.playadopt.me/news/profiles) | 키워 온 펫의 포즈와 원하는 교환품을 보여 준다 | 보유 수가 적어도 한 마리를 골라 전시하는지 본다 |

## 11. 제작 시사점

### 개발 순서와 검증

> **핵심 인사이트 · 거래가 늘었을 때 직접 키우는 사람이 줄었는지도 확인한다.**

[확인] Uplift Games는 거래 허브에서 서버 크기와 매칭 조건을 바꿔 참여와 거래 건수를 살폈다. 별도의 친구 동반 보상 기능에서는 친구 요청이 쏟아지고 이를 피하려는 비공개 서버 생성도 크게 늘었다고 밝혔다. [Roblox 개발자 인터뷰](https://about.roblox.com/newsroom/2026/08/optimize-testing-live-updates-roblox-analytics-experimentation-platform)

[해석] 아래 지표는 새 게임에서 사용할 실험안이다. 최초 대상 진입 시 실험군을 고정하고 같은 관찰 기간을 채운 계정끼리 비교한다. 실제 Adopt Me!의 성과 수치는 공개되지 않았다.

| 순서 | 바꾸는 것 | 성공 지표와 중단 조건 |
| --- | --- | --- |
| 1 · 첫 보상 | 첫 부화 뒤 구매 경로만 제시하거나 기존 펫의 다음 요청을 함께 노출 | 첫 부화자 중 같은 세션에 다음 요청을 해결한 비율. 가방 열기만 늘면 보류 |
| 2 · 첫 성체 | 우정 물약의 다음 사용 대상을 바로 안내할지 비교 | 첫 성체 보유자 중 7일 안에 같은 펫을 다시 돌보고 다른 펫에 물약까지 쓴 비율. 두 번째 펫 성장률이 떨어지면 재검토 |
| 3 · 첫 중복 | 보유 수만 표시하거나 남은 수와 합성 보존 내역도 표시 | 첫 중복 획득자 중 7일 안에 동일 종을 추가 육성한 비율. 실수 방생·복구 문의가 늘면 중단 |
| 4 · 거래 | 잠금·취소·확정 기록·신고를 갖춘 뒤 서버 단위로 매물 검색 비교 | 대상 이용자 중 체결자와 직접 합성한 사람의 비율을 각각 측정. 신고·거절·공개 서버 이탈이 늘면 확대 보류 |

**실패를 재현할 때** 요청을 열고 가방을 닫은 사람, 먹이 사용을 시작한 사람, 실제로 완료한 사람을 나눈다. 보상 지급은 같은 요청 ID로 한 번만 기록하고, 중간 재접속과 두 번 누르기를 시험한다. 거래는 등록 중 장착과 교환을 동시에 시도해 중복 소유가 생기지 않는지 확인한다. 이는 개발 검증 제안이다.

---

## 추가 분석

---

### A1. 유저 연령대와 커뮤니티 운영

*요청일 2027-01-02 · 질문: 미조사로 남은 유저 연령대, 커뮤니티 운영 부분도 분석해*

> **핵심 인사이트 · 이 질문의 결론** [해석] Adopt Me!는 **요일이 곧 편성표**다. 한국 시각으로 수요일은 2D Tuesday, 토요일은 업데이트, 일요일은 Admin Abuse가 열린다. 보통 2주 먼저 등록하므로 유저는 다음 주에 무엇이 있는지 안다. 어린 유저부터 성인까지 오래 플레이한다는 조사도 있어, 한 나이대의 게임으로 보기 어렵다.

#### 유저 연령대는 어디까지 알 수 있나

[확인] Roblox가 공개하는 나이 비율은 **플랫폼 전체** 값뿐이다. 게임별 비율은 제작자만 볼 수 있다.

| 연령대 | 비율 | 세대로 보면 |
|---|---:|---|
| 13세 미만 | 34% | 모두 알파세대 |
| 13~17세 | 37% | 13세는 알파세대, 14세부터 Z세대 |
| 18세 이상 | 29% | 30세까지 Z세대 |

[확인] 2026년 9월 30일까지 7일 동안 나이를 확인한 일일 이용자를 나눈 [회사 추정치](https://s27.q4cdn.com/984876518/files/content_files/Q3-2026-Earnings-Shareholder-Letter.pdf)다. 나이를 확인한 사람은 전체의 64%다. 세대는 2027년 1월의 나이로 나눴다. 이 비율을 이 게임의 비율로 옮겨 쓰면 안 된다.

[관찰] 이 게임은 나이에 관한 외부 조사가 둘 있다.

| 조사 | 결과 | 읽을 때 주의할 점 |
|---|---|---|
| [호주 6~13세 792명](https://www.roymorgan.com/findings/10136-yas-roblox-for-young-australians-survey-december-2025) | 가장 좋아하는 게임으로 5%가 골라 공동 2위 | 6~13세에게만 물었다. |
| [호주 18세 이상의 플레이 시간](https://www.digitalreviews.net/news/industry-news/australia-most-played-roblox-games-2026/) | 전체 게임 중 2위 | 이 게임 유저 중 성인의 비율이 아니다. |

[해석] 아이들이 좋아하는 게임이면서 성인도 오래 머무는 게임이다. 콘텐츠 등급은 Minimal이다. 귀여운 그림만 보고 어린이 전용으로 판단하면 거래와 수집을 오래 즐기는 성인을 놓친다.

#### 소식이 닿는 곳

| 채널 | 규모 | 맡은 역할 |
|---|---:|---|
| [Roblox 그룹](https://www.roblox.com/communities/295182) | 15,069,596명 | 공지는 조회되지 않았다. |
| 공식 이벤트 | 전체 204건 | 요일별 행사를 2주쯤 먼저 등록한다. |
| [공식 사이트](https://www.playadopt.me/news) | 공개 | 거래 규칙과 편의 개선을 길게 설명한다. |
| [공식 Discord](https://discord.gg/adoptme) | 753,460명 | 공식 사이트가 연결하고 Discord의 인증 표시도 있다. |
| [공식 TikTok](https://www.tiktok.com/@playadoptme) | 팔로워 840만 명 | 공식 사이트가 연결한다. |

[확인] 2026년 6월 30일부터 [외부 소셜 링크는 나이를 확인한 16세 이상에게만 보인다](https://devforum.roblox.com/t/roblox-kids-and-select-global-launch-upcoming-updates-to-eligibility-ads-manager-and-expedited-review/4685717). [해석] 로그인 없이 읽는 공식 사이트에 긴 설명을 두어, Discord를 쓰지 않는 유저와 보호자도 규칙을 확인할 수 있다.

#### 업데이트를 알리는 리듬

| 시작(한국 시각) | 행사 | 등록 시점 | 알림 신청 |
|---|---|---:|---:|
| 8월 30일(일) 01:00 | ADOPT ME EGG ADMIN ABUSE! | 14일 전 | 642,475 |
| 10월 4일(일) 01:00 | ADOPT ME HALLOWEEN! | 14일 전 | 916,173 |
| 12월 6일(일) 02:00 | ADOPT ME ADMIN ABUSE! | 10일 전 | 697,296 |
| 1월 5일(화) 09:00 예정 | ADOPT ME 2D TUESDAY! | 12일 전 | 23,803 |
| 1월 9일(토) 01:05 예정 | ADOPT ME NEW UPDATE! | 16일 전 | 30,700 |
| 1월 10일(일) 02:00 예정 | ADOPT ME ADMIN ABUSE! | 17일 전 | 36,148 |

[확인] 2026년 7월 이후 시작하는 [공식 이벤트 83건](https://apis.roblox.com/virtual-events/v1/universes/383310974/virtual-events)을 조회했다. 행사가 많아 신청이 가장 많은 세 건과 최근 세 건만 골랐다. 시작일 간격의 중앙값은 3일, 등록 시점의 중앙값은 14일 전이다. 알림 신청은 1월 2일 오후 2시 무렵의 누적 값이며 실제 참여 인원이 아니다. [전체 기록](explorer.html#file-community-ops)

| 한국 시각 요일 | 행사 | 7월 이후 | 알림 신청 중앙값 |
|---|---|---:|---:|
| 수요일 | 2D Tuesday | 27건 | 417,385 |
| 토요일 | 새 업데이트 | 26건 | 362,702 |
| 일요일 | Admin Abuse | 27건 | 396,971 |

[확인] 1월 둘째 주 행사처럼 2D Tuesday가 화요일에 걸린 예외도 있다. 표는 행사 종류별로 센 값이다. [해석] 세 행사의 신청 수가 비슷하다. 그러나 실제 동접은 크게 달랐다. Admin Abuse 때만 사람이 몰렸고 2D Tuesday 때는 거의 늘지 않았다. 알림 신청 수로 행사의 힘을 판단하면 안 된다. [행사별 동접](#a2-동접-추이와-업데이트-숏폼-확산)

#### 코드와 크리에이터

[관찰] 2027년 1월 기준으로 [쓸 수 있는 무료 코드는 없다](https://allthings.how/adopt-me-codes/). 입력 기능은 상품 구매자용으로 남아 있다. 크리에이터 운영은 둘로 나눈다. Discord 역할만 고르면 누구나 [모임](https://www.playadopt.me/content-creators)에 들어가고, 팔로워 10만 명이나 한 달 조회 5만 회를 넘으면 별도 프로그램에 신청한다. [해석] 작은 창작자에게도 들어올 문을 열어 둔 점을 배울 만하다.

#### 문제가 생겼을 때

[확인] [거래 허브](https://www.playadopt.me/news/trading-hub-notes)는 심하게 기울어진 거래의 등록을 막고, 이것이 공식 시세표는 아니라고 설명했다. 의견과 데이터를 보며 고치겠다고도 적었다. 이후 [유저가 요청한 편의 개선](https://www.playadopt.me/news/quality-of-life-improvements)을 한 번에 냈다. [해석] 제한을 만들 때 이유와 한계를 같이 설명하면 공식 시세로 오해할 여지가 줄어든다.

#### 우리 게임에 적용한다면

| 결정 | 만들 것과 판단 기준 |
|---|---|
| 먼저 만들 것 | 매주 같은 요일의 행사 하나. 4주 동안 두 번 이상 온 유저의 비율을 본다. |
| 비교 실험할 것 | 일주일 전 등록과 2주 전 등록. 신청자 중 실제로 온 비율을 비교한다. |
| 보류할 것 | 일주일에 세 번 여는 편성. 한 요일 행사가 석 달 동안 밀리지 않을 때 늘린다. |

---

### A2. 동접 추이와 업데이트, 숏폼 확산

*요청일 2027-01-02 · 질문: 지금 미조사 있음으로 나오는 것들 모두 전수조사 별도 세션으로 시작해*

> **핵심 인사이트 · 이 질문의 결론** [해석] 운영자가 30분 동안 직접 여는 Admin Abuse는 사람을 세 배로 모으지만 **세 시간 뒤에는 원래대로 돌아간다.** 매주 금요일 업데이트는 덜 몰리는 대신 조금 더 오래 남는다. 짧은 행사는 불러오는 도구이고, 남게 하는 일은 그 뒤에 할 거리가 맡는다.

#### 12월에는 얼마나 늘었나

| 기간(UTC) | 평균 동접 |
|---|---:|
| 11월 28일~12월 4일 | 548,637명 |
| 12월 5일~11일 | 725,534명 |
| 12월 12일~18일 | 415,575명 |
| 12월 19일~25일 | 255,526명 |
| 12월 26일~1월 1일 | 314,874명 |

[관찰] 최근 4주 평균은 427,877명으로 앞선 4주의 293,974명보다 45.5% 많다. 성탄 시즌이 열린 12월 5일 주에 가장 많았고 성탄절이 낀 주에는 오히려 줄었다. [해석] 시즌 첫 주에 몰린 사람이 마지막 주까지 이어지지 않았다. 4주 증가율만 보면 이 하락을 놓친다.

[관찰] 길게 보면 2026년은 되살아난 해다. 월평균은 2020년 8월 약 50만 명에서 2025년 7월 약 9만 명까지 내려갔다가, 2026년 12월 약 45.7만 명으로 2020년 10월 이후 가장 높아졌다. [전체 기록](explorer.html#file-player-trend)

#### 행사마다 사람이 모이는 모양이 다르다

| 행사 | 시작 직전 대비 최고 | 3시간 뒤 | 행사가 없는 날 같은 시각 |
|---|---:|---:|---|
| Admin Abuse, 12회 | 2.9배 | 0.97배 | 최고 1.1배 안팎 |
| 금요일 업데이트, 10회 | 1.5배 | 1.27배 | 최고 1.1~1.2배, 3시간 뒤 1.1~1.2배 |
| 2D Tuesday, 13회 | 1.06배 | 0.90배 | 최고 0.9~1.0배 |

[관찰] 2026년 10월 6일부터 12월 30일까지 시작한 행사의 중앙값이다. 시작 전 두 시간 평균과 시작 뒤 90분 안의 최고를 비교했다. Admin Abuse와 겹친 12월 5일 업데이트는 금요일 업데이트에서 뺐다. 가장 높았던 순간은 한국 시각 12월 6일 02:30의 2,070,959명이다. 6시간 간격 표본에는 이 최고치가 잡히지 않는다. [행사별 기록](explorer.html#file-update-log)

[해석] 세 행사의 알림 신청 수는 비슷했지만 실제로 모인 사람은 달랐다. 그 시간에만 받을 수 있는 것이 있어야 시간을 맞춰 들어온다.

#### 등록하지 않은 업데이트

[확인] 2026년 공식 사이트에 날짜가 있는 업데이트 공지는 53건이다. 간격의 중앙값은 7일이고 대부분 6~8일이다. 같은 날 공식 이벤트로 등록하지 않은 것은 세 건뿐이다. 1월 5일 Winter Wagon, 3월 2일 Endangered Egg, 10월 30일 할로윈 마지막 주말이다.

[관찰] 공지 없이 서버에 올린 수정은 훨씬 잦다. RoStats는 최근 30일의 게시를 [88번](https://rostats.io/games/383310974)으로 셌다. 그날 시작한 행사가 없던 12월 21일, 28일, 29일에는 게시 뒤 24시간 평균이 각각 10%, 12%, 29% 줄었다. [해석] 잦은 게시가 사람을 줄였다는 뜻은 아니다. 주말이 끝난 월요일과 화요일에 겹친다. 다만 작은 수정만으로 사람이 돌아오지는 않았다.

[관찰] 공지가 있는 업데이트 51건은 전날보다 평균 동접이 12% 늘었지만, 한 주 전 같은 시간과 비교하면 1.6% 차이다. 모두 중앙값이다. [해석] 매주 업데이트는 새 성장을 만들기보다 다음 주에도 같은 수의 사람이 오게 한다.

#### X와 도움말에서 달라진 점

[확인] 로그인 없이 볼 수 있는 [공식 X](https://x.com/PlayAdoptMe)의 최근 글은 짧다. 12월 26일에는 무료 펫을 받으라고 알렸고, 12월 29일과 새해에는 마지막 기회라며 진저브레드 추가 지급을 알렸다. 자세한 규칙은 공식 사이트에만 있다. 팔로워는 182.1만 명이다.

[확인] 이 보고서가 인용한 도움말 12건의 수정일을 모두 대조했다. 기존 본문의 수치와 어긋난 곳은 없었고, 아래 내용이 더 있었다.

| 도움말 | 마지막 수정 | 새로 확인한 점 |
|---|---|---|
| [거래 신고](https://upliftgames.zendesk.com/hc/en-us/articles/39522591429524-Trade-License-Trade-Reporting-FAQ) | 2026.08 | 사기로 확인되면 19일 이상 지난 뒤 물건을 돌려준다. 돌려받은 물건은 거래할 수 없다. 후회한 거래는 대상이 아니다. |
| [연속 출석](https://upliftgames.zendesk.com/hc/en-us/articles/39533852927892-Daily-Streak-FAQ) | 2026.09 | 30일 넘게 이어 온 기록은 고객지원이 계정마다 두 번까지 살려 준다. |
| [제재](https://upliftgames.zendesk.com/hc/en-us/articles/39526349517204-Bans) | 2026.11 | 14일 안에 세 번까지 이의를 신청할 수 있다. |
| [우정 게이지](https://upliftgames.zendesk.com/hc/en-us/articles/39521550936468-Friendship-Bar) | 2025.07 | 아직 옛 이름인 Age Up Potion을 쓴다. 게임에서는 XP Potion이다. |

[해석] 출석을 놓치면 별로 보호권을 사는 길만 있는 것이 아니다. 오래 이어 온 유저에게는 사람이 되살려 주는 길도 있다.

#### 숏폼에서 퍼진 장면

| 장면 | 조회수 | 왜 보게 되나 |
|---|---:|---|
| [화장하며 말하는 게임 속 쪼잔한 습관](https://www.youtube.com/shorts/lXhLGxCA-ak) | 611,445 | 게임 화면 없이도 해 본 사람은 안다 |
| [줄무늬 펫이 몸을 흔든다](https://www.youtube.com/shorts/8BZ0P1ob14w) | 193,114 | 12초 동안 귀여운 동작 하나만 보여 준다 |
| [부자가 개미만 가진 척한다](https://www.youtube.com/shorts/V0QB49kWMEc) | 126,959 | 펫이 곧 신분이 되는 이야기다 |
| [거래 상대가 계속 더 달라고 한다](https://www.youtube.com/shorts/4MGeDpcPpDM) | 83,805 | 거래 창 채팅이 그대로 웃음거리가 된다 |

[관찰] 1월 2일 검색 상위 25건 가운데 11건의 화면을 확인했다. 표는 조회수가 높은 네 건이다. 나머지에도 거래 가치, 네온 합성, 요청 고르기, 선물 열기가 나온다. 제목에 “adopt me 2”라고 쓴 영상 한 건은 이 게임인지 알 수 없어 뺐다. [전체 표본](explorer.html#file-shorts)

[해석] 새 콘텐츠보다 **유저끼리 겪는 일**이 많이 보인다. 거래하다 생긴 어색한 순간과 펫으로 드러나는 빈부 차이가 이야깃거리다. 검색 결과 한 번의 표본이라 전체 확산을 대표하지는 않는다. [미확인] TikTok에서 퍼진 장면은 로봇 확인 화면에 막혀 보지 못했다.

#### 우리 게임에 적용한다면

| 결정 | 만들 것과 판단 기준 |
|---|---|
| 먼저 만들 것 | 짧은 행사가 끝나는 순간 이어지는 20분짜리 목표 하나. 행사 참가자 중 한 시간 뒤에도 남은 비율을 본다. |
| 비교 실험할 것 | 같은 보상을 30분에 몰아 주는 행사와 하루 동안 나눠 주는 행사. 최고 동접이 아니라 다음 날 다시 온 비율을 비교한다. |
| 보류할 것 | 알림 신청 수만 보고 행사를 늘리는 결정. 신청자 중 실제로 들어온 비율을 잴 수 있을 때 판단한다. |

---

## Reference

- [공식 게임](https://www.roblox.com/games/920587237/Adopt-Me)과 [Place·Universe 대응 자료](https://devforum.roblox.com/t/need-help-retrieving-information-on-games-using-the-public-api/3124427)를 대조했다. 제작사 공지와 도움말은 해당 시점의 사양으로 읽었다. 2025년 방생 방식은 2026년 2월 개편을, 7월 허브 내 등록 제한은 11월 공지를 우선했다.
- [영상 A · 2026.09.05](https://www.youtube.com/watch?v=8_o1yHffHss&t=418s), [영상 B · 2025.10.19](https://www.youtube.com/watch?v=pkjw3vBXOq8&t=36s), [영상 C · 2025.09.20](https://www.youtube.com/watch?v=7CW9_cD15CE&t=347s)의 일부 장면을 판독했다. 공식 화면 네 장과 분석 도식 두 장을 구분했다. 신규 계정의 연속 플레이, 협동 전 과정과 계정별 실험 배정은 미확인이다.
- [확인]은 공식 발표와 안내, [관찰]은 영상·공략·댓글, [추정]은 가정이 있는 계산, [해석]은 개발 판단, [미확인]은 근거가 부족한 항목이다. 기획·공간, 경제, 시장 조사를 나누고 PM이 세 영상과 출처를 대조했다. 교차 검수에서는 수치와 이미지, 버전 차이를 다시 확인했다. 영상은 PM이 판독했다.
- [데이터 탐색기](explorer.html#all)에서 G05는 전설 성장량, B03은 투칸 공개, E10은 매물 비용이다. 성장표는 각 칸이 직전 단계부터 필요한 기본 요청 환산량이고 방생표는 무옵션 티켓 수다. 원자료의 URL과 시각은 각 CSV에 포함했다.
- **추가 분석 A1**의 조사일은 2027년 1월 2일이다. 그룹 회원과 행사는 오후 2시 무렵 Roblox 공개 API에서, Discord 인원은 초대 정보에서 읽었다. 서버에 들어가거나 코드를 입력하지는 않았다. 로그인이 필요한 공식 링크는 확인하지 못했다. X 게시물은 A2에서 확인했다. 항목별 출처와 한계는 [연령대와 커뮤니티 운영 자료](explorer.html#file-community-ops)에 있다.
- **추가 분석 A2**의 조사일은 2027년 1월 2일이다. 긴 추이는 [Rolimon’s](https://www.rolimons.com/game/920587237)의 6시간 간격 표본, 행사 전후는 [Maven](https://rblxmaven.com/games/383310974)의 30분 간격 표본으로 계산했다. 두 곳 모두 외부 집계라 같은 시각에도 값이 조금 다르다. 게시 횟수는 [RoStats](https://rostats.io/games/383310974), 업데이트 날짜는 [공식 공지](https://www.playadopt.me/news), 도움말 수정일은 [고객지원 문서](https://upliftgames.zendesk.com/hc/en-us)에서 읽었다. 숏폼은 YouTube 검색 상위 25건 가운데 11건의 화면을 봤다. 4건은 전체 화면 시트, 7건은 자동 추출 장면 3장이다. 소리는 듣지 않았다. TikTok은 로봇 확인 화면이 나와 보지 못했다. 자료는 [동접](explorer.html#file-player-trend), [업데이트](explorer.html#file-update-log), [숏폼](explorer.html#file-shorts)에 있다.
