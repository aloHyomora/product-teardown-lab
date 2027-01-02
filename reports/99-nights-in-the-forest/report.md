# 99 Nights in the Forest

숲에 한 번 더 들어가면 앞으로 버틸 밤이 줄어든다. 기지에 남아 침대를 만든 사람과 동굴에서 아이를 구해 온 사람이 다음 아침에 같은 보상을 받는다.

| 결정 | 첫 버전에서 확인할 행동 |
| --- | --- |
| **먼저 만들 것** | 한 팀이 불을 지키며 짧은 수집과 긴 구조 중 하나를 고른다. 귀환 뒤 다음 아침에 누가 며칠을 벌었는지 보여준다. |
| **비교 실험할 것** | 배율만 표시한 팀과 ‘이 구조에 성공하면 7밤 → 6밤’까지 본 팀이 실제로 다르게 움직이는지 본다. |
| **보류할 것** | 장시간 순위 보상과 전멸 직후 결제 권유. 먼저 무료 구조 방법을 아는지, 다음 판에 같은 동료를 찾는지 확인한다. |

> **핵심 인사이트 · 캠프가 안전해질수록 밖으로 나갈 이유가 약해진다.** 초반에는 구조로 줄일 밤이 많다. 후반에는 남은 밤이 그대로일 수도 있다. 그때부터는 구한 아이가 해 주는 일, 동료와 세운 약속, 기록이 중요해진다.

[관찰] [협동 영상 1:11:10](https://www.youtube.com/watch?v=AmDaFnyw1sQ&t=4270s)에는 아직 91일이다. [15초 뒤](https://www.youtube.com/watch?v=AmDaFnyw1sQ&t=4285s) 침대 넷과 아이 넷이 ×9 옆에 뜨고 [1:11:30](https://www.youtube.com/watch?v=AmDaFnyw1sQ&t=4290s)에는 100일이다. 99일을 목표로 삼아도 실제로 밤 99번을 견딜 필요는 없다. [남은 밤 계산표](data/03-nights.csv) · [장면별 근거](data/01-timeline.csv)

**추가 분석에서 더해진 판단**

- [A1. 장기 인기와 주말 복귀](#a1-장기-인기와-주말-복귀) · 99일을 함께 넘긴 친구가 다음 주에는 반대 방향의 기록을 노린다. 완주 뒤 역할 교대나 기록 단축을 제안하는 실험을 비교 대상에 더한다.
- [A2. 유저 연령대와 커뮤니티 운영](#a2-유저-연령대와-커뮤니티-운영) · 2주마다 같은 시각에 업데이트를 연다. 다음 날짜를 알면 친구와 다시 만날 약속을 잡을 수 있다.

## 1. 게임 개요와 시장 성과

### 출시와 시장 규모

[확인] [2025년 10월 개발진 인터뷰](https://devforum.roblox.com/t/creator-spotlight-the-story-behind-99-nights-in-the-forest/4036940)에 따르면 세 개발자가 약 3개월 동안 만들어 6월에 출시했다. Dead Rails와 며칠간 생존하는 도전에서 영감을 얻었다. [Roblox의 2026년 시상 결과](https://about.roblox.com/newsroom/2026/09/2026-roblox-innovation-awards)에서는 Best Survival Game에 선정됐다.

[관찰] [Rolimon’s](https://www.rolimons.com/game/79546208627805) 조회본에서 누적 방문 **312억 8,201만 5,854회**, 동시 접속 254,723명, 역대 최고 동접 14,153,173명(2025-10-04)이다. 투표 6,311,023표 중 찬성 5,714,763표로 90.552%다. 조회일은 2027-01-01이며 색인의 실제 집계 시각은 알 수 없다. 방문에는 재방문이 포함된다.

**이어서 볼 추가 분석** · [A1. 장기 인기와 주말 복귀](#a1-장기-인기와-주말-복귀)

## 2. 핵심 재미와 반복 루프

### 구조와 귀환

![캠프에서 건물과 동굴로 갈라져 다시 불로 돌아오는 경로](images/route.svg)

*분석 도식 · 실제 위치는 판마다 달라진다. [실종 아동 공략](https://www.pcgamer.com/games/roblox/99-nights-in-the-forest-missing-kid-locations/)과 [제작표](https://99nightsintheforest-wiki.wiki/guides/crafting-bench-recipes/)를 바탕으로 짧은 수집과 긴 구조의 귀환 지점을 표시했다.*

![두 포스터에는 FOUND, 셋째에는 느낌표, 넷째에는 검은 가림이 있는 게시판](images/board.jpg)

*I03 · [PC Gamer의 게시판 화면](https://www.pcgamer.com/games/roblox/99-nights-in-the-forest-missing-kid-locations/). 이미 구한 두 명, 지금 찾을 한 명, 가려진 마지막 한 명이 같은 판에 남아 있다.*

[관찰] 게시판에서 방향과 거리를 확인하고 지도에 드러난 지형을 따라간다. 가까워지면 아이의 울음이 들린다는 기사 설명이 있다. 동굴 앞에서는 목줄을 찬 동물이 목표를 알려 준다. 찾는 일과 데려오는 일 사이에 전투가 끼어 있다.

![동굴 입구의 철창과 파란 목줄을 찬 늑대들](images/cave.jpg)

*I04 · [PC Gamer의 동굴](https://www.pcgamer.com/games/roblox/99-nights-in-the-forest-missing-kid-locations/). 철창 색과 목줄을 함께 보자. 화면 밖에 있는 적까지 이 한 장으로 셀 수는 없다.*

| 대상 | 가이드의 수호 동물 사례 | 구조 후 돌보면 맡는 일 |
| --- | --- | --- |
| Dino | 늑대 5마리 | 나무를 벤다. 불과 제작에 쓸 목재를 보탠다. |
| Kraken | 알파 늑대 4마리 | 물고기를 잡아 텐트에 둔다. |
| Squid | 곰 2마리 | 음식을 익힌다. 5레벨이면 빈 냄비에도 넣는다. |
| Koala | 곰 6마리 | 고철을 구한다. 후반 제작 수요를 덜어 준다. |

[관찰] [The Click](https://www.theclick.gg/all-children-in-99-nights-in-the-forest/)과 [BloxStonks](https://bloxstonks.com/blog/99-nights-in-the-forest-missing-kids/)의 수호 동물 예시다. [PC Gamer](https://www.pcgamer.com/games/roblox/99-nights-in-the-forest-missing-kid-locations/)는 첫 아이의 빨간 열쇠를 설명하지만 BloxStonks는 필요 없다고 적었다. **[미확인]** 현재 첫 문 조건은 첫 무리 처치 직후 열쇠 드롭과 개문 안내를 함께 봐야 한다.

[관찰] [B03 · 04:16](https://www.youtube.com/watch?v=KtII1JBdIPQ&t=256s)은 첫 구조 챕터지만 화면에는 붕대를 든 캐릭터가 달린다. [04:38](https://www.youtube.com/watch?v=KtII1JBdIPQ&t=278s)이 되면 동굴 위에서 아래쪽 적을 겨누고 재장전 문구가 뜬다. 다른 영상의 [D02 · 02:47](https://www.youtube.com/watch?v=V4BMGT0Tukw&t=167s)에서는 캠프에 구조 안내와 텐트가 나타난다. [02:52](https://www.youtube.com/watch?v=V4BMGT0Tukw&t=172s)에는 그 옆에 아이가 서 있다. 적을 쓰러뜨린 장소와 성공을 확인하는 장소가 다르다.

[해석] 구출한 아이가 눈앞에 남으면 늦게 귀환한 동료도 팀의 성과를 알아본다. [2026년 여름 업데이트 기록](https://pluvarion.com/games/7326934954/events/?page=2)과 [아이의 직업 안내](https://allthings.how/99-nights-in-the-forest-what-the-kids-have-jobs-update-adds/)에 따르면 귀환 후 대화하고 음식을 주거나 잃어버린 물건을 찾아줘 친밀도를 올린다. 기존의 날짜 보너스에 반복 노동 절감이 더해졌다. 2026년 5월 협동 영상에는 이 기능을 소급하지 않았다.

### 시간의 가격

[관찰] [아이 한 명은 밤마다 하루 추가](https://www.pcgamer.com/games/roblox/99-nights-in-the-forest-missing-kid-locations/), [침대도 각 종류당 하루 추가](https://99nightsintheforest-wiki.wiki/guides/crafting-bench-recipes/)다. 기본 네 침대와 네 아이, 특수 효과 없는 일반 판을 기준으로 계산했다. 여기서 ×9는 밤이 끝날 때 날짜가 9일 올라간다는 뜻이다. 실시간 전투나 캐릭터가 9배로 빨라진다는 의미는 없다.

**[추정] 남은 밤 = (99 − 현재 일수)를 (1 + 설치한 침대 수 + 귀환한 아이 수)로 나눈 뒤 올림.** 99일 이상이면 0이다. 다음 아침부터 배율을 고정하며 출정 준비, 전멸, 추가 획득을 제외한다.

| 지금 | 선택 | 전 → 후 | 줄어드는 밤 |
| --- | --- | --- | --- |
| 50일 | ×1 → ×2 | 49 → 25밤 | 24밤 |
| 50일 | ×5 → ×6 | 10 → 9밤 | 1밤 |
| 50일 | ×8 → ×9 | 7 → 6밤 | 1밤 |
| 90일 | ×8 → ×9 | 2 → 1밤 | 1밤 |
| 91일 | ×8 → ×9 | 1 → 1밤 | 0밤 |

> **핵심 인사이트 · 90일에 결정적이던 마지막 구조가 91일에는 시간을 아껴 주지 못한다.** 90일에 ×8이면 다음 아침이 98일이다. 그날 밤 전에 한 명을 더 데려오면 99일로 끝낼 수 있다. 91일에는 그대로 있어도 99일이다.

[해석] 이 차이는 구조에 한밤이 더 걸릴 때 특히 중요하다. 이미 91일이고 목표가 완주뿐인 팀은 안전을 택할 만하다. 구조 배지나 100일 이후 기록이 목표라면 판단이 달라진다. 이 계산은 추가 구조의 **날짜 가치만** 보여준다. [90개 조건 보기](data/03-nights.csv)

## 3. 첫 플레이

### 첫날의 선택

[확인] [Grandma’s Favourite Games의 공식 소개](https://www.roblox.com/games/79546208627805/99-Nights-in-the-Forest)는 친구들과 캠프를 만들고 누군가 지켜본다는 두 가지 단서만 준다. [관찰] 로비에서는 직업과 일일 과제를 확인하고 [일반 생존 1~5명](https://99nightsintheforest.wiki/beginner-guide-survive-first-nights)으로 시작할 수 있다. 공개 페이지의 서버 정원 25명과 한 판의 인원은 구분한다.

![캠프 왼쪽 불 위 진행도와 뒤쪽 지도, 오른쪽 제작대](images/camp.jpg)

*I01 · [PC Gamer / Grandma’s Favourite Games](https://www.pcgamer.com/games/roblox/99-nights-in-the-forest-tips/). 불 위 24/100은 레벨 3 진행 표시다. 남은 연료가 24초라는 뜻으로 읽으면 안 된다. 오른쪽 작업대도 같은 통나무를 요구한다.*

| 구간 | 화면에서 무엇을 읽나 | 다음 행동과 실패 가능성 |
| --- | --- | --- |
| 첫 지시 | [A01 · 01:19](https://www.youtube.com/watch?v=QU8-0vIdS_E&t=79s) 장작을 넣어 100%를 채우라는 노란 문구, 묘목과 0/5 | 도끼로 나무를 베고 장작을 모은다. 묘목을 줍는 행동만으론 목표가 차지 않는다. |
| 첫 변화 | [D01 · 00:18](https://www.youtube.com/watch?v=V4BMGT0Tukw&t=18s) 장작과 불 위 노란 막대 | 불을 키우면 안개 너머로 갈 수 있는 영역이 넓어진다. 장작을 전부 태우면 지도 제작이 늦어진다. |
| 첫 외출 | [B01 · 01:27](https://www.youtube.com/watch?v=KtII1JBdIPQ&t=87s) 탑에서 더 좋은 장비를 가졌다는 경고와 1/5, [01:32](https://www.youtube.com/watch?v=KtII1JBdIPQ&t=92s) 이동 중 2/5 | 이미 가진 장비와 운반할 재료를 구별한다. 눈앞에 물건이 있어도 돌아갈 여유가 적으면 포기한다. |
| 첫밤 | [생존 가이드](https://www.pcgamer.com/games/roblox/99-nights-in-the-forest-tips/)에서 불 유지와 야간 위협을 설명한다. | 캠프에 머물며 고기를 익히고 다음 외출을 준비한다. 불이 켜져도 신도 습격에는 별도 방어가 필요하다. |
| 다음 날 | [제작표](https://op.gg/ko/roblox/wiki/99-nights-in-the-forest/crafting)의 지도 비용은 목재 3개다. | 길을 기억하는 부담을 줄인 뒤 실종 게시판이나 상인에게 간다. 길 찾기보다 허기가 급하면 사냥으로 돌아간다. |

서로 다른 영상의 장면을 플레이 순서로 배열했다. 00:18과 01:19의 차이로 숙련도나 튜토리얼 시간을 계산할 수 없다.

![도끼 손전등 자루에서 하나를 고르는 상인 화면](images/trade.jpg)

*I02 · [PC Gamer의 토끼발 거래](https://www.pcgamer.com/games/roblox/99-nights-in-the-forest-tips/). 세 도구 가운데 하나만 고른다. 본문은 2일차, 이미지 설명은 첫날을 가리켜 첫 방문일은 고정하지 않았다.*

[해석] **첫 보상에서 팀의 병목이 드러난다.** 불이 자꾸 꺼지는 팀에는 도끼가, 빈손으로 먼 길을 되풀이하는 팀에는 자루가, 어두워질 때까지 탐색하는 팀에는 손전등이 매력적이다. 첫 거래 후 벌목량, 한 번에 가져온 물건 수, 야간 생환율을 각각 비교하면 선택이 어떤 문제를 풀었는지 알 수 있다.

### 첫 15분에 남길 성과

공개 평균 플레이 15.99분과 [협동 영상의 71분 09초 기록](https://www.youtube.com/watch?v=AmDaFnyw1sQ&t=4270s), [초보 팀 설명란의 156분 38초](https://www.youtube.com/watch?v=BYMWhGWUXJ8&t=10420s)는 모집단과 측정 기준이 다르다. 완주한 두 팀만으로 전체 완주율이나 초반 이탈률을 역산할 수 없다. **[해석] 첫 15분에 남길 성과로는 첫 귀환과 팀 목표 하나가 적절하다.** 99일에 닿지 못한 사람도 자신이 바꾼 캠프를 확인할 수 있기 때문이다.

## 4. 화면·공간·연출

### 위협과 연출

![상단 날짜와 오른쪽 시간, 중앙 자루와 왼쪽 허기, 아래 장비 위치](images/hud.svg)

*HUD 분석 도식 · [A01](https://www.youtube.com/watch?v=QU8-0vIdS_E&t=79s), [B02](https://www.youtube.com/watch?v=KtII1JBdIPQ&t=92s), [B04](https://www.youtube.com/watch?v=KtII1JBdIPQ&t=278s), [C05](https://www.youtube.com/watch?v=AmDaFnyw1sQ&t=4285s)의 상대 위치를 합쳤다. 같은 순간에 모든 정보가 나타나지 않는다. 해시계와 지도는 제작 여부에 따라 달라진다.*

[해석] 자루 수량은 캐릭터 가까이에, 허기와 귀환 방향은 시야 가장자리에 있다. 가까운 전리품에 시선이 쏠리면 돌아갈 시간이 먼저 부족해질 수 있다. PC 표본에서 지도 M과 재장전 R이 보인다. 터치 화면에서 이동 중 같은 정보를 가리지 않는지는 기기 검증이 필요하다.

![개발자가 플레이어 크기와 두 발로 선 사슴을 나란히 그린 초기 스케치](images/deer-study.png)

*I05 · [Roblox 개발진 인터뷰](https://devforum.roblox.com/t/creator-spotlight-the-story-behind-99-nights-in-the-forest/4036940)에 실린 크기 비교 스케치. [확인] 개발진은 어린 플레이어도 받아들일 수 있는 공포와 한눈에 알아볼 상징을 원했다.*

| 위협 | 알아차리는 단서 | 응답과 실수 비용 |
| --- | --- | --- |
| 사슴과 올빼미 | 어두워진 숲과 추격 | 불로 돌아갈 길을 잡고 손전등으로 시간을 번다. 올빼미에게 탄약을 계속 쓰면 다음 동굴 전투가 불리하다. |
| 숫양 | 콧김과 경고 아이콘 | 돌진을 비스듬히 피한다. 아이의 울음과 반대로, 소리가 나면 접근을 멈춰야 한다. |
| 신도 | 캠프를 공격하는 무리 | 불 근처에서도 방어가 필요하다. 묘목으로 길을 좁히거나 함정을 놓고, 원정대가 돌아올 시간을 번다. |
| 수호 동물 | 목줄과 철창, 적 체력 | 높은 곳에서 사격할 수 있지만 재장전하는 동안 공격이 끊긴다. |

[관찰] [PC Gamer 생존 기사](https://www.pcgamer.com/games/roblox/99-nights-in-the-forest-tips/)와 [실종 아동 기사](https://www.pcgamer.com/games/roblox/99-nights-in-the-forest-missing-kid-locations/)의 소리 설명을 사용했다. 원본 효과음과 영상 편집음은 분리하지 못했다. [확인] [개발진](https://devforum.roblox.com/t/creator-spotlight-the-story-behind-99-nights-in-the-forest/4036940)은 총격에 즉시 반응하도록 먼저 체력 감소를 보여 주고 서버 판정이 다르면 되돌렸다고 설명했다. 늑대의 체력이 오르내린다는 제보도 있었다. [해석] 반응 속도와 명중에 대한 신뢰를 함께 보려면 판정이 번복된 직후 같은 적에게 낭비한 추가 사격 수를 측정할 만하다.

![숲속 회색 요새의 계단과 푸른 표식](images/fort-front.jpeg)

*I06 · [개발진 공개 화면](https://devforum.roblox.com/t/creator-spotlight-the-story-behind-99-nights-in-the-forest/4036940). 낮은 동굴과 달리 요새는 높은 벽과 푸른 표식으로 보인다. 개발진은 다이아를 반복해서 모을 던전을 목표로 했다.*

[관찰] Pinnat의 [13:35](https://www.youtube.com/watch?v=KtII1JBdIPQ&t=815s)와 [18:30](https://www.youtube.com/watch?v=KtII1JBdIPQ&t=1110s)은 제작자가 요새로 구분한 챕터다. 중간의 [15:07](https://www.youtube.com/watch?v=KtII1JBdIPQ&t=907s)은 침대·나침반 챕터지만 실제로는 38일, 출구 화살표와 자루 6/15가 보인다. 편집본의 두 챕터 간격으로 재입장 주기나 침대 완성 시각을 정하지 않았다.

#### 팀이 99일을 넘기는 25초

| 협동 영상 | 화면에서 확인한 변화 | 판단 |
| --- | --- | --- |
| [C01 · 1:11:10](https://www.youtube.com/watch?v=AmDaFnyw1sQ&t=4270s) | 밤 0:00, 상단 91일, 캠프에 세 캐릭터, 왼쪽 아래 다이아 158 | 나란히 서서 춤을 청한다. 설명만으로 듀오라고 분류하면 놓치는 장면이다. |
| [C02 · 1:11:12](https://www.youtube.com/watch?v=AmDaFnyw1sQ&t=4272s) | 아침으로 바뀌고 보상 문구가 떠도 상단에는 91일이 남아 있다. | 날짜 표시와 보상 시점이 어긋난다. |
| [C03 · 1:11:15](https://www.youtube.com/watch?v=AmDaFnyw1sQ&t=4275s) | 사슴 쪽으로 카메라가 바뀐다. SKIP, 다이아 161 | 차액 +3이 일반 99일 보상과 일치한다. |
| [C05 · 1:11:25](https://www.youtube.com/watch?v=AmDaFnyw1sQ&t=4285s) | 97일로 숫자가 오르는 중에 ×9, 침대와 아이 아이콘 각 4개 | 날짜가 왜 뛰는지 팀의 기여를 모아 보여준다. |
| [C06 · 1:11:30](https://www.youtube.com/watch?v=AmDaFnyw1sQ&t=4290s)~[1:11:35](https://www.youtube.com/watch?v=AmDaFnyw1sQ&t=4295s) | 100일, INFO와 SKIP이 남고 사슴이 동굴로 들어간다. | 플레이를 계속할 여지가 있다. 최초 조작 가능 프레임은 미확인이다. |

[해석] **함께 찍을 장면은 보상 직전부터 시작된다.** 캠프에서 세 명이 나란히 기다릴 때 이미 기념사진의 구도가 만들어졌다. 다른 팀에서도 이런 행동이 반복되는지는 목표 직전의 집결과 이모트 사용을 따로 세어야 한다.

## 5. 성장과 경제

### 같은 고철 5개로 시간을 볼까, 시간을 줄일까

| 침대 | 작업대 | 목재 | 고철 | 신도 보석 | 같은 시점에 포기하는 것 |
| --- | --- | --- | --- | --- | --- |
| 낡은 침대 | 1 | 20 | 0 | 0 | 불을 키울 통나무와 지도 재료 |
| 일반 침대 | 2 | 0 | 5 | 0 | 고철 5개짜리 해시계의 잔여 시간 표시 |
| 좋은 침대 | 3 | 10 | 10 | 0 | 같은 고철 10개가 드는 냄비와 스튜 |
| 거대 침대 | 4 | 20 | 30 | 1 | 같은 비용의 탄약 상자 |
| 침대 합계 |  | 50 | 45 | 1 | 작업대 제외 |
| 작업대 2~4 추가분 |  | 50 | 31 | 2 | 단계별 고철 1 + 10 + 20 |
| **합계** |  | **100** | **76** | **3** | 지도·방어물·연료는 별도 |

[관찰] [OP.GG](https://op.gg/ko/roblox/wiki/99-nights-in-the-forest/crafting)와 [조합표](https://99nightsintheforest-wiki.wiki/guides/crafting-bench-recipes/), [3단계 단가](https://toyboxvalues.com/ko/99-nights/crafting/crafting-bench-tier-3/)를 대조했다. [다른 제작표](https://99-nights-in-the-forest.com/wiki/crafting)의 3단계 고철 15개를 쓰면 총 81개다. 현재 구매창 확인 전에는 76개를 기준 시나리오로 쓴다. [제작물 15종](data/02-crafting.csv)

[해석] 혼자라면 해시계가 늦은 귀환을 한 번 막는 것만으로도 이득일 수 있다. 동료가 방향과 시간을 알려주는 팀이라면 침대로 빨리 넘어갈 여지가 생긴다. 반대로 식량이 끊기면 침대를 늘려도 그날 밤을 못 넘긴다. 밭에서 당근을 얻고 냄비로 스튜를 만들거나 남는 고기와 나무를 바이오연료로 바꾸면, 매번 식량과 석탄을 찾던 낮을 긴 원정에 쓸 수 있다.

### 경제와 상품

한 판에서 쓰는 목재·고철·신도 보석과 로비에서 쓰는 다이아를 구분해야 한다. [저장 안내](https://newgamescout.com/99-nights-in-the-forest/save-progress)와 [기존 공략](https://backyarddrunkard.com/game-guides/99nitf-save-progress/)에 따르면 새 판에서는 캠프와 장비를 다시 마련하고 다이아·해금 직업·최고 기록은 이어진다. [진행 중인 팀에 재합류한 사례](https://www.reddit.com/r/99nightsintheforest/comments/1vjkl9v/)만으로 전원 종료 후 이어하기가 가능하다고 판단하지 않았다.

![로비 일일 임무 세 개와 초기화까지 9시간 48분](images/quests.jpg)

*I07 · [esports.gg / Grandma’s Favourite Games](https://esports.gg/news/roblox/diamonds-99-nights-in-the-forest/). 가구 20종, 특수 나무 벌목, 4레벨 요새 공략이 한 화면에 있다. 9시간 48분은 촬영 당시 남은 시간이다.*

| 다이아 유입 | 일반 보상 | 플레이 방식에 미치는 영향 |
| --- | --- | --- |
| 생존 | 50일 2개, 99일 추가 3개 | 완주까지 이정표 보상 합계 5개. 영상 C에서 마지막 +3을 대조했다. |
| 일일 임무 | 1개당 5개, 하루 세 과제 합계 15개 | 완주 외에 판을 시작할 구체적인 이유 세 가지가 생긴다. 고난도 과제도 섞인다. |
| 신도 요새 | 다이아 상자 5개 사례 | 잘 싸우는 팀은 이미 구축한 기지를 활용해 원정을 반복한다. |
| 아이 친밀도 | Kraken·Squid·Koala 각각 5레벨 배지 5·6·8개 | 배지판에서 수령한다. 반복 상자 수급과 분리한다. |

[관찰] [일반·하드 구분](https://esports.gg/news/roblox/diamonds-99-nights-in-the-forest/) · [요새와 과제](https://rblxguide.com/games/99-nights-in-the-forest/updates/how-to-get-diamonds) · [돌봄 배지](https://allthings.how/99-nights-in-the-forest-what-the-kids-have-jobs-update-adds/). **일반 99일의 생존 이정표와 일일 과제 하나의 보상량은 같다.** 걸리는 시간이나 성공 확률은 다르다. 배지, 두 배 행사, 코드는 기본 계산에서 빼고 같은 판에서 중복 획득할 수 있다는 점을 남겼다.

| 직업 | 정가 사례 | 생존 보상만 모으면 | 하루 세 과제만 모으면 |
| --- | --- | --- | --- |
| Camper · 허기 관리 | 10개 | 2판 | 1일 |
| Scavenger · 운반량 증가 | 25개 | 5판 | 2일 |
| Medic · 붕대 2개 | 40개 | 8판 | 3일 |

[추정] 잔액 0에서 [직업 가격](https://gamingroute.com/99-nights-classes-tier-list/)과 [능력 안내](https://robunavi.com/99-nights-in-the-forest/classes)를 기준으로 5개 또는 15개로 나눠 올림했다. [2026년 9월 개편 기록](https://oofwiki.com/99-nights-in-the-forest/updates)은 일반 직업 상시 판매와 순환 할인을 설명한다. 구판의 재고 대기를 현재 가격 계산에 넣지 않았다.

## 6. 수익화

### 어디에서 결제를 고려하나

| 노출 상황 | 목록 가격 · Robux | 무료 경로와 불확실성 |
| --- | --- | --- |
| 로비 다이아 구매 | 20개 99 / 100개 400 / 250개 900 / 700개 2,500 | 개당 4.95 / 4 / 3.60 / 3.57. 20개로 Scavenger까지 5개 부족하다. 일일 과제 하나로 채울 수 있다. |
| 자신·동료·전원 소생 | 목록 A 70 / 120 / 290, 자료 B 55 / 95 / 230 | 살아 있는 동료의 붕대가 대안이다. 세 옵션의 동시 노출, 지역가와 현행 결제창 가격은 미확인이다. |
| Decorator Pass | 199, 패스 ID 1637362713 | 꾸미기 도구와 가구 거래 편의. 다이아 직업과 별도다. |

[관찰] [목록 A](https://virtualeconomyindex.com/roblox/99-nights/) · [자료 B](https://golrox.com/en/blog/99-nights-in-the-forest-roblox) · [패스 등록](https://www.rolimons.com/gamepass/1637362713). 판매 중지된 구 직업 패스, 사용자의 실제 결제 금액과 매출 비중은 따로 봐야 한다. [상품 원자료](data/06-products.csv)

## 7. 유저 이해

### 함께한 판에 대한 공개 사례

| 공개 사례 | 관찰한 행동 | 대안 설명과 개발 판단 |
| --- | --- | --- |
| [무작위 5인 · 2026-06-26](https://www.reddit.com/r/99nightsintheforest/comments/1ug55vd) | 65일에도 모두 남아 있어 팀 배지를 함께 노렸다. 두 명을 살리고 99일 후 친구를 맺었다. | 원래 호흡이 잘 맞은 팀일 수도 있다. 다음 판 동행을 측정한다. |
| [공동 고철 갈등 · 06-10](https://www.reddit.com/r/99nightsintheforest/comments/1u20xgw) | 동료가 선반을 벽처럼 배치한 뒤 불이 꺼지고 이탈했다는 글이다. | 고철 사용과 연료 고갈의 인과는 불명확하다. 합의할 다음 제작물만 공유해 본다. |
| [시간 부족 · 05-31](https://www.reddit.com/r/99nightsintheforest/comments/1tswkyj) | 일정 때문에 초반에 떠나며 장비를 남기거나 혼자 시작한다는 반응이 있다. | 전투 난도를 낮춰도 해결하기 어렵다. 남은 밤을 알려주고 이탈 전 물자 인계를 돕는다. |
| [초보 팀 · lwz 05:03](https://www.youtube.com/watch?v=BYMWhGWUXJ8&t=303s) | 설명란에 따르면 친구가 죽어 [17:05](https://www.youtube.com/watch?v=BYMWhGWUXJ8&t=1025s)에 다시 시작한다. | 실패가 즉시 세션 종료로 이어지지 않았다. 재도전과 완전 이탈을 나눠 본다. |

**이어서 볼 추가 분석** · [A1. 장기 인기와 주말 복귀](#a1-장기-인기와-주말-복귀) · [A2. 유저 연령대와 커뮤니티 운영](#a2-유저-연령대와-커뮤니티-운영)

> **미조사** · 이 게임의 유저 연령 비율과 숏폼에서 실제로 퍼진 장면. 위 발언만으로는 나이를 알 수 없다.

## 8. 소셜과 커뮤니티 운영

### 함께 남는 이유

[관찰] 동료가 쓰러지면 노란 표식을 찾고, 위험한 곳이면 자루에 담아 옮긴 뒤 붕대나 구급상자를 써서 살릴 수 있다. [PC 조작 가이드](https://www.pcgamer.com/games/survival-crafting/roblox-99-nights-in-the-forest-revive/)는 운반 F, 소생 E 길게 누르기를 설명한다. 전멸하면 이 경로를 쓸 생존자가 없다. 붕대를 한 명에게 몰아주면 그 사람이 쓰러지는 순간 팀의 선택지가 줄어든다.

![왼쪽 Top days 순위와 중앙 개인 최고 일수 및 99일 최단 시간](images/stats.jpg)

*I08 · [esports.gg / Grandma’s Favourite Games](https://esports.gg/news/roblox/diamonds-99-nights-in-the-forest/). 이 계정은 최고 228일, 최단 1시간 58분 36초다. 배지 25/54, 직업 3/40도 같이 보인다. 계정 한 개의 기록이다.*

[해석] ‘얼마나 오래 버텼나’와 ‘얼마나 빨리 99일을 넘겼나’는 상반된 숙련 목표다. [최단 시간을 선호한 반응](https://www.reddit.com/r/99nightsintheforest/comments/1uwnqms)도 있다. 화면 왼쪽 순위판의 서버·세계 범위, 전용 친구 순위, 순위 보상과 갱신 주기는 미확인이다. 채팅으로 기록을 비교하는 것과 전용 기능은 구분했다.

**이어서 볼 추가 분석** · [A1. 장기 인기와 주말 복귀](#a1-장기-인기와-주말-복귀) · [A2. 유저 연령대와 커뮤니티 운영](#a2-유저-연령대와-커뮤니티-운영)

> **미조사** · Discord 공지 원문, 공식 X 계정 여부.

## 9. 라이브 운영

### 업데이트와 별도 행사

| 자료 시점 | 참여와 시간 | 얻는 것과 돌아오는 경로 |
| --- | --- | --- |
| [개발진 · 2025-10](https://devforum.roblox.com/t/creator-spotlight-the-story-behind-99-nights-in-the-forest/4036940) | 당시 주말 패치 전 45분 샌드박스 파티 | 개발자 대화, 물품 지급, 버그 발견. 당시 핼러윈의 사탕과 한정 직업은 별도 시즌 콘텐츠다. |
| [가이드 · 2026-06](https://rblxguide.com/games/99-nights-in-the-forest/updates/update-party) | 5·10인 행사 방, 사전 카운트 30분과 본 행사 30분 구분 | 일반 일수·요새 보상과 배지 대신 운영자 지급을 설명한다. 종료 후 자동 복귀와 입장 마감 미확인. |
| [참가자 · 2026-11](https://www.reddit.com/r/99nightsintheforest/comments/1xqbclg/no_weekly_update_party/) | 패치가 없는 주에도 참여했다는 글과 늦게 도착한 사례 | 다이아 20개를 받았다는 반응과 못 받았다는 반응이 공존한다. 입장과 지급을 따로 기록한다. |
| [크리스마스 · 2026-12](https://oofwiki.com/99-nights-in-the-forest/updates) | 순록 구출 후 황금 선물을 여는 시즌 사례 | 지팡이 사탕을 로비 직업·가구·펫 스킨에 사용한다. 조사일의 진행 여부와 종료 시각은 미확인이다. |

한 영상에서 연속 두 회차의 개장과 폐장을 확인하지 못했다. 45분과 30분은 출처 시점별 설명이며 현재 고정 주기로 쓰지 않는다. [Roblox의 The Hollow](https://about.roblox.com/newsroom/2026/10/the-hollow-halloween-survival-event)는 사슴이 등장한 별도 플랫폼 행사라 일반전 보상에서 제외했다.

**이어서 볼 추가 분석** · [A1. 장기 인기와 주말 복귀](#a1-장기-인기와-주말-복귀)

## 10. 경쟁작과 포지션

### 죽음과 귀환을 다루는 방식

| 비교 대상 | 다음 행동을 부르는 것 | 99 Nights에서 달라지는 선택 |
| --- | --- | --- |
| [Dead Rails](https://www.roblox.com/games/116495829188952/Dead-Rails) | 치료제를 향해 열차로 전진한다. | 고정된 불까지 돌아와야 한다. 앞으로 더 갈 거리와 복귀 여유를 동시에 판단한다. |
| [DOORS](https://www.roblox.com/games/6516141723/DOORS) | 공식 소개부터 죽음을 통해 배우라고 권한다. | 동료가 회수할 기회가 남는다. 물자를 들고 우회해서라도 팀의 누적 시간을 지킬지 결정한다. |

## 11. 제작 시사점

### 첫 실험

> **핵심 인사이트 · 첫 시제품은 ‘돌아온 뒤 팀이 다음 목적지를 바꾸는가’로 평가한다.** 첫 구조가 끝나도 모두 불 앞에서 기다린다면 구조물과 몬스터를 추가하기 전에 다음 선택이 보이는지 점검한다.

[해석] 캠프 한 곳, 근처 폐가, 먼 동굴, 두 종류의 제작 선택, 두 번 이상의 낮과 밤이면 이 질문을 시험할 수 있다. 한 명이 원정을 떠난 사이 다른 한 명이 불을 살리고 침대를 완성할 수 있게 한다. 첫 아침에는 날짜 변화의 원인을 사람과 시설 단위로 표시한다.

| 순서 | 비교할 조건 | 성공 판단과 부작용 |
| --- | --- | --- |
| 1 · 귀환 | 배율만 표시 / 현재와 성공 후의 남은 밤을 함께 표시 | 배정 후 15분 안에 첫 외출·생환·두 번째 출발까지 한 팀 ÷ 전체 배정 팀. 첫밤 전멸과 무리한 구조 실패가 늘면 확대를 멈춘다. |
| 2 · 협동 | 작업대 기본 화면 / 팀원이 선택한 다음 제작물과 부족량 표시 | 다른 팀원이 재료를 보태 완성한 팀 ÷ 배정된 다인 팀. 두 번째 귀환 전 이탈과 제작 종류 감소를 함께 본다. |
| 3 · 재도전 | 기존 쓰러짐 안내 / 운반 가능 여부와 붕대 보유자 안내 | 첫 쓰러짐 후 무료 소생 성공 팀 ÷ 생존자가 남은 첫 쓰러짐 팀. 전체 전멸과 전멸 10분 내 재시작도 분리한다. |

팀 단위로 무작위 배정하고 실험은 한 번에 하나씩 진행한다. 솔로·친구·무작위 팀과 첫 판·재방문을 구분한다. **출발**은 캠프 경계 밖으로 나가 건물이나 동굴에 진입할 때, **생환**은 살아서 돌아와 물자를 넣거나 아이를 내려놓을 때로 정의한다. 경계만 왕복하는 행동은 제외한다.

날짜, 침대·아이 수, 목표, 출발·귀환, 전투불능·소생, 이탈 사유와 새 판 시작을 같은 판 식별자로 잇는다. 장기 판단에는 무작위로 만난 팀 중 두 명 이상이 7일 내 새 일반전을 함께 시작한 팀 비율을 쓴다. 끊겼던 방에 재접속한 경우와 행사 방은 제외한다. 현재 수치와 표본 분산이 없어 목표 상승폭은 실험 전 관측 후 정한다.

**이어서 볼 추가 분석** · [A1. 장기 인기와 주말 복귀](#a1-장기-인기와-주말-복귀)

---

## 추가 분석

요청 원문이 남아 있지 않아 질문은 당시 보고서의 내용을 바탕으로 다시 적었다.

---

### A1. 장기 인기와 주말 복귀

*요청일 2027-01-01 · 질문: 이미 99일을 넘긴 사람이 왜 다음 주에 다시 접속하나?*

친구와 99일을 넘기고 나면 두 가지 기록이 남는다. 얼마나 오래 살아남았는지, 얼마나 빨리 99일에 도달했는지다. 같은 팀이 다음 주에 반대 방향의 기록을 노릴 수 있다.

**[해석] 장기 인기의 가장 설득력 있는 이유는 실력이 다른 친구가 한 판을 함께 끝내고 다음 판의 목표까지 바꿀 수 있다는 점이다.** [Roblox의 2026년 결산](https://about.roblox.com/newsroom/2026/12/the-2026-roblox-replay-what-players-searched-wore-and-watched-and-what-comes-next)에서 총 플레이 시간 3위였으며, 함께 많이 플레이한 게임으로도 소개됐다. [인기 추이](#장기-인기의-근거) · [주말 효과](#주말에-얼마나-몰렸나) · [복귀와 이탈 사례](#다시-모이는-이유)

**이 분석에서 바꾼 비교 실험** · 첫 완주 후 같은 동료와 역할을 바꾸거나 기록을 단축할 수 있게 제안해 본다. 7일 안에 새 판을 함께 여는지 비교한다.

#### 장기 인기의 근거

[해석] 첫 분석에서는 **한 판에서 왜 다시 숲으로 나가는가**를 설명했다. 침대 제작과 아이 구조가 앞으로 버틸 밤을 줄여 주기 때문이다. 이번에 추가한 질문은 **이미 99일을 넘긴 사람이 왜 다음 주에 다시 접속하는가**다. 날짜 배율의 직접적인 이득은 완주 직전부터 사라지므로 다른 설명이 필요하다.

[확인] 2025년 6월 출시 후 [개발진이 소개한 2025년 최고 동접](https://devforum.roblox.com/t/creator-spotlight-the-story-behind-99-nights-in-the-forest/4036940)은 약 1,400만 명이다. 이 한순간의 기록보다 긴 인기를 판단하기에 적합한 근거는 [2025년 4분기 주주 서한](https://www.sec.gov/Archives/edgar/data/1315098/000131509826000009/ex991-q42025shareholder.htm)에서 이용자와 플레이 시간이 큰 작품으로 꼽혔고, 이듬해 [12월 15일 공식 결산](https://about.roblox.com/newsroom/2026/12/the-2026-roblox-replay-what-players-searched-wore-and-watched-and-what-comes-next)에서도 총 플레이 시간이 Brookhaven RP와 Steal An Egg에 이어 세 번째였다는 사실이다. 결산은 연말 전에 발표됐다.

**[관찰] 인기가 크게 식었던 구간도 있다.** MaxPower Gaming의 [7월 분석](https://www.maxpowergaming.co/post/roblox-top-games-july-26)과 [9월 표](https://www.maxpowergaming.co/post/roblox-s-top-games-in-september-2026-steal-an-egg-pulls-away-as-ride-a-pet-arrives)를 보면 2026년 평균 동접은 1월 55.7만 명 초과에서 5월 약 18.7만 명으로 하락했다. 6월 22.3만 명, 7월 24.3만 명으로 회복한 뒤 8월 19.9만 명, 9월 12.9만 명으로 다시 떨어졌다. 9월에도 이 집계의 8위였다.

다른 집계인 PlayTime에서 [11월 1~29일](https://playtimestats.com/most-popular-roblox-games/2026-11) 평균은 162,226명, [12월 2~31일](https://playtimestats.com/most-popular-roblox-games/2026-12)은 192,821명으로 **18.9% 증가**했다. 같은 기간 DOORS는 41.1% 감소했고 Blox Fruits는 74.5% 증가했다. 99 Nights는 두 번 모두 집계 대상 중 6위였지만 대상은 139작에서 298작으로 늘었다. 11월 30일과 12월 1일은 수집 누락으로 제외됐다. 두 사이트를 이어 하나의 연속 추세로 계산하지 않았다. [월별 수치 14건](data/11-months.csv)

#### 주말에 얼마나 몰렸나

![2026년 12월 11일부터 31일까지의 일평균 동접. 평일 18.1만 명, 주말 25.3만 명](images/weekends.svg)

*일평균 동접을 하루씩 같은 비중으로 계산했다. 민트색은 평일, 주황색은 토·일요일이다. [PlayTime 일별 표](https://playtimestats.com/game/99-nights-in-the-forest) · [세 게임의 같은 21일, 총 63행](data/10-daily.csv)*

[추정] 12월 11~31일 UTC 기준, 99 Nights는 평일 15일 평균 **181,013명**, 주말 6일 평균 **252,909명**이었다. 주말 증가율은 39.7%로 같은 날짜의 [Adopt Me!](https://playtimestats.com/game/adopt-me) 22.3%, [Blox Fruits](https://playtimestats.com/game/blox-fruits) 7.8%보다 높았다. 후자의 절대 동접은 더 크다. 각 게임의 운영 일정과 이용자 구성이 달라 협동 기능의 효과만 따로 계산할 수는 없다.

**토요일의 순간 최고치가 결과를 전부 설명할까?** 12일에 가장 붐빈 순간은 152만 5,866명이었지만 그날 평균은 30만 861명이었다. 토요일을 모두 빼고 일요일 세 번만 봐도 평균 240,942명으로 평일보다 33.1% 높다. 또 하루 최고 동접이 50만 명 이상이었던 12·19·22·26일을 통째로 제외하면 남은 17일 평균은 190,951명이다. 급등일 밖에도 이용 규모가 상당하다. 50만 명은 비교를 위한 임의 기준이고 연말 방학, 행사 잔여 효과, 장시간 접속은 남는다.

#### 다시 모이는 이유

##### 1. 함께할 수 있는 일이 많고, 함께 확인하는 결과는 하나다

[확인] [공동 개발자 Alec Kieft의 인터뷰](https://www.pcgamer.com/games/survival-crafting/with-a-peak-player-count-of-14-2-million-99-nights-in-the-forest-has-an-audience-other-multiplayer-games-would-kill-for-to-find-these-behemoth-playerbases-you-need-to-be-on-a-platform-like-roblox/)는 친구들이 긴 시간을 함께 낼 수 있는 주말에 어디까지 갈지 도전한다고 설명한다. 기사는 벌목과 기지 건설 중에는 대화할 여유도 있다고 짚었다.

[관찰] [가족 플레이 사례](https://www.reddit.com/r/99nightsintheforest/comments/1vr6rb2/any_parents_got_here_because_of_their_kids/)에서는 부모가 Vampire를, 자녀가 Chef를 골라 일주일에 한두 번 함께했다. 한쪽은 원정에 나서고 다른 쪽은 탐험·건축·요리를 즐겼다. 앞서 판독한 [협동 영상 1:11:10](https://www.youtube.com/watch?v=AmDaFnyw1sQ&t=4270s)에서는 캠프에 세 명이 나란히 섰다가 [15초 뒤](https://www.youtube.com/watch?v=AmDaFnyw1sQ&t=4285s) 아이 넷과 침대 넷의 합산 결과를 맞는다. 서로 다른 표본이므로 영상 속 세 명의 역할은 알 수 없다.

[해석] 팀에서 가장 잘 싸우는 사람을 따라다니지 않아도 기여할 자리가 있다. 낮에는 각자 좋아하는 일을 하고 밤에는 같은 장소에서 지난 원정 이야기를 나눈다. 성과가 각자의 장비에만 남았다면 요리와 건축을 좋아하는 사람이 전투를 좋아하는 친구와 매주 같은 판을 열 이유가 약해졌을 것이다.

##### 2. 완주자의 목표가 오래 버티기에서 빨리 끝내기로 바뀐다

[관찰] [다시 접속하는 동기를 묻는 글](https://www.reddit.com/r/99nightsintheforest/comments/1rimmr1/motivation_to_play/)에서 한 이용자는 흥미가 줄어든 뒤에도 친구와 약 55분 기록을 냈고, 사 놓고 쓰지 않았던 직업을 키우면서 다시 재미를 느꼈다고 했다. 다른 댓글의 목표는 장기 생존 순위였다. [개인 기록판](#함께-남는-이유)에 두 기록이 함께 있는 이유를 짐작할 수 있다.

[해석] 오래 살아남으려는 팀은 식량 생산과 방어에 투자한다. 반대로 최단 기록을 노리는 팀은 첫날부터 누가 고철을 모으고 누가 동굴에 갈지 나눈다. **같은 첫날의 선택이 달라지므로 숙련자가 처음부터 다시 할 이유가 생긴다.** 사슴은 첫 판에 기억하기 쉬운 얼굴을 주고, 재도전에서는 이전 판보다 잘할 수 있는 판단이 쌓인다.

##### 3. 본편 업데이트를 쉬어도 모일 날은 남겼다

[관찰] [개발진 팟캐스트](https://www.youtube.com/watch?v=hohwBQGQO7c)의 [전사 36:22~37:02](https://www.listennotes.com/da/podcasts/made-on-roblox/they-built-99-nights-in-3-c37eYUZ89Qy/transcript/)에는 약 6주간 쉬는 동안에도 상승세를 보였다는 회고가 있다. 구체적인 지표나 상승 폭은 밝히지 않았다. [당시 공지 보관본](https://abusetime.dev/games/99-nights-in-the-forest/archive?page=2)에는 본편이 쉬는 동안에도 토요일 파티가 이어진다고 적혀 있다. 4월 25일~6월 13일은 공지 노출 기간이다. 녹음과 전사 시각, 회차별 실제 개최 여부는 대조하지 못했다.

[해석] 이 사례는 매주 새 콘텐츠를 만들어야만 사람들이 온다는 설명을 약하게 만든다. 파티가 남아 있었으므로 운영을 전부 멈춰도 된다는 증거로 쓰기도 어렵다. [Creator Exchange의 업데이트 14건 요약](https://creatorexchange.io/roblox-game/7326934954/99-nights-in-the-forest)에서도 다음 주 평균이 증가한 경우는 6건이다. 선정 기준과 주별 원자료가 공개되지 않아 보조 근거로만 썼다.

##### 4. 새 콘텐츠가 익숙한 행동의 가치를 바꾼다

- **구조** · [7월과 8월의 아이 업데이트](https://abusetime.dev/games/99-nights-in-the-forest/archive?page=2) 이후에는 [구한 아이를 돌보면 벌목·낚시·요리·고철 수집을 맡길 수 있다](https://allthings.how/99-nights-in-the-forest-what-the-kids-have-jobs-update-adds/). 같은 동굴을 찾아도 이제는 일손을 구하는 목적이 더해진다.
- **다음 판 준비** · [4월 제물 가이드](https://allthings.how/99-nights-in-the-forest-offerings-guide-and-effects/)와 [별도 공략](https://progameguides.com/roblox/all-offerings-effects-in-99-nights-in-the-forest/)에서는 보유한 제물을 나중에 쓸 수 있고 파란 제물은 비가 올 때 불이 약해지는 속도를 늦춘다고 설명한다. 기지는 초기화돼도 다음 판의 조건을 바꿀 수 있다.
- **계절 행사** · [12월 순록 구조 토론](https://www.reddit.com/r/99nightsintheforest/comments/1ykh7qr/fast_way_to_grind_candy_canes/)에서는 다시 나타날 순록을 위해 썰매와 음식, 순간이동 설비를 미리 배치하자는 전략이 나왔다. 이미 보유한 직업이 보상이라면 수집하지 않겠다는 의견도 있었다.

##### 무엇이 이 설명을 뒤집을까

[관찰] [1,000일을 넘기고 지쳤다는 글](https://www.reddit.com/r/99nightsintheforest/comments/1tbcyj5/numbers_havent_moved/)과 [500일 이후에는 TV를 보며 식사·방어 위주로 조작했다는 사례](https://www.reddit.com/r/99nightsintheforest/comments/1vr6rb2/any_parents_got_here_because_of_their_kids/)도 있다. [유저 반응과 인터뷰 11건](data/12-return.csv)은 행동의 종류를 보여준다. 얼마나 흔한지는 알 수 없다.

[해석] 이용 시간이 긴 이유에는 신규 유입, 긴 한 판, 낮은 집중도로 계속 켜 둔 시간, 같은 친구의 재방문이 모두 들어갈 수 있다. [Roblox 추천 문서](https://create.roblox.com/docs/discovery)는 의도적으로 친구와 함께한 일수를 신호로 설명하지만, 추천 경로로 처음 유입된 이용자의 행동과 다른 유입 경로를 구분한다. 이 게임의 실제 추천 기여도와 30일 잔존율은 미공개다.

> **핵심 인사이트 · 개발팀이 먼저 검증할 질문은 ‘지난주에 같이 깬 친구와 이번 주에는 뭘 다르게 해 볼까’다.** 완주 화면에 기록만 보여 주는 팀과 역할 교대 또는 최단 기록 도전을 제안하는 팀을 무작위로 나눈다. 최초 완주 팀 중 두 명 이상이 다음 날부터 7일 안에 다른 판을 함께 시작한 비율을 비교한다. 기존 방 재접속과 파티 방은 뺀다. 전체 재도전율, 솔로 복귀율, 새 판의 역할 변경도 확인한다. 같은 팀 복귀가 늘지 않고 초보 유입과 판 길이만 늘었다면 이 설명의 우선순위를 낮춘다.

---

### A2. 유저 연령대와 커뮤니티 운영

*요청일 2027-01-02 · 질문: 미조사로 남은 유저 연령대, 커뮤니티 운영 부분도 분석해*

> **핵심 인사이트 · 이 질문의 결론** [해석] 이 게임은 쉬어 간 뒤 **지킬 수 있는 주기**로 돌아왔다. 매주 업데이트하다 8주를 쉬었고, 6월부터 11월 중순까지는 2주 간격을 유지했다. 넷이 함께 들어와야 재미있는 게임에서 정해진 날짜는 친구를 다시 모으는 약속이 된다.

#### 유저 연령대는 어디까지 알 수 있나

[확인] Roblox가 공개하는 나이 비율은 **플랫폼 전체** 값뿐이다. 게임별 비율은 제작자만 볼 수 있다.

| 연령대 | 비율 | 세대로 보면 |
|---|---:|---|
| 13세 미만 | 34% | 모두 알파세대 |
| 13~17세 | 37% | 13세는 알파세대, 14세부터 Z세대 |
| 18세 이상 | 29% | 30세까지 Z세대 |

[확인] 2026년 9월 30일까지 7일 동안 나이를 확인한 일일 이용자를 나눈 [회사 추정치](https://s27.q4cdn.com/984876518/files/content_files/Q3-2026-Earnings-Shareholder-Letter.pdf)다. 나이를 확인한 사람은 전체의 64%다. 세대는 2027년 1월의 나이로 나눴다. 이 비율을 이 게임의 비율로 옮겨 쓰면 안 된다.

[확인] 콘텐츠 등급은 Minimal이라 등급만 보면 5세부터 이용할 수 있다. 제작자는 [개발자 인터뷰](https://devforum.roblox.com/t/creator-spotlight-the-story-behind-99-nights-in-the-forest/4036940)에서 무섭되 어린 유저가 떠나지 않을 수준을 찾았다고 설명했다. [해석] 사슴 괴물은 쫓아오지만 잔인한 장면은 적다. 의도가 등급과 맞아떨어진 사례다. 다만 만든 사람의 목표일 뿐 실제 유저의 나이는 아니다.

#### 소식이 닿는 곳

| 채널 | 규모 | 맡은 역할 |
|---|---:|---|
| [Roblox 그룹](https://www.roblox.com/communities/6042520) | 13,076,390명 | 공지는 조회되지 않았다. 소개 글에서 Bee Swarm 그룹과 전쟁 중이라고 장난을 건다. |
| 공식 이벤트 | 전체 56건 | 업데이트 내용, 고친 버그, 늦어진 일정을 적는다. |
| [공식으로 안내되는 Discord](https://discord.gg/nightsintheforest) | 682,696명 | 코드가 먼저 나오는 곳으로 알려져 있다. |

[확인] 2026년 6월 30일부터 [외부 소셜 링크는 나이를 확인한 16세 이상에게만 보인다](https://devforum.roblox.com/t/roblox-kids-and-select-global-launch-upcoming-updates-to-eligibility-ads-manager-and-expedited-review/4685717). [해석] 이벤트 설명을 패치 기록으로 쓰는 방식은 나이와 상관없이 읽을 수 있어 좋다.

#### 업데이트를 알리는 리듬

| 시작(한국 시각) | 행사 | 등록 시점 | 알림 신청 |
|---|---|---:|---:|
| 7월 26일(일) 02:00 | The Bee MINI Biome | 11일 전 | 1,189,668 |
| 8월 23일(일) 02:00 | Biome Refresher | 6일 전 | 678,951 |
| 10월 18일(일) 02:00 | Trick or Treat | 14일 전 | 1,250,438 |
| 12월 13일(일) 03:00 | CHRISTMAS WEEK 1 | 10일 전 | 593,636 |
| 12월 23일(수) 03:30 | CHRISTMAS WEEK 2 | 3일 전 | 349,488 |
| 1월 3일(일) 03:30 예정 | The Snow is Melting | 40시간 전 | 67,876 |

[확인] 2026년 7월 이후 시작하는 [공식 이벤트 16건](https://apis.roblox.com/virtual-events/v1/universes/7326934954/virtual-events)을 조회했다. 행사가 많아 신청이 가장 많은 세 건과 최근 세 건만 골랐다. 시작일 간격의 중앙값은 14일, 등록 시점의 중앙값은 4일 전이다. 알림 신청은 1월 2일 오후 2시 무렵의 누적 값이며 실제 참여 인원이 아니다. [전체 기록](explorer.html#file-community-ops)

[확인] 3월부터 4월 19일까지는 대부분 일주일 간격이었다. 56일을 쉰 뒤 6월 14일에 돌아와 11월 15일까지 2주마다 일요일 새벽에 열었다. 10월 26일 행사 하나만 그 사이에 더해졌다. 연말에는 추수감사절과 크리스마스 행사가 이어져 7~11일 간격이 됐다. 1월 3일 행사는 조회한 시각에 아직 시작 전이다.

[해석] 알림 신청은 할로윈과 새 지역처럼 이름만으로 무엇이 달라지는지 알 수 있는 행사에 몰렸다. 평소 업데이트에도 바뀌는 장면 하나를 제목에 쓰는 편이 낫다.

#### 코드는 사과와 축하에 쓴다

[관찰] 첫 코드 afterparty는 화산 업데이트의 [오류를 사과하며](https://www.pcgamesn.com/99-nights-in-the-forest/codes) 나왔다. 그 뒤로는 복귀와 수상을 기념한 코드가 확인된다. 보상은 다이아 15개 안팎이다. [해석] 코드가 드물어 매일 찾아볼 필요가 없고, 나올 때마다 이유가 분명하다.

#### 문제가 생겼을 때

| 시점 | 일어난 일과 대응 | 배울 점 |
|---|---|---|
| 2025년 10월 | 업데이트 직전 개발자가 유저와 함께 노는 [45분 파티](https://devforum.roblox.com/t/creator-spotlight-the-story-behind-99-nights-in-the-forest/4036940)를 열고 버그도 찾았다. | 대화와 시험을 한자리에서 했다. |
| 2026년 10~11월 | 이벤트 설명에 마우스 고정, Xbox 길들이기 같은 수정 내역과 늦어진 유료 추가 콘텐츠 일정을 적었다. | 늦는 것도 업데이트 소식에 넣었다. |

#### 우리 게임에 적용한다면

| 결정 | 만들 것과 판단 기준 |
|---|---|
| 먼저 만들 것 | 다음 업데이트 날짜를 결산 화면에 보여 주기. 함께한 친구와 다시 접속한 비율을 본다. |
| 비교 실험할 것 | 1주 간격과 2주 간격. 업데이트 사흘 뒤에도 남은 파티 수를 비교한다. |
| 보류할 것 | 지킬 수 없는 매주 업데이트 약속. 세 번 분량을 미리 만든 뒤 주기를 줄인다. |

---

## Reference

**조사 기준** 2027-01-01 KST · [Roblox 일반 생존](https://www.roblox.com/games/79546208627805/99-Nights-in-the-Forest) · Grandma’s Favourite Games · Place 79546208627805 · Universe 7326934954. 라이브 빌드 번호, 매출, 내부 리텐션, 결제창, 모바일 조작은 확인하지 못했다. 직접 플레이 없이 공개 영상 4편의 지정 시점을 재생해 판독했다. 전 구간 연속 계측은 하지 않았다.

- **[확인]** 공식 소개·개발진 발표. **[관찰]** 공개 영상·이미지·가이드·개인 사례. **[추정]** 명시한 조건의 계산. **[해석]** 설계 판단과 제안. **[미확인]** 현행 여부 또는 근거 부족.
- **영상** [A Magib](https://www.youtube.com/watch?v=QU8-0vIdS_E&t=79s) · [B Pinnat](https://www.youtube.com/watch?v=KtII1JBdIPQ&t=278s) · [C Turankh](https://www.youtube.com/watch?v=AmDaFnyw1sQ&t=4285s) · [D 구조 가이드](https://www.youtube.com/watch?v=V4BMGT0Tukw&t=167s)는 화면 판독, [E lwz](https://www.youtube.com/watch?v=BYMWhGWUXJ8&t=8458s)는 설명란만 참고했다. 시간은 각 영상 시작 기준이다. 큰 편집 자막과 제작자 로고는 게임 HUD에서 제외했다.
- **근거 범위** [개발진 인터뷰](https://devforum.roblox.com/t/creator-spotlight-the-story-behind-99-nights-in-the-forest/4036940)와 [공식 수상 내역](https://about.roblox.com/newsroom/2026/09/2026-roblox-innovation-awards)은 해당 시점의 설명이다. 독립 공략은 당시 자료로 읽고, Reddit은 검색 색인의 글·댓글 표본으로만 사용했다. 전원 이탈 후 복구, 첫 동굴 잠금, 작업대 3 비용은 같은 버전에서 재검증할 항목이다.
- **원자료** [타임라인](data/01-timeline.csv) · [제작](data/02-crafting.csv) · [남은 밤](data/03-nights.csv) · [시스템](data/04-systems.csv) · [다이아](data/05-diamonds.csv) · [상품](data/06-products.csv) · [시장](data/07-market.csv) · [공식 자료와 반응](data/08-evidence.csv) · [이미지 원본](data/09-images.csv). 추가 조사 자료는 [일별 동접](data/10-daily.csv) · [월간 비교](data/11-months.csv) · [재도전 사례](data/12-return.csv)다. 실제 화면 7장과 개발 스케치 1장에 출처를 표시했다. 동선과 HUD 두 도식은 분석용으로 재구성했다.
- **추가 분석 A2**의 조사일은 2027년 1월 2일이다. 그룹 회원과 행사는 오후 2시 무렵 Roblox 공개 API에서, Discord 인원은 초대 정보에서 읽었다. 서버에 들어가거나 코드를 입력하지는 않았다. X 게시물과 로그인이 필요한 공식 링크는 확인하지 못했다. 항목별 출처와 한계는 [연령대와 커뮤니티 운영 자료](explorer.html#file-community-ops)에 있다.
