# One Armed Drivers [ALPHA]

앞유리에 쌓인 눈을 닦으려면 운전대를 놓아야 한다. 혼자서는 손을 뗄 순간을, 친구와는 그사이 차를 맡을 사람을 고른다.

> **핵심 인사이트 · 결론**
>
> [해석] 지폐를 잡겠다고 운전대를 놓친 사람은 다음 판에 다른 선택을 해 볼 수 있다. 산 부품이 왜 안 보이는지 모르는 사람에게는 우선 설명이 필요하다.

- **먼저 만들 것** 운전대를 놓고 지폐를 줍거나 눈을 닦다가 차가 망가지면, 직접 고쳐 다시 달릴 수 있는 구간을 만든다.
- **비교 실험할 것** 지폐가 들어올 때와 정차할 때 중 어느 쪽이 입금 안내에 좋은지, 해금과 장착을 함께 표시하면 이해하기 쉬운지 비교한다.
- **보류할 것** 손이 할 일을 모두 없애는 자동화와 부활 상품 확대는 무료 재도전과 기록 경쟁에 미치는 영향을 확인한 뒤 결정한다.

**추가 분석에서 더해진 판단**

- [A1. 유저 연령대와 커뮤니티 운영](#ops) · 새 차를 숨기고 맞혀 보게 하는 예고와, 가입 보상을 첫 구매에 바로 쓰게 하는 방식을 가져온다.
- [A2. 숏폼 확산과 제보, 가입 선물](#spread) · 네 손이 맡은 일을 한 화면에 담는 다시보기를 먼저 만든다. 가입 선물은 없는 집단과 비교해 효과를 잰다.

![협곡을 향해 달리는 운전석과 운전대 위 한 손](images/official-75031039455746.jpg)

*[QualifiedGames](https://www.roblox.com/games/118491569200856/One-Armed-Drivers) · [원본](https://tr.rbxcdn.com/180DAY-bcd006873aad48e4ffdd656557bdb7bf/768/432/Image/Jpeg/noFilter) · [VS21](explorer.html#screens/VS21) — 공식 홍보 이미지. 실제 주행 화면에는 위쪽에 거리와 현금이 더 표시된다.*

<!-- contents -->
**목차** · [1. 게임 개요와 시장 성과](#market) · [2. 핵심 재미와 반복 루프](#choice) · [3. 첫 플레이](#start) · [4. 화면·공간·연출](#controls) · [5. 성장과 경제](#cash) · [6. 수익화](#shop) · [7. 유저 이해](#audience) · [8. 소셜과 커뮤니티 운영](#crew) · [9. 라이브 운영](#live) · [10. 경쟁작과 포지션](#peers) · [11. 제작 시사점](#test) · [추가 분석](#ops) · [Reference](#reference)
<!-- /contents -->

## 1. 게임 개요와 시장 성과

<a id="market"></a>
### 동접 상승과 업데이트를 같은 이야기로 묶을 수 있을까

[확인] 2027년 1월 1일 11:19 UTC, [Roblox 게임 정보](https://games.roblox.com/v1/games?universeIds=10785898290)에는 동시 접속 **30,093명**, 누적 방문 **15,878,357회**, 즐겨찾기 **224,184건**이 나타났다. [찬성 42,699표와 반대 1,882표](https://games.roblox.com/v1/games/votes?universeIds=10785898290) 중 찬성 비율은 95.78%다. 누적 방문으로 고유 이용자를, 투표로 전체 만족도를 추정하지 않았다. [조회 시각](explorer.html#facts/FT08) · [계산](explorer.html#facts/FT13)

#### 같은 시각과 같은 구간은 서로 다른 신호를 준다

[관찰] [Maven](https://rblxmaven.com/games/10785898290)의 12월 27일 10시부터 1월 1일 11시까지 30분 간격 243개 표본에서 최고는 **12월 30일 18시의 40,802명**이다. 매일 11시만 고르면 5,274명에서 28,660명까지 5.43배다. 마지막 하루의 11시도 전날보다 13.55% 높다. 그러나 새해 0시~11시를 전날 같은 시·분에 맞춘 23쌍에서는 11쌍만 늘었고 **증감률 중앙값은 −2.44%다.** [구간 최고](explorer.html#ccu/MV161) · [전날 11시](explorer.html#ccu/MV195) · [마지막 11시](explorer.html#ccu/MV243) · [23쌍 비교](explorer.html#ccu_compare/MC05)

<!-- widget:market -->

[관찰] [Rolimon’s](https://www.rolimons.com/game/118491569200856)의 10분 간격 102점과 같은 시·분 34쌍을 대조했다. 절대 차이를 Maven 값으로 나눈 비율은 중앙값 0.26%, 최대 2.12%다. 두 집계가 같은 원천을 쓸 수 있다. 표본이 비슷해도 상승 원인은 여전히 알 수 없다. [짝별 검산](explorer.html#overlap)

[관찰] 본문 조사가 끝난 뒤인 1월 1일 18~19시(UTC)에 시간 평균 동접이 51,947명까지 올라 위 구간의 최고치를 넘었다. [일별 기록](data/player-trend.csv)

**이어서 볼 추가 분석** · [A2. 숏폼 확산과 제보, 가입 선물](#spread)

## 2. 핵심 재미와 반복 루프

<a id="choice"></a>
### 지폐 한 장에 운전대를 놓을까

[관찰] 두 사람이 눈길을 달린다. 하나는 운전대를 잡고 다른 하나는 가속 중이다. 초록 지폐가 날아든다. 핸들을 잡던 손이 올라간다. 다음 순간 앞유리가 깨진다. 이 짧은 영상을 본 시청자도 [그 돈을 잡을 가치가 있었는지 물었다](https://www.youtube.com/watch?v=4k8OSvATKzs&lc=UgyupgAdPoUsw4Hy7vZ4AaABAg).

| 재생 위치 | 운전대 쪽 손 | 다른 손과 계기 |
|---|---|---|
| [F 00:22](https://www.youtube.com/watch?v=4k8OSvATKzs&t=22s) | 운전대를 잡고 있다 | 오른쪽 페달에 다른 손이 있다. 속도계 69 |
| [F 00:23](https://www.youtube.com/watch?v=4k8OSvATKzs&t=23s) | 지폐를 향해 편다 | 페달 위 손은 그대로다. 속도계 75 |
| [F 00:24](https://www.youtube.com/watch?v=4k8OSvATKzs&t=24s) | 지폐와 쥔 손이 겹친다 | 운전대가 비었다. 속도계 80, 연료 67% |
| [F 00:25](https://www.youtube.com/watch?v=4k8OSvATKzs&t=25s) | 유리가 깨지고 사망 문구가 뜬다 | 눈 경고와 파손이 겹친다. 속도계 1 |

*itsprobablyjonny의 [32초 편집 영상](https://www.youtube.com/watch?v=4k8OSvATKzs)이다. 큰 자막과 지폐 묶음 그림은 편집 요소다. 실제 지갑 입금, 사고 원인과 충돌 순간 속도는 확인되지 않는다. [댓글 기록](explorer.html#reactions/RE15)*

#### 같은 1달러가 다음 선택을 바꾼다

[관찰] 긴 주행 영상에서는 그 돈의 쓸모를 확인할 수 있다. 운전자는 $4 중 $1로 주유했다. 펌프에서 거리계로 12m 더 간 정비소에서 $4짜리 오프로드 바퀴를 눌렀다. $3만 남아 있었다. **주유를 끝내자 바로 다음 선택지 하나가 닫혔다.** 이후 6,916m에서 다시 $4가 보이지만 정비소는 이미 벗어났다. [진입과 주유](explorer.html#ledger/TX07) · [거절된 거래](explorer.html#workshop/WS11) · [B 16:15](https://www.youtube.com/watch?v=ToEXiYLrpis&t=975s)

![6,735m 주유기 한가운데 1달러 투입구와 오른쪽 위 4달러](images/b0868.jpg)

*ItzVexo · [B 14:28](https://www.youtube.com/watch?v=ToEXiYLrpis&t=868s) · [B0868](explorer.html#timeline/B0868) — 지갑에는 $4가 있다. 주유 한 번에 지폐 한 장을 요구한다.*

![6,747m 정비소에서 4달러 타이어를 고른 뒤 보이는 구매 불가 안내와 잔액 3달러](images/b0923.jpg)

*ItzVexo · [B 15:23](https://www.youtube.com/watch?v=ToEXiYLrpis&t=923s) · [B0923](explorer.html#timeline/B0923) — 부족한 돈은 $1이다. 바퀴가 미리 보이지만 장착되지는 않았다.*

[해석] 이 선택을 흥미롭게 만드는 조건은 세 가지다. 손을 뻗는 동안 차가 움직이고, 나중에 지폐를 쓸 장소가 있으며, 잘못 골라도 남은 길에서 만회할 기회가 있다. 지폐 획득률만 높이는 변경은 이 중 무엇을 잃는지 보여 주지 못한다.

[판독한 장면 343개](explorer.html#timeline) · [시스템 23개](explorer.html#systems) · [지갑과 연료 변화 15건](explorer.html#ledger)

<a id="damage"></a>
### 수리의 끝은 마지막 타격 뒤에 온다

[관찰] 차에서 내리지 못한 두 순간에 문이 요구하는 행동이 달랐다. E의 2,308m에서는 주차 브레이크 표시가 있지만 속도계가 5여서 멈출 때까지 기다리라고 했다. 4,208m에서는 속도가 0인데도 주차 브레이크를 당기라고 했다. A에서는 차가 움직여 다시 탔다는 안내까지 나왔다. [E 05:47](https://www.youtube.com/watch?v=OTQiv8nlXt0&t=347s) · [E 08:30](https://www.youtube.com/watch?v=OTQiv8nlXt0&t=510s) · [A 04:45](https://www.youtube.com/watch?v=-zXf09vm5OA&t=285s)

C는 4,378m에서 속도 0, 주차 브레이크 표시, 양쪽 하차 표시가 모두 보인다. 그런데도 무언가 문을 막고 있다는 안내가 뜬다. 실제로 무엇이 막았는지는 보이지 않는다. 하차 실패를 조사할 때 **아직 움직이는 차, 풀린 브레이크, 막힌 문**을 따로 세야 하는 이유다. [C 14:27](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=867s)

![두 앞바퀴가 붉게 표시된 채 차를 고치라는 상단 경고와 왼쪽 문 옆 주차 브레이크 안내](images/e0510.jpg)

*Jdrbxgamer · [E 08:30](https://www.youtube.com/watch?v=OTQiv8nlXt0&t=510s) · [E0510](explorer.html#timeline/E0510) — 다음 큰 충돌이 치명적일 수 있다는 경고와 하차 조건이 함께 보인다.*

![차 오른쪽 앞뒤 두 바퀴에 각각 붉은 숫자 9가 보이는 화면](images/broken-wheels-nine-hits.webp)

*[AllThings.How](https://allthings.how/one-armed-drivers-beginner-guide/#how-to-repair-wheels) · [원본](https://static.allthings.how/wp-content/uploads/2027/01/one-armed-drivers-broken-wheels-nine-hits.webp) · [VS12](explorer.html#screens/VS12) — 한쪽 면 두 바퀴의 남은 수를 각각 표시한다. 첫 출발 때의 숫자 4와 구분한다.*

[관찰] [초보 공략](https://allthings.how/one-armed-drivers-beginner-guide/#how-to-repair-wheels)은 휜 바퀴 4회와 파손 바퀴 9회를 구분한다. B에서는 처음 4→3, A에서는 빨간 9→노란 3이 보인다. E의 4,212m에서 한쪽에 보인 6과 4는 **서로 다른 두 바퀴에 남은 숫자**다. 뒷바퀴가 휘면 조향과 속도가 나빠진다는 문구도 나타난다. [B 00:07](https://www.youtube.com/watch?v=ToEXiYLrpis&t=7s) · [A 06:58](https://www.youtube.com/watch?v=-zXf09vm5OA&t=418s) · [A 07:00](https://www.youtube.com/watch?v=-zXf09vm5OA&t=420s) · [E 08:37](https://www.youtube.com/watch?v=OTQiv8nlXt0&t=517s) · [E 08:40](https://www.youtube.com/watch?v=OTQiv8nlXt0&t=520s)

#### 2,521m에서 한쪽씩 고쳐 보기

| E의 영상 시각 | 행동과 피드백 | 다음에 해야 할 일 |
|---|---|---|
| [E 06:29](https://www.youtube.com/watch?v=OTQiv8nlXt0&t=389s) → [E 06:32](https://www.youtube.com/watch?v=OTQiv8nlXt0&t=392s) | 두 앞바퀴 경고. 멈추고 왼쪽 문 밖으로 나온다. | 눈앞의 붉은 바퀴를 친다. |
| [E 06:33](https://www.youtube.com/watch?v=OTQiv8nlXt0&t=393s) → [E 06:35](https://www.youtube.com/watch?v=OTQiv8nlXt0&t=395s) | 노란 3을 지나 정상색이 된다. 실내에는 오른쪽 빨강만 남는다. | 반대쪽 문을 연다. |
| [E 06:37](https://www.youtube.com/watch?v=OTQiv8nlXt0&t=397s) → [E 06:39](https://www.youtube.com/watch?v=OTQiv8nlXt0&t=399s) | 반대쪽은 4가 보인다. 고치면 앞바퀴 복구와 강한 충돌을 다시 견딜 수 있다는 안내가 뜬다. | 다시 운전석으로 간다. |
| [E 06:44](https://www.youtube.com/watch?v=OTQiv8nlXt0&t=404s) | 후진 R, 잔액은 계속 $4다. | 도로 방향을 다시 맞춘다. |

![왼쪽 앞바퀴 위 노란 숫자 3과 역주행 경고가 함께 보인다](images/e0393.jpg)

*Jdrbxgamer · [E 06:33](https://www.youtube.com/watch?v=OTQiv8nlXt0&t=393s) · [E0393](explorer.html#timeline/E0393) — 한쪽을 고치는 중이다. 같은 2,521m에서도 손과 경고 위치는 바뀐다.*

![반대편에서 수리한 직후 두 앞바퀴가 복구됐다는 안내](images/e0399.jpg)

*Jdrbxgamer · [E 06:39](https://www.youtube.com/watch?v=OTQiv8nlXt0&t=399s) · [E0399](explorer.html#timeline/E0399) — 개별 바퀴 하나를 편 상태와 양쪽 완료 메시지를 구분할 수 있다.*

![4,213m 운전석에서 양쪽 수리 완료 문구와 잔액 7달러가 보인다](images/e0528.jpg)

*Jdrbxgamer · [E 08:48](https://www.youtube.com/watch?v=OTQiv8nlXt0&t=528s) · [E0528](explorer.html#timeline/E0528) — 다른 수리 사례다. 이후 결과 화면은 4,287m 가드레일 충돌을 기록한다.*

[관찰] 위 마지막 사진에서 불과 **74m 뒤**에 판이 끝났다. 속도계 73, 파손 화면, 결과의 충돌 속도 75km/h가 차례로 나온다. 중간에 몇 번 부딪혔는지와 치명상 기준은 모른다. [해석] 수리 성공률을 잴 때는 안내가 사라지는 순간, 차가 움직인 순간, 다시 사고가 난 시점을 따로 기록해야 한다. [E 08:52](https://www.youtube.com/watch?v=OTQiv8nlXt0&t=532s) · [E 08:54](https://www.youtube.com/watch?v=OTQiv8nlXt0&t=534s) · [정산 근거](explorer.html#finishes/FN07)

<a id="retry"></a>
### 사고는 한 번, 정산 숫자는 두 번 바뀐다

[관찰] C는 9,216m에서 차량 사이에 접근한다. 다음 화면에서 유리가 갈라지고 색이 빠지면서 빨간 문구가 뜬다. 결과에는 로드스터와 시속 80km로 충돌했다고 적힌다. **8,841m는 집계 중 숫자였다.** 신기록 9,239m가 나타나고 흰색 +9티켓을 거쳐 금색 +18이 남는다. [C 25:31](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=1531s) · [C 25:32](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=1532s) · [C 25:34](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=1534s) · [C 25:35](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=1535s) · [C 25:40](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=1540s)

![9,239m 신기록과 금색 18티켓, 부활 24 Robux가 남은 포르투갈어 정산 화면](images/c1537.jpg)

*GodenoTV · [C 25:37](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=1537s) · [C1537](explorer.html#timeline/C1537) — 거리가 멈춘 뒤 수량도 확인했다. 앞선 흰색 +9는 더하지 않는다.*

#### 첫 정산에서 살 수 있는 것이 없을 때

![가드레일 충돌 후 신기록 1,904m와 금색 티켓 두 장, 재도전 버튼](images/e0200.jpg)

*Jdrbxgamer · [E 03:20](https://www.youtube.com/watch?v=OTQiv8nlXt0&t=200s) · [E0200](explorer.html#timeline/E0200) — 03:19의 흰색 +1이 03:20에는 +2로 바뀐다. 커서는 재도전 위에 있다.*

![출발 전 상점의 잔액 두 장과 가격 다섯 장, 하단 건너뛰기 버튼](images/e0203.jpg)

*Jdrbxgamer · [E 03:23](https://www.youtube.com/watch?v=OTQiv8nlXt0&t=203s) · [E0203](explorer.html#timeline/E0203) — 이 화면의 최저가는 5장이다. 3장이 모자라고 커서는 건너뛰기 위에 있다.*

E는 정산 후 영상 시각으로 9초 뒤에 이미 13m를 달리고 있다. 다음 결과는 4,287m·+8티켓이다. 로비의 개인 최고도 4,287m이고 잔액은 10장이다. 직전 2+8과 맞는다. [해석] 첫 보상이 작아도 다음 출발을 막지 않는 선택이 중요하다. 9초는 편집된 영상 간격이며 실제 로딩 시간은 알 수 없다. [E 03:29](https://www.youtube.com/watch?v=OTQiv8nlXt0&t=209s) · [E 09:00](https://www.youtube.com/watch?v=OTQiv8nlXt0&t=540s) · [E 09:15](https://www.youtube.com/watch?v=OTQiv8nlXt0&t=555s)

#### 거리만으로 티켓을 예측하면 틀리는 경우

| 화면 | 종료 원인 | 거리 | 최종 표기 | 기존 기록과의 관계 |
|---|---|---:|---:|---|
| [A 09:59](explorer.html#finishes/FN01) | 해치백 83km/h | 1,861m | 금색 +2 | 최고 2,199m보다 짧음 |
| [E 03:20](explorer.html#finishes/FN06) | 가드레일 97km/h | 1,904m | 금색 +2 | 신기록 |
| [D 05:01](explorer.html#finishes/FN04) | 가드레일 71km/h | 1,919m | 흰색 +1 | 최고 7,490m보다 짧음 |
| [D 03:00](explorer.html#finishes/FN03) | 스포츠카 89km/h | 2,630m | 흰색 +2 | 같은 최고 기록 |
| [G 42:47](explorer.html#finishes/FN08) | 연료 소진 | 3,595m | 금색 +6 | 신기록 |
| [E 09:00](explorer.html#finishes/FN07) | 가드레일 75km/h | 4,287m | 금색 +8 | 신기록 |
| [D 09:50](explorer.html#finishes/FN05) | 협곡 추락 | 4,482m | 흰색 +4 | 최고 7,490m보다 짧음 |
| [C 25:37](explorer.html#finishes/FN02) | 로드스터 80km/h | 9,239m | 금색 +18 | 신기록 |

[추정] 이 여덟 건에서는 거리를 1,000m로 나눈 정수 몫에 흰색은 1, 금색은 2를 곱하면 수량과 맞는다. 그러나 흰색 세 건이 모두 D에 몰렸다. **1,904m에서 2장, 1,919m에서 1장**이고, A는 최고 기록에 못 미쳐도 금색이다. 거리만의 단일 공식이나 신기록 전용 보너스로 단정하기 어렵다. [공략의 1,815m 사진](https://allthings.how/one-armed-drivers-beginner-guide/#tickets-and-what-to-buy-first)은 흰색 +1 이후를 알 수 없어 여덟 건에서 뺐다.

[미확인] 같은 계정과 같은 차량에서 999·1,000·1,001m 부근의 정산 전후 잔액을 얻고, 신규 최고 여부·방 인원·배수 표시·패스·빌드를 하나씩 바꿔야 한다. 사망 지점에서 되살아나는 유료 부활과 0m부터 다시 달리는 재시도도 나눠야 한다.

#### 다시 도전하면 무엇이 남는가

| 대상 | 확인한 변화 | 남은 질문 |
|---|---|---|
| 주행 상태 | D가 두 번 충돌하기 직전 각각 $3. 재시도 후 0m·$0·연료 100%가 보였다. [첫 충돌 전](explorer.html#prerun/PS01) · [재출발](explorer.html#prerun/PS09) · [둘째 충돌 전](explorer.html#prerun/PS10) · [재출발](explorer.html#prerun/PS12) | 연료 소진 뒤 $6가 남은 G에는 다음 판이 없다. [가이드](https://allthings.how/one-armed-drivers-beginner-guide/#gas-stations-and-money)와 [위키](https://one-armed-drivers.wiki/guides/fuel-guide/#running-out-of-fuel)의 설명이 다르다. |
| 티켓과 최고 기록 | D는 12+1=13장, E는 로비 2+8=10장이다. [다음 상점](explorer.html#prerun/PS13) · [로비](explorer.html#prerun/PS28) | 재접속·다른 서버에서의 장기 보존은 미확인이다. |
| 차에 단 부품 | C의 슬릭은 같은 주행 다음 정비소에서도 체크됐다. D의 조명·V6는 다음 출발에서 다시 5장으로 보였다. [슬릭](explorer.html#workshop/WS30) · [D 05:08](https://www.youtube.com/watch?v=Arzx8kYWrU0&t=308s) · [D 05:10](https://www.youtube.com/watch?v=Arzx8kYWrU0&t=310s) | 로비에서 얻은 해금 권리와 이번 차의 장착 기간은 따로 확인해야 한다. |
| 함께 탄 사람 | D는 재도전 0/2가 1/2로 바뀌고 출발 전 상점에도 대기 1/2가 나타난다. [D 03:00](https://www.youtube.com/watch?v=Arzx8kYWrU0&t=180s) · [D 03:01](https://www.youtube.com/watch?v=Arzx8kYWrU0&t=181s) · [D 03:13](https://www.youtube.com/watch?v=Arzx8kYWrU0&t=193s) | 통과 정족수·제한 시간·이탈자 처리는 미확인이다. |

## 3. 첫 플레이

<a id="start"></a>
### 첫 목표는 고장 난 차를 움직이는 일이다

[확인] QualifiedGames의 [공식 소개](https://www.roblox.com/games/118491569200856/One-Armed-Drivers)는 교통을 피하고, 연료와 다음 주유소를 살피고, 차를 강화해 순위를 올리라고 한다. [관찰] 실제 주행 화면에서는 기어를 잡기 전에 문부터 찾게 하는 경우가 있다.

#### 로비에서 차에 타기까지

로비에서 왼쪽에는 티켓·상점·차·스킨, 아래에는 플레이 버튼이 있다. 차가 늘어선 출발 구역에는 방마다 현재 인원과 제한, 변속 방식과 타이머가 뜬다. 설정 중 1/4에서 1/3으로 바뀐 방에 친구들이 모이자 3/3과 시계 옆 숫자 2가 보였다. 다른 영상에서는 모집 뒤 설정 창을 다시 열어 혼자 출발했다. [로비 사진](explorer.html#screens/VS01) · [G 00:12](https://www.youtube.com/watch?v=QHQq9xvEQ8Y&t=12s) · [G 00:16](https://www.youtube.com/watch?v=QHQq9xvEQ8Y&t=16s) · [C 00:22](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=22s) · [C 00:34](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=34s)

| 입장 경로 | 첫 과제와 확인한 움직임 | 설계상 주의점 |
|---|---|---|
| 일자 변속 · B | [B 00:03](https://www.youtube.com/watch?v=ToEXiYLrpis&t=3s) 문 안내 → [B 00:05](https://www.youtube.com/watch?v=ToEXiYLrpis&t=5s) 차량 밖 숫자 4 → [B 00:07](https://www.youtube.com/watch?v=ToEXiYLrpis&t=7s) 3 → [B 00:09](https://www.youtube.com/watch?v=ToEXiYLrpis&t=9s) 가속 안내 → [B 00:13](https://www.youtube.com/watch?v=ToEXiYLrpis&t=13s) 5m | 자동·단독으로 추정한다. 첫 계정인지와 첫 접속부터 걸린 시간은 모른다. |
| 1인 수동 · C | [C 00:44](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=44s) 문 안내 → [C 00:55](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=55s) 수리 → [C 01:00](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=60s) 왼쪽 위 1단 안내 → [C 01:10](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=70s) 3m | 첫 수리 뒤 기어 한 단계가 더 보인다. [C 00:32](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=32s)의 페달 보조 설정도 따로 기록했다. |
| 3인 수동+클러치 · G | [G 00:33](https://www.youtube.com/watch?v=QHQq9xvEQ8Y&t=33s) 클러치와 1단 → [G 00:37](https://www.youtube.com/watch?v=QHQq9xvEQ8Y&t=37s) 주차 브레이크 해제 → [G 00:41](https://www.youtube.com/watch?v=QHQq9xvEQ8Y&t=41s) 클러치 안내 재등장 → [G 00:43](https://www.youtube.com/watch?v=QHQq9xvEQ8Y&t=43s) 가속 → [G 00:45](https://www.youtube.com/watch?v=QHQq9xvEQ8Y&t=45s) 3m | 세 손과 세 페달이 보인다. 이 구간에서는 출발 전 수리 장면을 확인하지 못했다. |

![하차 후 바깥에서 본 휜 앞바퀴의 숫자 4와 문 위 탑승 표시](images/b0005.jpg)

*ItzVexo · [B 00:05](https://www.youtube.com/watch?v=ToEXiYLrpis&t=5s) · [B0005](explorer.html#timeline/B0005) — 바퀴와 문에 각각 다음 행동이 붙는다. 다음 표본에서 4가 3이 된다.*

![운전석으로 돌아온 뒤 오른쪽 가속 페달을 누르라는 안내](images/b0009.jpg)

*ItzVexo · [B 00:09](https://www.youtube.com/watch?v=ToEXiYLrpis&t=9s) · [B0009](explorer.html#timeline/B0009) — 같은 0m에서 과제가 수리에서 가속으로 바뀐다.*

[관찰] C에서 처음 들어갔던 방은 4/4였다. 이후 1인 수동 방을 만들고 Foot Pedals를 켰다. W 가속·S 제동과 순위 제외가 함께 적혀 있다. 클러치 수동에는 2인 이상이라는 설명이 보인다. **도움을 받는 선택이 기록 경쟁 조건까지 바꾼다.** 키를 실제로 눌렀는지와 순위 서버의 반영은 미확인이다. [C 00:12](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=12s) · [C 00:29](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=29s) · [옵션 근거](explorer.html#systems/SY02)

![1인 수동 방의 Foot Pedals 켜짐과 W·S, 순위표 제외 문구](images/c0032.jpg)

*GodenoTV · [C 00:32](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=32s) · [C0032](explorer.html#timeline/C0032) — GodenoTV 화면의 방 설정 부분. 나중의 개인 신기록과 순위 등재는 별개다.*

#### 길을 따라가다 멈추는 세 가지 이유

[해석] 연료를 채우거나 부품을 살 때, 바퀴를 고칠 때, 그리고 앞을 다시 볼 틈을 만들 때 차를 세운다. 살아서 정차한 동안은 다음 행동을 고를 수 있다. 치명적인 사고나 연료 소진 뒤에는 기록을 확인하고 다음 판에 무엇을 바꿀지 고른다.

![본선의 출발·주행·종료와 주유소·수리 우회, 재도전이 이어진 선택 동선](images/route.svg)

*분석 도식. [B 01:11](https://www.youtube.com/watch?v=ToEXiYLrpis&t=71s)의 주유소 진입, [B 15:15](https://www.youtube.com/watch?v=ToEXiYLrpis&t=915s)의 정비소, [E 06:39](https://www.youtube.com/watch?v=OTQiv8nlXt0&t=399s)의 수리와 [E 03:23](https://www.youtube.com/watch?v=OTQiv8nlXt0&t=203s)의 재출발을 엮었다. 지형과 정차 위치의 고정 순서를 뜻하지 않는다.*

## 4. 화면·공간·연출

<a id="controls"></a>
### 손이 옮겨 갈 때마다 보지 못하는 곳이 생긴다

[관찰] 도로와 거리계는 위, 조향은 왼쪽, 페달과 기어는 아래, 지폐 보관 위치는 오른쪽이다. 연료 노즐과 통은 조수석 앞 톱니 모양 입으로 간다. 지폐를 집을 때는 손과 화면 중심이 함께 오른쪽 아래로 이동한다. 돈을 넣고 곧바로 운전대로 돌아와도 진행 방향을 다시 읽어야 한다. [조작 주석 원본](explorer.html#screens/VS04) · [B 01:54](https://www.youtube.com/watch?v=ToEXiYLrpis&t=114s) · [B 01:58](https://www.youtube.com/watch?v=ToEXiYLrpis&t=118s)

![941m 눈길 정차 장면을 운전대와 페달, 변속기, 연료계, 손 위치로 다시 그린 배치도](images/cockpit.svg)

*분석 도식. [AllThings.How의 조작 설명](https://allthings.how/one-armed-drivers-beginner-guide/)과 [941m 정차 화면](explorer.html#screens/VS09)을 기준으로 그렸다. 화면 비율·조작 판정 범위는 재현하지 않았다.*

#### 눈은 길을, 벌은 계기를 가린다

![속도 0, 연료 57%의 눈 덮인 앞유리 뒤로 오른쪽의 쓰러진 나무와 왼쪽 트럭이 보이는 상황](images/fallen-tree-snowy-mountains.webp)

*[AllThings.How](https://allthings.how/one-armed-drivers-beginner-guide/#hazards-on-the-road-and-how-to-clear-them) · [원본](https://static.allthings.how/wp-content/uploads/2027/01/one-armed-drivers-fallen-tree-snowy-mountains.webp) · [VS09](explorer.html#screens/VS09) — 첫 1,000m 배지까지 59m가 남았다. 연료가 57%여도 길을 고르려면 시야가 필요하다.*

![계기판 앞을 벌이 가리고 문에 주차 브레이크 안내가 겹친 운전석](images/wasp-nest-in-car.webp)

*[AllThings.How](https://allthings.how/one-armed-drivers-beginner-guide/#hazards-on-the-road-and-how-to-clear-them) · [원본](https://static.allthings.how/wp-content/uploads/2027/01/one-armed-drivers-wasp-nest-in-car.webp) · [VS10](explorer.html#screens/VS10) — 손상 경고와 연료를 읽을 곳에 벌이 모였다. 이 장면에서 벌의 직접 피해량은 알 수 없다.*

- **길 위 위험**은 차선을 바꾸거나 늦춰야 한다. 사막·농지·늪지·설산·협곡은 지형 단서다. B의 503m에서 농지가 보이고, E는 2,411m에 늪지를 지난다. 지형표를 한 번의 고정 코스로 그릴 근거는 부족하다. [B 01:11](https://www.youtube.com/watch?v=ToEXiYLrpis&t=71s) · [E 06:17](https://www.youtube.com/watch?v=OTQiv8nlXt0&t=377s) · [D 09:36](https://www.youtube.com/watch?v=Arzx8kYWrU0&t=576s)
- **유리 위 날씨**는 손을 위로 부른다. B는 7,314m에서 앞을 닦고 7,343m에서 손을 페달로 내렸다. E는 빗물을 직접 닦으라는 안내를 받았다. 눈이 유리에 붙는 현상과 도로에 쌓인 눈은 다른 문제다. [B 17:23](https://www.youtube.com/watch?v=ToEXiYLrpis&t=1043s) · [B 17:25](https://www.youtube.com/watch?v=ToEXiYLrpis&t=1045s) · [E 04:28](https://www.youtube.com/watch?v=OTQiv8nlXt0&t=268s)
- **차 안의 물체**는 집을 수 있는 공간을 차지한다. 회전초와 현금이 같이 굴러다니고, 새가 운전대 앞까지 온다. 던지기가 어렵다는 [차종 변경 유저의 반응](https://www.youtube.com/watch?v=1ZwV5_fLtJQ&lc=UgxSdzAjian0Sepn2pJ4AaABAg)은 창문과 손이 만나는 위치를 기기별로 검사할 이유다. [B 00:46](https://www.youtube.com/watch?v=ToEXiYLrpis&t=46s) · [C 03:36](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=216s)

![눈을 문지르는 손과 그 뒤로 부분적으로 드러난 노면](images/b1043.jpg)

*ItzVexo · [B 17:23](https://www.youtube.com/watch?v=ToEXiYLrpis&t=1043s) · [B1043](explorer.html#timeline/B1043) — 닦인 틈으로 도로가 보인다. 정지 사진 한 장으로 눈이 다시 차는 시간을 알 수 없다.*

#### 30초마다 보면 놓치는 것

[관찰] B의 18분 19초에서 00:15부터 30초 간격으로 37장을 골랐다. 목표와 정수 초가 다른 표본은 세 장으로 각각 1초 늦다. 손의 위치를 한 곳에만 분류하고 분류하지 못한 두 장도 분모에 넣었다. **37장 중 25장(67.6%)에서 손은 운전대나 페달에 있었다.** 각각 12장과 13장이다. 표본 번호가 홀수인 장면에서는 운전대가 8 대 5로 앞서고, 짝수인 장면에서는 페달이 8 대 4로 앞선다.

<!-- widget:hands -->

지폐를 지갑에 넣는 동작은 이 표본에 한 번도 걸리지 않았다. 실제로는 01:56~01:58에 잔액이 바뀌고, 10:08~10:10에도 두 번의 변화가 보인다. [해석] 짧은 선택은 간격을 두고 뽑은 장면보다 사건 전후를 이어 볼 때 설명력이 커진다. 이 비율을 플레이 시간이나 클릭 점유율로 환산하지 않았다. [중앙 표본](explorer.html#samples/BT19) · [전체 집계](explorer.html#counts/BC01) · [홀수](explorer.html#counts/BC05) · [짝수](explorer.html#counts/BC06) · [두 번째 입금 구간](explorer.html#ledger/TX04)

## 5. 성장과 경제

<a id="cash"></a>
### 차에 돈이 있어도 지갑은 비어 있다

[관찰] B는 272m에 이미 조수석 쪽에 지폐를 싣고 있다. 503m에서는 주유소 간판을 보고, 552m에서는 건물과 펌프 사이로 들어간다. 566m에 도착해 노즐을 집으려는데 **먼저 돈을 내라는 안내가 뜬다. 잔액은 $0이다.** [B 00:46](https://www.youtube.com/watch?v=ToEXiYLrpis&t=46s) · [B 01:11](https://www.youtube.com/watch?v=ToEXiYLrpis&t=71s) · [B 01:16](https://www.youtube.com/watch?v=ToEXiYLrpis&t=76s) · [B 01:45](https://www.youtube.com/watch?v=ToEXiYLrpis&t=105s)

![가드레일이 끝나는 지점 오른쪽으로 보이는 붉은 띠의 주유소 건물](images/first-gas-station-entrance.webp)

*[AllThings.How](https://allthings.how/one-armed-drivers-beginner-guide/#gas-stations-and-money) · [원본](https://static.allthings.how/wp-content/uploads/2027/01/one-armed-drivers-first-gas-station-entrance.webp) · [VS06](explorer.html#screens/VS06) — 이 사진에서는 355m에 우측 진입로가 보인다. B의 566m와 다른 사례다.*

#### 첫 보상은 어디에 나타나는가

![조수석에서 꺼낸 지폐가 지갑 화살표 위에 있지만 상단 잔액이 0인 모습](images/b0116.jpg)

*ItzVexo · [B 01:56](https://www.youtube.com/watch?v=ToEXiYLrpis&t=116s) · [B0116](explorer.html#timeline/B0116) — 바닥에서 집어 오른쪽 보관 위치까지 옮겼다. 아직 쓸 수 있는 돈은 $0이다.*

![오른쪽 지갑과 상단에 1달러가 반영되고 손이 운전대로 돌아간 모습](images/b0118.jpg)

*ItzVexo · [B 01:58](https://www.youtube.com/watch?v=ToEXiYLrpis&t=118s) · [B0118](explorer.html#timeline/B0118) — 01:57에 $1로 바뀐다. 이 장면에서는 초록색 +$1이 남은 채 다시 운전대를 잡았다.*

[관찰] 이 구간은 **발견 → 잡기 → 넣기 → 입금 표시 → 조작 복귀**로 나뉜다. A도 2,199m, 연료 6%에서 지폐를 쥔 때는 $0이고 다음 화면에서 $1이 된다. [비공식 위키](https://one-armed-drivers.wiki/guides/upgrades-guide/)의 거리당 자동 획득 추측은 수입 계산에서 뺐다. 주행만으로 들어오는 돈의 유무와 액수는 별도 검증이 필요하다. [B 01:57](https://www.youtube.com/watch?v=ToEXiYLrpis&t=117s) · [A 06:45](https://www.youtube.com/watch?v=-zXf09vm5OA&t=405s) · [A 06:46](https://www.youtube.com/watch?v=-zXf09vm5OA&t=406s)

#### 같은 $1을 넣어도 늘어나는 연료는 달랐다

지폐를 슬롯에 넣으면 노즐을 잡으라는 문구와 주유기 쪽 100%가 나타난다. B의 차량 연료계는 그 뒤에도 93%였다. 노즐을 대시보드 입에 맞춰야 계기가 움직인다. 충전 중 배너와 계기의 값도 잠시 달라진다. 아래 계산은 모두 **차량 계기판**을 기준으로 했다. [B 02:20](https://www.youtube.com/watch?v=ToEXiYLrpis&t=140s) · [B 02:22](https://www.youtube.com/watch?v=ToEXiYLrpis&t=142s) · [B 02:23](https://www.youtube.com/watch?v=ToEXiYLrpis&t=143s)

| B의 주유 장면 | 지갑 | 차량 계기 | 읽을 수 있는 범위 |
|---|---|---|---|
| [566m · 02:15~02:24](explorer.html#ledger/TX03) | $1 → $0 | 93 → 100% | +7%p. 상한에 닿았다. |
| [4,326m · 10:33~10:43](explorer.html#ledger/TX05) | $2 → $1 | 49 → 73% | +24%p. 주유 전 51%에서 움직인 뒤의 49%로 비교했다. |
| [같은 곳 · 10:43~10:51](explorer.html#ledger/TX06) | $1 → $0 | 73 → 97% | +24%p. 연속 두 건을 합치면 +48%p다. |
| [6,729~6,735m · 14:24~14:37](explorer.html#ledger/TX07) | $4 → $3 | 67 → 90% | 접근 중 6m 이동이 포함된 순증 +23%p다. |

![연료 노즐이 입을 향하고 위쪽 배너와 차량 계기에 서로 다른 수치가 보이는 모습](images/b0641.jpg)

*ItzVexo · [B 10:41](https://www.youtube.com/watch?v=ToEXiYLrpis&t=641s) · [B0641](explorer.html#timeline/B0641) — 차량 계기 59%, 위쪽 안내 62%. 충전 중인 숫자를 최종량으로 쓰지 않았다.*

![주유기 옆 차의 연료계 97퍼센트와 돈이 떨어졌다는 안내](images/b0651.jpg)

*ItzVexo · [B 10:51](https://www.youtube.com/watch?v=ToEXiYLrpis&t=651s) · [B0651](explorer.html#timeline/B0651) — 같은 곳에서 $2를 써 49%에서 97%로 올랐다. 10:55에는 다시 움직인다.*

[해석] 93%에 넣은 $1과 49%에 넣은 $1은 그 자리에서 돌려받는 양이 다르다. 다음 주유소까지의 거리가 불확실하다면 미리 채우는 선택에는 보험의 가치도 있다. 이 네 건으로 리터당 가격이나 가장 이득인 주유 시점을 정할 수 없다.

#### 경품을 받아도 직접 먹여야 한다

[관찰] C의 618m 갓길 기계에서는 버튼을 누르고 그림이 멈출 때까지 기다린다. 연료통 그림이 가운데에 오면 손잡이를 당겨 연다. 02:38에는 사용 불가로 바뀌고, 02:41에는 손이 운전대로 돌아가며 조수석에 빨간 통이 보인다. 03:48에는 앞쪽 왼편에 점선과 기계가 보이고, 2,821m에서도 버튼에 손을 뻗는다. 일부 장면만으로 고정 간격이나 재사용 시간을 정할 수 없다. [C 02:31](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=151s) · [C 02:36](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=156s) · [C 02:41](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=161s) · [C 03:48](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=228s) · [C 10:18](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=618s)

![갓길 기계에 손을 뻗고 돈과 연료통 그림이 돌아가는 화면](images/c0153.jpg)

*GodenoTV · [C 02:33](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=153s) · [C0153](explorer.html#timeline/C0153) — 그림이 돌아가는 동안 지갑은 $0이다. 표시된 경품 확률은 확인하지 못했다.*

![덮개가 열린 기계에 비활성 안내가 뜬 화면](images/c0158.jpg)

*GodenoTV · [C 02:38](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=158s) · [C0158](explorer.html#timeline/C0158) — 덮개를 연 뒤 기계가 사용 불가로 표시된다. 이후 실내에 통이 보인다.*

![조수석 발밑에서 든 빨간 연료통이 계기판 옆 입에 닿아 놓으라는 문구가 보이는 장면](images/c0447.jpg)

*GodenoTV · [C 07:27](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=447s) · [C0447](explorer.html#timeline/C0447) — 2,085m에서 빨간 통을 입에 댄다. 이 통과 618m 경품이 같은 물건인지는 모른다.*

C의 07:27에는 잔액 $5, 연료 56%다. 07:28 안에서 통이 작아지고 계기 숫자가 56→61→73%로 바뀐다. 07:29에는 붉은 조각과 83%, 잔액 $5가 보인다. 07:31에는 85%와 $7이다. [추정] 통이 연료를 올렸다는 해석과 맞는다. 직전·직후 지폐도 정리했으므로 **$2 수입과 29%p 상승을 하나의 상품 효과로 묶지 않았다.** [같은 초의 변화](explorer.html#timeline/C0448) · [통을 넣은 구간](explorer.html#ledger/TX10) · [전체 정리 구간](explorer.html#ledger/TX11)

#### 쓸 곳을 지나면 $6도 연료가 되지 않는다

![눈길에서 연료가 바닥났다는 경고와 속도 18, 현금 6달러가 표시된 조종석](images/g2559.jpg)

*holygrail · [G 42:39](https://www.youtube.com/watch?v=QHQq9xvEQ8Y&t=2559s) · [G2559](explorer.html#timeline/G2559) — 3,591m에서 계기는 −0%로 보인다. 차는 아직 움직이며 지갑에는 $6가 남았다.*

![연료 소진으로 종료된 뒤 신기록 3,595m와 티켓 6장이 나온 화면](images/g2567.jpg)

*holygrail · [G 42:47](https://www.youtube.com/watch?v=QHQq9xvEQ8Y&t=2567s) · [G2567](explorer.html#timeline/G2567) — 정지 뒤 나온 결과다. 재도전 0/3, 부활 45 Robux와 로비 버튼이 보인다.*

[관찰] G의 후반 차량은 두 페달과 H자 기어를 쓴다. 3,363m의 11%가 3,580m에서 1%로 줄고, 고갈 경고가 나타난 뒤에도 거리계가 4m 더 늘어난다. 속도 0에서 하차하고 정산으로 넘어간다. **현금은 $6 그대로였고 보상은 별도 줄의 티켓 6장**이다. 둘 사이의 환전이나 다음 판 현금 이월을 뒷받침하는 장면은 없다. [G 42:14](https://www.youtube.com/watch?v=QHQq9xvEQ8Y&t=2534s) · [G 42:37](https://www.youtube.com/watch?v=QHQq9xvEQ8Y&t=2557s) · [G 42:41](https://www.youtube.com/watch?v=QHQq9xvEQ8Y&t=2561s) · [G 42:43](https://www.youtube.com/watch?v=QHQq9xvEQ8Y&t=2563s) · [연료 소진 기록](explorer.html#finishes/FN08)

<a id="parts"></a>
### 정비소에서 다시 차 안을 보게 만드는 가격표

[관찰] 주유기 옆 건물에 차를 넣고 정차하면 문으로 내려 강화를 보라는 안내가 뜬다. 외부 시점에서 부품을 바꾸면 먼저 차량 모양이 변한다. **장착 여부는 체크 위치, 장착 문구, 잔액을 함께 봐야 한다.** 잠긴 니트로도 차 뒤에 미리 보인다. [B 03:01](https://www.youtube.com/watch?v=ToEXiYLrpis&t=181s) · [B 15:15](https://www.youtube.com/watch?v=ToEXiYLrpis&t=915s) · [로비 해금 요구](explorer.html#workshop/WS13)

#### 잔액 부족 뒤에 갈린 두 선택

- **B는 떠났다.** $4에서 주유에 $1을 쓰고, $3으로 $4 바퀴를 눌러 거절당했다. 다른 부품을 둘러본 뒤 같은 $3으로 다시 탔다. [B 15:23](https://www.youtube.com/watch?v=ToEXiYLrpis&t=923s) · [B 15:36](https://www.youtube.com/watch?v=ToEXiYLrpis&t=936s)
- **C는 차 안으로 돌아갔다.** 2,085m에서 $2로 $4 바퀴를 눌렀다. 조수석 쪽의 지폐와 통을 정리해 $7이 되자 $4 바퀴와 V6를 다시 둘러봤다. 최종 선택은 $6짜리 레이싱 슬릭이었다. 차에는 $1이 남았다. [C 07:16](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=436s) · [C 07:31](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=451s) · [C 07:36](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=456s) · [장착 확인](explorer.html#workshop/WS27)

![정비소에서 6달러 레이싱 슬릭을 선택했으나 검은 기본 바퀴에 체크가 남은 상태](images/c0470.jpg)

*GodenoTV · [C 07:50](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=470s) · [C0470](explorer.html#timeline/C0470) — 현금 $7. 바퀴는 금색으로 보이지만 기본 타이어가 체크돼 있다.*

![금색 레이싱 슬릭에 체크가 옮겨 붙고 잔액이 1달러로 바뀐 차량](images/c0473.jpg)

*GodenoTV · [C 07:53](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=473s) · [C0473](explorer.html#timeline/C0473) — 현금 $1. 금색 바퀴로 체크가 옮겨갔다. 포르투갈어 NO CARRO는 차에 장착됐다는 뜻이다.*

<!-- widget:budget -->

[해석] B가 주유를 건너뛰었다면 표시 가격은 충족했을 것이다. 남은 연료로 얼마나 더 달렸을지, 그 부품을 샀을지는 알 수 없다. C의 사례가 주는 설계 단서는 더 구체적이다. **부족한 이유를 알면 지금 있는 장소에서 해결을 시도할 수 있다.**

#### 가격은 같아도 손을 덜어 주는 방식은 다르다

| 장착 후보 | 현금 | 화면상 장점 | 부담 또는 한계 |
|---|---|---|---|
| [오프로드 바퀴](explorer.html#workshop/WS11) | $4 | 젖은 길 접지 +40%, 진흙 대응 | 최고 속도 −5%, 연료 사용 +12% |
| [레이싱 슬릭](explorer.html#workshop/WS26) | $6 | 마른 길 접지 +25%, 가속 +10% | 비·얼음·진흙에 취약 |
| [스파이크 바퀴](explorer.html#workshop/WS25) | $5 | 빙판 미끄럼 완화 | 연료 사용 +35% |
| [V6](explorer.html#workshop/WS14) / [V8](explorer.html#workshop/WS17) | $4 / $8 | 가속 +20 / +45%, 최고 속도 +8 / +16% | 연료 사용 +10 / +25% |
| [지붕 조명](explorer.html#workshop/WS09) | $5 | 밤에 더 멀리, 안개 속에서 조금 더 잘 보인다 | 천장 스위치 안내가 있다. 실제 가시거리는 미측정 |
| [앞유리 와이퍼](explorer.html#workshop/WS16) | $4 | 오염 시 10초에 최대 한 번 자동 청소 | 유리 위쪽은 손으로 닦는다 |

*표의 효과는 정비소 설명에서 읽었다. 같은 노면·속도에서의 실제 물성은 측정하지 않았다. [거래와 미리보기 36건](explorer.html#workshop)*

#### 자동화가 남겨 놓은 일

[관찰] C는 4,792m에서 금색 타이어를 수리한다. 그 뒤 4,796m 정비소에도 슬릭이 장착된 채다. 앞선 구매와 거리계로 2,711m 차이다. $6을 들고 V6를 보다가 같은 가격의 와이퍼를 사서 $2가 남는다. 16:08에는 날이 올라간다. [C 15:42](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=942s) · [C 15:56](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=956s) · [C 15:58](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=958s) · [C 16:08](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=968s)

![와이퍼 항목에 체크가 붙고 지갑에 2달러가 남은 정비소](images/c0961.jpg)

*GodenoTV · [C 16:01](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=961s) · [C0961](explorer.html#timeline/C0961) — 기본 엔진은 그대로다. $4 차감과 체크 이동을 같이 보면 어떤 부품을 샀는지 알 수 있다.*

![유리 위쪽에 흰 손이 닿고 아래쪽에 검은 와이퍼 날이 올라간 눈길](images/c1445.jpg)

*GodenoTV · [C 24:05](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=1445s) · [C1445](explorer.html#timeline/C1445) — 7,887m, 속도계 33. 손과 와이퍼가 같은 화면에 있다.*

[해석] 와이퍼의 효용은 닦는 일을 얼마나 줄여서 조향으로 복귀할 틈을 주는지에 달렸다. C는 유리 → 운전대 → 제동 페달 → 유리로 손을 옮겼다. 와이퍼를 산 사람에게도 이 순서는 남았다. 완전 자동화 실험에서는 닦는 횟수와 함께 동승자가 맡을 일이 남는지도 살핀다. [C 23:59](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=1439s) · [C 24:00](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=1440s) · [C 24:03](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=1443s) · [동시 작동](explorer.html#workshop/WS36)

## 6. 수익화

<a id="shop"></a>
### 세 곳에서 파는 부품을 구별해야 한다

[관찰] 로비에서 업그레이드를 샀는데 주행 중 찾지 못했다는 댓글과, 출발할 때 살 권리가 열린다고 이해한 다른 사람의 댓글이 함께 있다. V8을 찾지 못했다는 별도 사례도 있다. 실제 미지급과 사용법 혼동은 원인을 따로 조사해야 한다. [V8 사례](explorer.html#reactions/RE07) · [로비 구매자](explorer.html#reactions/RE08) · [다른 이용자의 설명](explorer.html#reactions/RE09)

| 장소 | 지불 수단 | 플레이어가 알고 싶은 것 | 판독 근거 |
|---|---|---|---|
| 로비 차고 | 티켓 | 어느 부품이 새로 열리는가 | Blown V8 30장, 제설판 15장, 니트로 25장. 세 종류 해금이 배지 조건이다. [Fully Upgraded](explorer.html#badges/BA12) |
| 출발 전 상점 | 티켓, 추가 강화에 Robux | 이번 차에 지금 무엇을 달 수 있는가 | V6·스파이크·오프로드·슬릭·조명·와이퍼 각 5장 표본. 니트로와 제설판에는 잠금 표시. [첫 페이지](explorer.html#screens/VS14) · [둘째 페이지](explorer.html#screens/VS15) |
| 도로 정비소 | 이번 주행의 현금 | 지금 가진 돈으로 어느 노면에 대비할까 | V6 $4, V8 $8, 슬릭 $6, 와이퍼 $4. 니트로에는 로비 해금 요구. [V6](explorer.html#workshop/WS14) · [V8](explorer.html#workshop/WS17) · [잠금](explorer.html#workshop/WS13) |

![로비 차고의 엔진 30장, 제설판 15장, 니트로 25장과 녹색 차](images/garage-upgrades-prices.webp)

*[AllThings.How](https://allthings.how/one-armed-drivers-badges/#fully-upgraded) · [원본](https://static.allthings.how/wp-content/uploads/2027/01/one-armed-drivers-garage-upgrades-prices.webp) · [VS16](explorer.html#screens/VS16) — 표시가 합계 70장. Blown V8과 도로에서 $8로 미리 본 V8은 이름도 단계도 다르다.*

[추정] 로비 보드는 좋아요·즐겨찾기·그룹 가입 조건과 25장을 함께 보여 준다. 전부 받았다고 가정해도 세 부품 70장까지 **45장**이 더 필요하다. Blown V8만 목표로 하면 5장 부족하다. 지금 와이퍼에 5장을 먼저 쓰면 10장이 부족해진다. 보드 실제 지급이나 반복 수령은 확인하지 못했다. 티켓 수입의 차이가 커서 필요한 판 수는 고정하지 않았다. [보드 화면](explorer.html#screens/VS01) · [70−25 계산](explorer.html#economy/EC12) · [당장 쓰는 비용](explorer.html#economy/EC13)

#### 티켓이 남아도 Robux가 보이는 순간

[확인] [추가 강화 상품 설명](https://apis.roblox.com/developer-products/v1/developer-products/3750862261/details)은 티켓으로 강화를 두 번 한 뒤라고 명시한다. [관찰] D의 연속 재시도에서는 **잔액 부족**과 **강화 횟수**를 구분할 단서가 있다.

1. 03:07에 22장. 조명에 장착 표시가 붙으며 17장, V6를 고른 뒤 12장이 남는다. 방금 5장이던 스파이크 바퀴가 V8과 함께 19 Robux로 바뀐다. [D 03:07](https://www.youtube.com/watch?v=Arzx8kYWrU0&t=187s) · [D 03:09](https://www.youtube.com/watch?v=Arzx8kYWrU0&t=189s) · [D 03:11](https://www.youtube.com/watch?v=Arzx8kYWrU0&t=191s) · [D 03:13](https://www.youtube.com/watch?v=Arzx8kYWrU0&t=193s)
2. 1,919m에서 받은 1장을 더해 다음 상점은 13장이다. V6와 조명이 다시 5장이다. 이번 주행에 V6가 장착됐다는 알림이 뜰 때 화면 잔액은 13장 그대로다. 이어 V8은 10장이다. 선택 뒤 3장이 남고, 다음 엔진은 잠김, 스파이크 바퀴는 19 Robux다. [D 05:01](https://www.youtube.com/watch?v=Arzx8kYWrU0&t=301s) · [D 05:08](https://www.youtube.com/watch?v=Arzx8kYWrU0&t=308s) · [D 05:13](https://www.youtube.com/watch?v=Arzx8kYWrU0&t=313s) · [D 05:15](https://www.youtube.com/watch?v=Arzx8kYWrU0&t=315s) · [D 05:16](https://www.youtube.com/watch?v=Arzx8kYWrU0&t=316s)
3. E는 잔액이 2장뿐인데도 V6와 스파이크에 5장 가격이 남아 있다. 잔액이 모자라면 곧바로 Robux로 바뀐다는 설명과 맞지 않는다. [E 03:23](https://www.youtube.com/watch?v=OTQiv8nlXt0&t=203s)

![티켓 12장이 남았지만 V8과 스파이크 바퀴는 각각 19 Robux인 출발 전 상점](images/d0193.jpg)

*Lutrius · [D 03:13](https://www.youtube.com/watch?v=Arzx8kYWrU0&t=193s) · [D0193](explorer.html#timeline/D0193) — 앞서 5장씩 두 번 썼다. 다른 사람을 기다리는 1/2도 보인다.*

![다음 재도전의 같은 출발 전 상점에서 V8에 10티켓, 스파이크에 5티켓이 표시된 모습](images/d0315.jpg)

*Lutrius · [D 05:15](https://www.youtube.com/watch?v=Arzx8kYWrU0&t=315s) · [D0315](explorer.html#timeline/D0315) — 이 판에는 V6 장착 알림과 함께 13장이 보인다. 개인별·차량별 구매 한도는 미확인이다.*

[해석] 살 때 보여 줄 최소 정보는 **열리는 권리, 이번 판에 드는 돈, 지금 장착됐는지** 세 가지다. 예를 들어 로비에서는 다음 상점의 위치와 추가 비용 여부를, 출발 전에는 팀원이 이미 단 부품과 남은 티켓 구매 가능 횟수를 보여 준다. 정확한 한도와 계정 귀속을 검증한 뒤 적용할 제안이다.

#### 판매 목록과 화면 가격을 나란히 보기

[확인] 조사 시점의 공식 목록에는 [패스 두 종류](https://apis.roblox.com/game-passes/v1/universes/10785898290/game-passes?passView=Full&pageSize=100)와 [개발자 상품 아홉 종류](https://apis.roblox.com/developer-products/v2/universes/10785898290/developerproducts?limit=100)가 판매 중으로 표시됐다. 가격 단위는 Robux다.

| 선택 순간 | 목록가 | 제공 내용과 검증 범위 |
|---|---:|---|
| [Fuel Tank](explorer.html#products/PR01) · [Repair Hammer](explorer.html#products/PR02) | 각 79 | API 효과 설명은 비었다. [공략](https://allthings.how/one-armed-drivers-upgrades/#cosmetics-and-game-passes)은 출발 때 통 지급, 한 바퀴 두 번 타격이라고 설명한다. 파손 두 개라면 9+9에서 2+2로 14타 절감 가정이다. 하차 시간은 남는다. |
| [Revive](explorer.html#products/PR03) | 45 | 한 판 한 번 전원이 사망 지점에 복귀한다는 문구다. 연료와 깨끗한 유리, 차내 물건 유지가 명시됐다. 주유량·바퀴·기록 인정은 미확인이다. |
| [Shop Upgrade 1](explorer.html#products/PR04)~[4](explorer.html#products/PR07) | 19 / 29 / 49 / 99 | 두 번 강화한 뒤의 상품이다. 영상에서 19를 봤다. 번호별 실제 노출 순서와 선택 품목은 미확인이다. |
| [Toyoka Drifter Pack](explorer.html#products/PR08) | 199 | 드리프트 차량·Sakura 외장과 티켓 50장. 공략의 차량 단독 100티켓과 분리했다. 묶음으로 티켓 환율을 계산할 수 없다. |
| [Gesture Pack](explorer.html#products/PR09) · [Winter Bundle](explorer.html#products/PR10) | 79 / 99 | 손짓 3개와 산타 장식·장갑이다. 겨울 묶음은 1월 1일까지로 표기됐지만 종료 시각이나 실제 구매 가능 여부는 확인되지 않는다. |
| [Premium Case](explorer.html#products/PR11) | 59 | 장갑 10종 중 하나. 등급별 Rare 80%, Legendary 19%, ??? 1%다. 중복 보상은 8티켓이다. 각 장갑의 확률이나 중복률은 알 수 없다. |

[관찰] 부활은 A·D·E·G에서 45, C에서 24였다. 수리 망치는 D 간판 79, C 간판 36이었다. Roblox에 [지역별 가격 제도](https://create.roblox.com/docs/production/monetization/regional-pricing)가 있지만 이 차이의 원인을 지역·할인·빌드 중 하나로 특정하지 못했다. 결제창에서 실제로 청구된 금액과 판매량은 미확인이다. [C 간판](explorer.html#prerun/PS32) · [D 00:06](https://www.youtube.com/watch?v=Arzx8kYWrU0&t=6s) · [C 부활](explorer.html#finishes/FN02) · [D 부활](explorer.html#finishes/FN03)

## 7. 유저 이해

<a id="audience"></a>
### 유입과 이탈을 어디서 확인할까

[관찰] 영상 4편의 기본 정렬 첫 응답에서 원댓글 51건을 보고 사례 12건을 골랐다. 동승 반례와 지폐 선택을 찾기 위해 두 편의 원댓글 12건을 따로 살펴 세 건을 보탰다. 언어·게시자·노출 순서가 달라 빈도를 만족도나 발생률로 환산할 수 없다. 답글은 분모에서 제외했다. [영상별 표집](explorer.html#sampling) · [익명 요약 15건](explorer.html#reactions)

| 관찰 | 검증하려는 해석 | 다음에 볼 행동 |
|---|---|---|
| [직접 해 본 뒤 다른 사람의 영상을 찾았으나 못 찾음](explorer.html#reactions/RE10) | 게임이 영상 검색을 부를 수 있다. 영상에서 게임으로의 유입은 따로 봐야 한다. | 외부 유입 경로와 게임 안 공유 이후 합류를 구분한다. |
| [이해했다는 말 직후의 사고](explorer.html#reactions/RE05) · [지폐의 가치 질문](explorer.html#reactions/RE15) | 선택 직전과 결과를 함께 보면 친구에게 설명하기 쉬울 수 있다. | 사고 화면에서 공유한 뒤 초대 수락, 실제 같은 차 출발까지 추적한다. |
| [산 부품을 찾지 못함](explorer.html#reactions/RE08) · [새 차에서 물건을 버리기 어려움](explorer.html#reactions/RE06) | 이해하기 힘든 구매와 목표 지점에 닿지 않는 조작은 다른 이탈 원인이다. | 해금 뒤 장착까지 걸린 시간, 창문 재시도와 그 직후 종료를 따로 본다. |
| [모래폭풍 제안](explorer.html#reactions/RE11) · [뜻이 불명확한 충돌 언급](explorer.html#reactions/RE12) | 커뮤니티에 제안과 모호한 표현이 함께 있다. | 개발자 공지와 장애 로그가 없으면 출시 기능이나 앱 오류로 집계하지 않는다. |

**이어서 볼 추가 분석** · [A1. 유저 연령대와 커뮤니티 운영](#ops) · [A2. 숏폼 확산과 제보, 가입 선물](#spread)

[관찰] 이 게임이 맞다고 확인한 쇼츠 10편의 조회수는 합쳐 52,787회다. 규칙 소개와 돌발 사고, 친구와 손을 나눠 맡는 장면이 퍼졌다. 검색 1위인 766만 회 영상은 다른 게임이라 뺐다. [영상별 기록](data/shorts.csv)

[미확인] 이 게임의 유저 연령 비율. Roblox는 게임별 나이 통계를 [제작자와 분석 권한이 있는 그룹 구성원에게만](https://create.roblox.com/docs/production/analytics/demographics) 보여 준다. 제작사가 화면을 공개해야 알 수 있다.

[미확인] 틱톡에서 퍼진 범위. 로그인 없이 연 태그 화면에서 영상 수와 조회수를 읽을 수 없었다. 앱에서 태그별 상위 영상을 기록하면 확인할 수 있다.

## 8. 소셜과 커뮤니티 운영

<a id="crew"></a>
### 친구가 맡을 일은 주행 중에도 바뀐다

[관찰] D의 로비에서 중앙 방은 친구 전용 수동 2/2다. 옆방의 ‘수동+클러치’와 다르다. 출발 후 갈색 손은 주로 운전대를 잡고 흰 손은 페달을 맡는다. 중요한 장면은 역할이 바뀔 때 나온다. [D 00:13](https://www.youtube.com/watch?v=Arzx8kYWrU0&t=13s) · [D 01:15](https://www.youtube.com/watch?v=Arzx8kYWrU0&t=75s) · [D 01:45](https://www.youtube.com/watch?v=Arzx8kYWrU0&t=105s)

![갈색 손은 운전대를 잡고 흰 손은 앞을 가로막은 까마귀를 잡은 차 안](images/d0345.jpg)

*Lutrius · [D 05:45](https://www.youtube.com/watch?v=Arzx8kYWrU0&t=345s) · [D0345](explorer.html#timeline/D0345) — 한 명이 새를 잡는 사이에도 다른 손은 운전대에 남는다.*

![한 손은 운전대를 유지하고 다른 손이 달리면서 눈을 걷는 장면](images/d0495.jpg)

*Lutrius · [D 08:15](https://www.youtube.com/watch?v=Arzx8kYWrU0&t=495s) · [D0495](explorer.html#timeline/D0495) — 속도계 67. 흰 손은 앞서 오른쪽 페달에 있었고 이후 다시 그쪽으로 돌아간다.*

| 손이 필요한 순간 | 관찰 | 달라지는 판단 |
|---|---|---|
| 2인 · 변속 | [D 03:18](https://www.youtube.com/watch?v=Arzx8kYWrU0&t=198s)에는 흰 손이, [D 06:46](https://www.youtube.com/watch?v=Arzx8kYWrU0&t=406s)에는 갈색 손이 H자 기어를 잡는다. | 같은 손 색에 직업이 고정된 것으로 보기 어렵다. |
| 2인 · 눈길 | [D 07:46](https://www.youtube.com/watch?v=Arzx8kYWrU0&t=466s) 페달 → [D 08:15](https://www.youtube.com/watch?v=Arzx8kYWrU0&t=495s) 유리 → [D 08:46](https://www.youtube.com/watch?v=Arzx8kYWrU0&t=526s) 페달. 그동안 세 표본 모두 갈색 손은 조향 위치다. | 조향을 유지한 채 다른 사람이 시야를 확보할 수 있다. |
| 3인 · 클러치 | [G 00:41](https://www.youtube.com/watch?v=QHQq9xvEQ8Y&t=41s) 왼쪽 페달과 기어 → [G 00:45](https://www.youtube.com/watch?v=QHQq9xvEQ8Y&t=45s) 운전대·기어·가속. | 손이 하나 더 있어도 출발 순서를 맞춰야 한다. |
| 여러 손 · 새 떼 | [A 07:07](https://www.youtube.com/watch?v=-zXf09vm5OA&t=427s)과 [A 07:09](https://www.youtube.com/watch?v=-zXf09vm5OA&t=429s)에서 새를 잡은 손 색이 다르다. [A 07:36](https://www.youtube.com/watch?v=-zXf09vm5OA&t=456s)에는 네 색이 보인다. | 함께 돕는 경우와 같은 물건을 서로 빼앗는 경우를 장면만으로 가르기 어렵다. |

[관찰] 형제와 타니 생각보다 쉬웠다는 경험과 친구와 놀아도 어려웠다는 경험이 모두 있다. 친구와 다퉜다는 반응도 나왔다. 4명이 조향·가속·클러치·변속을 맡는 영상을 보고 싶다는 댓글은 실제 플레이 경험과 분리했다. [쉬워졌다는 경험](explorer.html#reactions/RE02) · [여전히 어렵다는 경험](explorer.html#reactions/RE14) · [마찰](explorer.html#reactions/RE13) · [시청 희망](explorer.html#reactions/RE04)

[해석] ‘담당자가 정해진 뒤에는 다른 사람이 만지지 못한다’는 규칙은 위의 구조를 해칠 수 있다. 첫 1분에 누가 조향할지만 자율로 표시해 보고, 위기 때 다른 사람이 대신 잡을 여지를 남긴다. 같은 두 명이 **다음 판에도 같은 차에 탔는지**를 본다.

#### 어떤 순간을 다시 보여 주고 싶은가

C 영상의 시청자는 운전에 익숙해졌다고 말한 직후의 사고를 웃긴 장면으로 꼽았다. 실제로 03:40에는 핸들, 03:42에는 가까워진 가드레일과 페달 쪽 손, 03:43에는 먼지와 양쪽 경고가 보인다. 03:55에는 직접 수리하고, 04:06에는 속도계에 8이 보인다. 04:16에는 거리계가 1,334m로 늘고 손은 운전대에 있다. [해석] 다 안다고 생각한 순간에 빗나가고도 스스로 만회할 수 있는 반전이 한 편의 이야기로 남는다. 발언은 댓글 요약이며 당시 조작 실수의 원인은 미확인이다. [시청자 지목](explorer.html#reactions/RE05) · [C 03:40](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=220s) · [C 03:42](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=222s) · [C 03:43](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=223s) · [C 03:55](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=235s) · [C 04:06](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=246s) · [C 04:16](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=256s)

[미확인] [입금 직전](https://www.youtube.com/watch?v=ToEXiYLrpis&t=112s)과 [주유 중](https://www.youtube.com/watch?v=ToEXiYLrpis&t=135s) 영상을 다시 재생했으나 청취 환경에서 효과음을 판독하지 못했다. 실제 게임의 무음 여부와 편집음은 판단할 수 없다.

[해석] 소리를 검증할 때는 먼저 연료와 바퀴 경고를 구별할 수 있는지 본다. 그다음에는 손이 지폐에 닿은 때와 실제 입금, 한쪽 수리와 양쪽 수리의 완료음을 달리해 본다. 도로를 보며 결과를 알아차리는지 확인하고, 음소거 조건에서도 위치와 숫자만으로 같은 판단이 가능한지 비교한다. [음향 판독 실험](explorer.html#experiments/EX08)

<a id="goals"></a>
### 개인 최고, 순위, 배지는 다른 목표다

[관찰] 출발 구역 옆 나무 보드는 최고 거리를 자동·수동·수동+클러치로 나눈다. 자동 보드에는 SOLO·DUO·TRIO·SQUAD 탭이 보인다. 클러치 보드는 세 칸으로 보이고 방 설정에는 2인 이상이 적혀 있다. 다른 탭을 눌러 실제 집계가 분리되는지 확인하지 못했다. [G 00:06](https://www.youtube.com/watch?v=QHQq9xvEQ8Y&t=6s) · [G 00:08](https://www.youtube.com/watch?v=QHQq9xvEQ8Y&t=8s) · [C 00:12](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=12s)

![자동 변속 최고 거리 순위판 위쪽의 솔로, 듀오, 트리오, 스쿼드 탭](images/g0008.jpg)

*holygrail · [G 00:08](https://www.youtube.com/watch?v=QHQq9xvEQ8Y&t=8s) · [G0008](explorer.html#timeline/G0008) — 자동 보드 상단만 인용했다. 이름과 점수를 순위 데이터로 수집하지 않았다.*

- **나와의 비교**는 로딩에서도 시작된다. D는 7,490m, G는 1,029m를 넘으라는 안내를 받는다. E는 4,287m 신기록 다음에 로비 명찰이 같은 거리로 바뀌었다. [D 00:17](https://www.youtube.com/watch?v=Arzx8kYWrU0&t=17s) · [G 00:20](https://www.youtube.com/watch?v=QHQq9xvEQ8Y&t=20s) · [E 09:15](https://www.youtube.com/watch?v=OTQiv8nlXt0&t=555s)
- **다른 사람과의 비교**는 로비 명찰과 순위판으로 가능하다. 0m와 9,110m가 나란히 보이는 사진도 있다. 친구 전용 입장과 친구 순위는 구분해야 한다. 전 세계·서버·친구 중 집계 범위, 갱신 주기, 등수 보상, 부활 후 인정 여부는 미확인이다. [로비 명찰](explorer.html#screens/VS01) · [순위 근거](explorer.html#systems/SY23)
- **개별 목표**는 달리는 중에도 드러난다. G는 거리계 3,517m에서 오른쪽 아래 3,500m 배지 알림이 보였다. 이후 3,591m에서 연료 고갈 경고가 보였고 3,595m에 멈췄다. 지급이 정확히 17m 늦었다고 해석하지 않았다. [G 42:28](https://www.youtube.com/watch?v=QHQq9xvEQ8Y&t=2548s) · [G 42:47](https://www.youtube.com/watch?v=QHQq9xvEQ8Y&t=2567s)

#### 10,000m부터 다음 표시까지 5,000m

[확인] [공식 배지 15종](https://badges.roblox.com/v1/universes/10785898290/badges?limit=100&sortOrder=Asc) 중 한 판 거리 배지는 8개다. 8,500→10,000m는 1,500m 차이지만 이후에는 5,000m씩 늘어난다. C의 마지막 9,239m를 대입하면 다음 거리 조건까지 **761m**다. 그 사용자의 실제 목표나 25,000m 이후의 종점은 확인하지 못했다.

<!-- widget:badges -->

| 한 판 거리 | 직전 목표와 차이 | 누적 수여 건 | 알파 배지 대비 |
|---|---:|---:|---:|
| [1,000m](explorer.html#badges/BA04) | 출발부터 1,000m | 3,276,533 | 59.487% |
| [3,500m](explorer.html#badges/BA05) | 2,500m | 1,268,035 | 23.022% |
| [6,500m](explorer.html#badges/BA06) | 3,000m | 421,164 | 7.646% |
| [8,500m](explorer.html#badges/BA07) | 2,000m | 217,988 | 3.958% |
| [10,000m](explorer.html#badges/BA08) | 1,500m | 122,519 | 2.224% |
| [15,000m](explorer.html#badges/BA09) | 5,000m | 33,666 | 0.611% |
| [20,000m](explorer.html#badges/BA10) | 5,000m | 12,559 | 0.228% |
| [25,000m](explorer.html#badges/BA11) | 5,000m | 5,019 | 0.091% |

*2027년 1월 1일 11:20 UTC. 각 누적 건수 ÷ [Alpha Release 5,508,000건](explorer.html#badges/BA01) × 100이다. 같은 날 시작한 이용자를 따라간 자료가 아니므로 각 구간의 이탈률, 한 판 생존율, 보상 확률을 계산할 수 없다.*

거리 외에도 첫 탑승·첫 충돌, 차고 세 강화 해금, 최고 속도, 협곡 낙석 사망, 사막 비밀 장식 발견이 있다. [해석] 최고 기록 경신이 멀게 느껴지는 구간에서는 다른 방식으로 한 판의 목적을 세울 수 있다. 실제로 후반 플레이어가 장식 때문에 돌아왔는지는 별도 조사해야 한다. [첫 충돌](explorer.html#badges/BA03) · [최고 속도](explorer.html#badges/BA13) · [낙석](explorer.html#badges/BA14) · [사막 장식](explorer.html#badges/BA15)

**이어서 볼 추가 분석** · [A1. 유저 연령대와 커뮤니티 운영](#ops) · [A2. 숏폼 확산과 제보, 가입 선물](#spread)

[확인] 버그와 제안은 Roblox 그룹에서 받는다. [관찰] 팬 위키는 제작자가 많은 글에 답하지만 버그 목록과 글로 된 수정 기록은 없다고 전한다.

[미확인] 제보가 실제로 고쳐지는 비율과 걸리는 시간. 그룹 게시판은 로그인해야 읽을 수 있고 수정 기록이 공개되지 않았다. 게시판 글과 이후 버전을 짝지어 기록하면 확인할 수 있다.

[미확인] 티켓 25장 선물의 효과. 하루 단위 즐겨찾기 비율에 뚜렷한 변화가 없고 도입일도 공개되지 않았다. 제작사의 지급 기록이나 선물 유무를 나눈 실험이 필요하다.

## 9. 라이브 운영

<a id="live"></a>
### 공지 시간과 도로에서 일어난 사건

| 공개 자료 | UTC 일정 | 무엇을 확인했나 |
|---|---|---|
| [NEW CAR!](explorer.html#events/EV01) | 12월 26일 20:00:54~27일 07:06:54 · 11시간 6분 | 드리프트에 어울리는 새 차 예고다. 차량 획득 기간이나 무료 지급 기록은 없다. |
| [NEW ROAD EVENTS!](explorer.html#events/EV02) | 12월 31일 19:00:17~20:00:17 · 1시간 | 주행 중 무작위 사건을 추가한다는 안내다. 공지 기록 생성은 28일 23:24 UTC다. |
| [겨울 묶음](explorer.html#products/PR10) | 설명상 1월 1일까지 | 기간 표기가 있는 판매 상품이다. 게임 안 시즌 행사나 참가 보상으로 볼 근거는 없다. |
| [C 02:33](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=153s) · [C 10:18](https://www.youtube.com/watch?v=HDI4R7vLcLY&t=618s) | 영상 02:33과 10:18 | 갓길 기계를 서로 다른 거리에서 만났다. 버튼·추첨·수령·운전 복귀가 이어지지만 재등장 주기는 모른다. |

조회 당시 두 공식 일정 모두 예정 종료 시각이 지나 있었다. API의 상태 필드에는 active가 남아 있었다. 두 일정 모두 게임 안 타이머, 입장 마감, 실제 진행 시간, 반복 주기, 참가 보상과 사용처는 확인하지 못했다. [낙석 배지](explorer.html#badges/BA14)는 12월 18일, [사막 장식 배지](explorer.html#badges/BA15)는 21일에 생성됐다. 배지 생성일만으로 실제 등장 시점을 알 수 없어 둘을 31일의 신규 사건으로 집계하지 않았다. [공식 일정 원문](https://apis.roblox.com/virtual-events/v1/universes/10785898290/virtual-events?limit=50) · [마지막 게시 기록](explorer.html#publish/PUB04)

구간 최고점은 도로 사건 공지 기록이 만들어진 **뒤**, 예정 시작보다 **약 25시간 앞**에 있었다. 31일 19시와 20시 가까운 표본은 36,181→34,358명(−5.04%)이다. 두 표본 모두 공식 경계보다 약 15초 이르다. 전날 같은 구간도 38,451→37,697명(−1.96%)이었다. 최신 수정 시각은 31일 19:11:31로 일정 안에 있지만 실제 접속자가 받은 빌드, 연말 효과와 노출면을 통제하지 못했다. [해석] 이 기록만으로 패치의 흥행이나 실패를 판정할 수 없다. [31일 19시](explorer.html#ccu/MV211) · [31일 20시](explorer.html#ccu/MV213) · [전날 19시](explorer.html#ccu/MV163) · [전날 20시](explorer.html#ccu/MV165)

[관찰] 이후 자료까지 보면 행사 다음 날인 1월 1일에 새 최고치가 나왔다. 새해 연휴와 겹쳐 도로 사건의 효과로 단정할 수 없다는 판단은 그대로다.

**이어서 볼 추가 분석** · [A2. 숏폼 확산과 제보, 가입 선물](#spread)

## 10. 경쟁작과 포지션

<a id="peers"></a>
### 같은 차에 모이게 만드는 세 가지 방식

[확인] Roblox 세 작품은 [11:26:08 UTC 한 번의 조회](https://games.roblox.com/v1/games?universeIds=10785898290%2C10261324687%2C10776816185)로 묶었다. 앞의 11:19와 시점이 다르다. Enviro-Bear 2000은 개발자가 직접 영감을 받았다고 밝힌 비교작이다.

| 비교작 | 공식 설명의 목표 | 동접 | 이번 개발 판단 |
|---|---|---:|---|
| [Enviro-Bear 2000](https://captaingames.itch.io/enviro-bear-2000) | 물고기·열매를 먹고 물건을 던지며 동굴로 간다. | 비교 제외 | 차 안 물건을 다루면서 바깥길을 보는 이중 과제를 먼저 검증한다. |
| [We Drive](https://www.roblox.com/games/114939399233307/We-Drive) | 2~5명이 운전을 나눠 체크포인트를 거쳐 빠르게 완주한다. | 943명 | 혼자 출발할 수 있게 두고 동승 시 역할을 알려 주는 안을 시험한다. |
| [Road to Area 51](https://www.roblox.com/games/115862955981341/Road-to-Area-51) | 최대 4명이 51마일을 달리며 수색·판매하고 침공을 막는다. | 38,691명 | 하차 콘텐츠가 많아지기 전에 다시 타고 출발하는 길을 짧게 만든다. |
| [One Armed Drivers](https://www.roblox.com/games/118491569200856/One-Armed-Drivers) | 장애물을 피하고 연료와 강화를 관리하며 기록을 높인다. | 30,705명 | 타고 있는 동안 발생하는 선택과 사고 뒤 두 번째 출발에 집중한다. |

*공식 소개와 설계 해석을 분리한 [비교 자료](explorer.html#peers)다. 조회 순간의 규모로 특정 기능의 우열을 판정하지 않는다.*

## 11. 제작 시사점

<a id="test"></a>
### 첫 개발 범위와 중단 기준

> **핵심 인사이트 · 결론**
>
> [해석] 첫 시제품은 다음 판에서 바꿔 볼 행동을 플레이어가 한 문장으로 말할 수 있어야 한다. “돈은 멈추고 줍자”와 “이번엔 네가 핸들을 잡아 줘”는 검증할 만한 답이다. “산 바퀴가 어디 있지?”는 고쳐야 할 문제다.

#### 먼저 만들 것

**한 대, 한 구간, 한 번의 재도전부터 본다.** 커브와 맞은편 차량, 눈, 바닥으로 떨어지는 지폐를 먼저 둔다. 주유기와 정비소가 있는 곳도 하나 둔다. 한쪽을 고쳐도 반대쪽이 남는 수리, 원인과 최고 기록을 남기는 정산, 건너뛸 수 있는 출발 전 선택을 연결한다. 혼자서 한 번, 둘이서 한 번 해 보면 같은 방해물이 각자에게 어떤 일이 되는지 비교할 수 있다.

**첫 실패 후 같은 팀의 두 번째 출발률**을 핵심 지표로 제안한다. 첫 무료 재도전이 가능한 결과를 본 방 전체를 분모로 두고, 60초 안에 원래 탑승자 전원이 같은 차로 새 판을 시작해 10m 이상 전진한 방을 센다. 1인은 같은 계정으로 본다. 로비 복귀·이탈·부활을 별도 결과로 남기며, 그 선택을 했다는 이유로 분모에서 빼지 않는다. 재시도 버튼을 누른 방만 보면 상점과 대기 중에 사라지는 사람을 놓친다.

#### 비교 실험할 것

| 차례 | 바꿀 것 | 성공을 읽는 방법 | 멈추거나 바꿀 때 |
|---|---|---|---|
| [01 · 고장 복구](explorer.html#experiments/EX02) | 경고 두 개만 보여 주기 / 미수리 쪽 문과 하차 조건도 표시 | 양쪽 경고가 뜬 첫 방 중 60초 내 양쪽 수리와 10m 전진을 마친 비율 | 잘못 누르는 횟수만 줄고 복귀가 같으면 재탑승 동선을 고친다. |
| [02 · 입금 안내](explorer.html#experiments/EX03) | 첫 지폐가 들어올 때 / 현금 없이 주유기에 설 때 | 첫 지폐가 들어온 방 중 첫 정산 전 주유로 연료계가 오른 방 비율 | 첫 지폐 뒤 5초 내 충돌과 이탈이 늘면 정차 시점으로 늦춘다. |
| [03 · 상점 이해](explorer.html#experiments/EX04) | 가격만 / 해금 권리·추가 비용·이번 차 장착을 함께 표시 | 최초 제안을 본 계정 중 다음 출발에서 같은 품목을 단 비율, 해금률과 유효기간 문답 정답률 | 장착 권리 자체가 지급되지 않은 사례는 표시 실험을 멈추고 수정한다. |
| [04 · 역할 제안](explorer.html#experiments/EX05) | 자유 출발 / 출발 전 자율 역할 표시 | 처음 같이 탄 두 명이 다시 출발해 10m 전진한 비율 | 손이 겹치는 횟수가 줄어도 다음 판 동승이 줄면 기본 표시를 철회한다. |

첫 실험부터 모두 섞지 않는다. 기기와 인원·변속·보조 설정·친구 여부로 나눈다. 주행 실험은 방 단위로, 로비의 첫 해금 실험은 계정 단위로 배정한다. 첫 정차 도달 전 이탈과 로딩 실패도 따로 기록한다. 5초·60초·10m는 제안한 측정 기준이다. 기준선과 허용할 손실 폭을 정한 뒤 필요한 방 수와 관찰 기간을 미리 정한다. 결과가 불분명하면 기존 방식을 유지한다.

#### 보류할 것

- **전면 자동화**는 수리·지폐·시야 중 어느 손동작이 재미를 만드는지 확인한 뒤 결정한다. 같은 노면과 교통 조건에서 보조의 유무를 비교한다. [조향 실험](explorer.html#experiments/EX01)
- **유료 부활 확대와 통합 순위**는 무결제 신기록의 인정 범위, 부활 표식, 팀 동의 방식을 확인할 때까지 보류한다. [기록 분리](explorer.html#experiments/EX09)
- **추가 시즌 운영**은 일정 페이지 조회와 실제 참여를 구분할 수 있게 되면 검토한다. 사건 노출→조작 전환→해결→다시 주행을 기록하고, 같은 모드에서 두 번 이상 발생한 경우에만 간격을 잰다. [현재 확인한 공지 범위](explorer.html#events/EV02)

[실험 9개의 조건과 판정 기준](explorer.html#experiments) · [시스템별 행동과 피드백](explorer.html#systems)

---

## 추가 분석

---

<a id="ops"></a>
### A1. 유저 연령대와 커뮤니티 운영

*요청일 2027-01-02 · 질문: 미조사로 남은 유저 연령대, 커뮤니티 운영 부분도 분석해*

> **핵심 인사이트 · 이 질문의 결론** [해석] 이 게임은 코드도 공개 대화방도 없이 **다음 주행에 바로 쓸 선물**로 그룹 회원을 모은다. 좋아요·즐겨찾기·가입을 마치면 티켓 25장을 받는데, 첫 강화 하나를 살 수 있는 양이다. 가장 가벼운 운영 사례지만, 모은 회원에게 소식을 보내는 글은 아직 없다.

#### 유저 연령대는 어디까지 알 수 있나

[확인] Roblox가 공개하는 나이 비율은 **플랫폼 전체** 값뿐이다. 게임별 비율은 제작자만 볼 수 있다.

| 연령대 | 비율 | 세대로 보면 |
|---|---:|---|
| 13세 미만 | 34% | 모두 알파세대 |
| 13~17세 | 37% | 13세는 알파세대, 14세부터 Z세대 |
| 18세 이상 | 29% | 30세까지 Z세대 |

[확인] 2026년 9월 30일까지 7일 동안 나이를 확인한 일일 이용자를 나눈 [회사 추정치](https://s27.q4cdn.com/984876518/files/content_files/Q3-2026-Earnings-Shareholder-Letter.pdf)다. 나이를 확인한 사람은 전체의 64%다. 세대는 2027년 1월의 나이로 나눴다. 이 비율을 이 게임의 비율로 옮겨 쓰면 안 된다.

[확인] 콘텐츠 등급은 Minimal이라 등급만 보면 5세부터 이용할 수 있다. 이 게임의 유저 나이를 직접 밝힌 자료는 찾지 못했다.

#### 소식이 닿는 곳

| 채널 | 규모 | 맡은 역할 |
|---|---:|---|
| [Roblox 그룹](https://www.roblox.com/communities/33879112) | 242,395명 | 그룹 설명에서 의견을 남겨 달라고 안내한다. 공지는 조회되지 않았다. |
| 공식 이벤트 | 2건 | 새 차와 새 도로 사건을 예고했다. |
| 차고 옆 게시판 | 게임 안 | 좋아요·즐겨찾기·그룹 가입에 [티켓 25장](https://allthings.how/one-armed-drivers-beginner-guide/)을 준다. |
| [트레일러 영상](https://www.youtube.com/watch?v=1ZwV5_fLtJQ) | 1편 | 그룹 소유자와 같은 이름의 채널이 올렸다. |
| 공식 Discord·X·TikTok | 공개 주소를 찾지 못함 | 게임과 그룹 설명에 링크가 없다. 팬 위키는 트레일러 설명이 [Discord를 언급한다](https://one-armed-drivers.wiki/links/community/)고 전한다. |

[확인] 2026년 6월 30일부터 [외부 소셜 링크는 나이를 확인한 16세 이상에게만 보인다](https://devforum.roblox.com/t/roblox-kids-and-select-global-launch-upcoming-updates-to-eligibility-ads-manager-and-expedited-review/4685717). [해석] 외부 창구가 없어도 어린 유저가 잃는 정보는 없다. 대신 버그 수정과 다음 계획을 확인할 곳도 없다.

#### 업데이트를 알리는 리듬

| 시작(한국 시각) | 행사 | 등록 시점 | 알림 신청 |
|---|---|---:|---:|
| 12월 27일(일) 05:00 | NEW CAR! | 47시간 전 | 1,112 |
| 1월 1일(금) 04:00 | NEW ROAD EVENTS! | 3일 전 | 18,487 |

[확인] 2026년 7월 이후 시작하는 [공식 이벤트 2건](https://apis.roblox.com/virtual-events/v1/universes/10785898290/virtual-events)을 조회했다. 알림 신청은 1월 2일 오후 2시 무렵의 누적 값이며 실제 참여 인원이 아니다. [전체 기록](explorer.html#community-ops)

[확인] 첫 행사는 새 차의 이름을 밝히지 않고 어떤 차인지 맞혀 보라고 적었다. 신청은 1,112건이었다. 나흘 뒤 시작한 도로 사건 행사는 18,487건이었다. [추정] 그 사이 게임을 아는 사람이 늘어난 영향이 컸을 수 있다. 문구의 효과만 떼어 볼 수는 없다.

[관찰] 로비, 상점, 차량, 스킨 메뉴에 [코드 입력칸은 없다](https://allthings.how/one-armed-drivers-beginner-guide/)는 기록이 있다.

#### 우리 게임에 적용한다면

| 결정 | 만들 것과 판단 기준 |
|---|---|
| 먼저 만들 것 | 첫 강화에 바로 쓰는 가입 선물. 받은 유저가 강화를 사고 다시 출발하는 비율을 본다. |
| 비교 실험할 것 | 새 차를 실루엣으로 숨긴 예고와 그대로 보여 준 예고. 알림 신청과 첫날 접속을 비교한다. |
| 보류할 것 | 공식 Discord. 그룹에 수정 기록을 꾸준히 올린 뒤 대화방이 필요한지 판단한다. |

---

<a id="spread"></a>
### A2. 숏폼 확산과 제보, 가입 선물

*요청일 2027-01-02 · 질문: 지금 미조사 있음으로 나오는 것들 모두 전수조사 별도 세션으로 시작해*

> **핵심 인사이트 · 이 질문의 결론** [해석] 동접은 크게 늘었지만 검색으로 찾은 쇼츠는 가장 많이 본 것도 2만 4천 회다. **지금 보이는 숏폼만으로는 성장을 설명하기 어렵다.** 가입 선물은 첫 강화를 사게 하는 좋은 장치다. 그 덕분에 즐겨찾기가 늘었다는 증거는 아직 없다.

#### 새해에 다시 오른 동접

| 날짜(UTC) | 평균 동접 | 가장 붐빈 한 시간 |
|---|---:|---:|
| 12월 26일 | 2,155 | 5,971 |
| 12월 28일 | 9,408 | 18,549 |
| 12월 30일 | 24,135 | 40,786 |
| 12월 31일 | 25,592 | 37,252 |
| 1월 1일 | 32,431 | 51,947 |

[관찰] [RoCensus](https://rocensus.com/games/10785898290)의 시간별 기록이다. 본문을 조사한 뒤인 1월 1일 저녁(UTC)에 최고치가 다시 올랐다. 새 도로 사건, 새해 연휴와 기존 상승세가 겹쳐 원인은 나눌 수 없다. [일별 기록](data/player-trend.csv)

#### 숏폼에서 퍼진 장면

| 장면 | 확인한 영상 | 조회 합계 | 무엇을 보여 주나 |
|---|---:|---:|---|
| 게임 소개 | 4편 | 37,487 | 한 사람이 한 손만 쓴다는 규칙과 바퀴 수리 |
| 돌발 사고 | 3편 | 8,632 | 파도, 까마귀와 벌집이 운전을 방해하는 순간 |
| 친구와 소동 | 2편 | 5,345 | 핸들과 기어, 페달과 창문을 나눠 맡는 모습 |
| 공략 | 1편 | 1,323 | 비밀 배지를 얻는 방법 |

[관찰] 10편을 정지 화면으로 읽었다. 합계는 52,787회다. 가장 많이 본 [25초 추천 영상](https://www.youtube.com/shorts/nP9ssOLzY88)이 절반 가까이를 차지한다. [영상별 기록](data/shorts.csv)

[확인] 검색 1위인 [766만 회 영상](https://www.youtube.com/shorts/whEZCvU13xM)은 설명에 적힌 대로 Steam 게임 Half Grip을 다룬다. 다른 Roblox 게임 Swiftdrive의 영상도 함께 걸렸다. 둘 다 합계에서 뺐다. 한 팔 운전이라는 말만으로 조회수를 더하면 확산을 크게 부풀리게 된다.

[해석] 766만 회는 **한 팔로 운전한다는 생각 자체**가 통한다는 신호로는 쓸 수 있다. 이 게임만의 장면은 친구 네 명이 손 하나씩을 맡는 모습이다. 누가 무엇을 잡고 있는지 한 화면에 보이게 만들면 설명 없이도 웃음이 전해진다.

#### 버그와 제안은 어떻게 처리하나

| 단계 | 공개된 모습 |
|---|---|
| 접수 | [확인] [그룹 설명](https://www.roblox.com/communities/33879112)에서 의견을 그룹에 남겨 달라고 안내한다. |
| 답변 | [관찰] 비공식 팬 위키는 제작자가 게시판의 [많은 글에 답한다](https://one-armed-drivers.wiki/players/qualifiedgames/)고 적었다. |
| 처리 상태 | [관찰] 같은 위키에 따르면 버그 목록과 글로 된 [수정 기록이 없다](https://one-armed-drivers.wiki/updates/alpha-status/). |
| 반영 | [관찰] 12월 26일부터 1월 1일까지 새 버전이 [다섯 번 게시됐다](https://rblxmaven.com/games/10785898290). 무엇을 고쳤는지는 알 수 없다. |

[관찰] 팬 위키가 모은 불편은 살짝 긁혔을 때 차가 도는 문제, 눈 속에서 트럭이 보이지 않는 문제, 연료계를 놓치는 문제다. 처리됐는지는 찾지 못했다. [문제 목록](https://one-armed-drivers.wiki/guides/troubleshooting/)

[해석] 빠르게 고치고 답하는 팀이라도 결과를 적지 않으면 제보한 사람은 반영됐는지 모른다. 새 버전마다 고친 것 세 줄만 그룹 공지에 남겨도 다음 제보의 질이 좋아질 수 있다.

#### 가입 선물은 효과가 있었나

[관찰] 방문 1,000회당 늘어난 즐겨찾기는 12월 20일부터 1월 1일까지 날마다 12.6~16.6건이었다. 중간에 갑자기 오른 날이 없다. 선물을 언제 넣었는지도 공개되지 않아 **앞뒤를 비교할 기준이 없다.**

| 12월 27일~1월 2일 | 방문 1,000회당 즐겨찾기 |
|---|---:|
| One Armed Drivers | 13.8 |
| [Snipe For Animals](../snipe-for-animals/report.html) | 12.4 |
| [Road to Area 51](../road-to-area-51/report.html) | 1.3 |

[관찰] RoCensus의 누적 방문과 즐겨찾기 차이로 계산했다. 1월 2일 그룹 회원은 245,614명으로 즐겨찾기 292,271건의 84%다. 그룹은 2024년에 만들어졌고 다른 게임의 회원도 섞여 있다.

[해석] 즐겨찾기가 많은 편이지만 선물 때문인지, 새 게임을 저장해 두려는 사람이 많은지 가를 수 없다. 즐겨찾기 수보다 티켓 25장을 받은 사람이 강화를 사고 다시 출발하는지가 더 중요한 성과다.

#### 우리 게임에 적용한다면

| 결정 | 만들 것과 판단 기준 |
|---|---|
| 먼저 만들 것 | 네 손이 맡은 일을 한 화면에 담는 다시보기. 사고 직전 10초를 저장하는 비율과 공유 뒤 친구가 들어오는 비율을 본다. |
| 비교 실험할 것 | 가입 선물이 있는 집단과 없는 집단. 가입률과 함께 첫 강화 구매, 두 번째 출발, 다음 날 복귀를 비교한다. |
| 보류할 것 | 별도 버그 접수 사이트. 그룹 공지에 수정 내용 세 줄을 꾸준히 남긴 뒤 제보가 넘칠 때 만든다. |

---

<a id="reference"></a>
## Reference

**추가 분석 A1**의 조사일은 2027년 1월 2일이다. 그룹 회원과 행사는 오후 2시 무렵 Roblox 공개 API에서, Discord 인원은 초대 정보에서 읽었다. 서버에 들어가거나 코드를 입력하지는 않았다. X 게시물과 로그인이 필요한 공식 링크는 확인하지 못했다. 항목별 출처와 한계는 [연령대와 커뮤니티 운영 자료](explorer.html#community-ops)에 있다.

**추가 분석 A2**의 조사일은 2027년 1월 2일이다. 동접과 즐겨찾기는 RoCensus의 시간별 기록을 썼고 12월 20일 이전 자료는 없다. 쇼츠는 영어 검색에서 찾은 영상을 약 1초 간격의 정지 화면으로 읽었다. 소리는 듣지 않았다. 검색에 걸리지 않은 영상과 틱톡은 합계에 없다. 제보 처리 방식은 비공식 팬 위키가 12월 29~30일에 적은 내용이며 그룹 게시판에서 직접 확인하지 못했다.

**대상과 기준 시각** · [One Armed Drivers \[ALPHA\]](https://www.roblox.com/games/118491569200856/One-Armed-Drivers), [QualifiedGames](https://groups.roblox.com/v1/groups/33879112) 그룹 33879112. [Place 118491569200856 → Universe 10785898290](https://apis.roblox.com/universes/v1/places/118491569200856/universe). 2027년 1월 1일 UTC 조사. [공식 메타데이터](https://games.roblox.com/v1/games?universeIds=10785898290)의 생성은 2026년 12월 12일, 마지막 수정은 12월 31일 19:11:31 UTC다. 정식 출시일이나 촬영된 서버의 빌드 번호는 미확인이다. [하위 장소](https://develop.roblox.com/v1/universes/10785898290/places?limit=100&sortOrder=Asc) 이름만으로 별도 모드를 추가하지 않았다.

### 직접 판독한 플레이 영상

| 기호와 원영상 | 표시 길이 | 판독 장면 | 구분과 한계 |
|---|---:|---:|---|
| [A · Brendan Plays](https://www.youtube.com/watch?v=-zXf09vm5OA) | 10:25 | 30 | 첫 도전과 동승. 09:46은 다시보기 장으로, 거리 역행을 새 판으로 세지 않았다. |
| [B · ItzVexo](https://www.youtube.com/watch?v=ToEXiYLrpis) | 18:19 | 114 | 일자 변속 단독 추정. 정시 37장이 포함된다. 마지막은 주행 중 추천 영상이 겹쳤다. |
| [C · GodenoTV](https://www.youtube.com/watch?v=HDI4R7vLcLY) | 25:55 | 73 | 포르투갈어, 1인 수동 설정. 로딩에는 베타 표현이 있으나 공식 명칭은 ALPHA다. |
| [D · Lutrius](https://www.youtube.com/watch?v=Arzx8kYWrU0) | 09:54 | 50 | 친구 전용 2인 수동. 세 번의 결산과 두 번의 출발 전 상점을 대조했다. |
| [E · Jdrbxgamer](https://www.youtube.com/watch?v=OTQiv8nlXt0) | 09:25 | 39 | 일자 변속 단독 추정. 양쪽 수리와 로비 복귀까지 확인했다. |
| [F · itsprobablyjonny](https://www.youtube.com/watch?v=4k8OSvATKzs) | 00:32 | 7 | 두 손이 등장하는 세로 편집 영상. 제작자 자막과 실제 계기판을 분리했다. |
| [G · holygrail](https://www.youtube.com/watch?v=QHQq9xvEQ8Y) | 42:56 | 30 | 초반 클러치 방, 후반 두 페달 차량과 연료 소진. 여러 판이 섞였다. |

영상 시작 기준 분·초를 사용했다. 탐색기에는 실제 재생 초도 남겼다. 같은 정수 초에 여러 표본이 있으면 마지막 판독 장면을 택했고, 07:28의 통 변화처럼 한 초 안에서 비교한 경우에는 기준 장면을 따로 명시했다. 재생기와 목록의 영상 길이는 1초 차이 날 수 있다. 영상 날짜는 게시일이다. A는 일부 비로그인 환경에서 재생이 제한될 수 있다. [영상별 범위와 공개일](explorer.html#videos) · [장면별 CSV](data/timeline.csv)

### 표기의 기준과 조사 한계

- **[확인]** 제작자·Roblox 공개 정보, **[관찰]** 플레이 영상·가이드 화면·이용자 반응·외부 관측값, **[추정]** 수치와 장면에 근거한 가설, **[해석]** 설계 판단 또는 실험 제안, **[미확인]** 공개 근거로 가릴 수 없는 사항이다.
- 직접 플레이와 결제는 하지 못했다. 7편에서 필요한 구간을 골라 화면을 읽고 핵심 구간은 다시 대조했다. 영상 전체의 모든 입력을 세지는 않았다. 서버 처리·접속자별 가격·음향 원본·매출·리텐션·실제 업데이트 효과는 확인하지 못했다.
- 사진의 기호와 시각은 위 채널의 플레이 장면이다. C는 방송 화면 중 게임 영역, G의 보드는 제목 부분만 인용했다. 표지는 [공식 미디어](https://games.roblox.com/v2/games/10785898290/media)다. [초보](https://allthings.how/one-armed-drivers-beginner-guide/)·[부품](https://allthings.how/one-armed-drivers-upgrades/)·[배지](https://allthings.how/one-armed-drivers-badges/) 가이드는 모두 AllThings.How 출처다. 재구성한 동선·운전석은 분석 도식으로 구분했다. [사진별 원본과 판독 한계](explorer.html#screens)
- [공개 트레일러](https://www.youtube.com/watch?v=1ZwV5_fLtJQ)는 그룹 소유자와 같은 이름의 채널이 올린 자료로 설명과 반응만 보았다. [그룹 공지](https://groups.roblox.com/v1/groups/33879112/announcements)는 조회 시 항목이 없었고 로그인 제한이 있는 게시판은 표본에서 제외했다. 댓글은 익명 요약이며 원문은 이후 수정·삭제될 수 있다.
- [공식 수치](explorer.html#facts)와 [자료별 원출처](explorer.html#sources)는 재조회 시 값이 바뀔 수 있다. 표의 공란은 따로 기록하지 않았거나 화면에서 읽지 못했거나 해당되지 않는 값이다. $는 차 안의 현금, 티켓은 별도 보상, Robux는 플랫폼 상품 표시가다. %p는 연료계 표시의 차이다.
