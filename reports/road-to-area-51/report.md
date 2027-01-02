# Road to Area 51 │ Roblox 종합 역기획 분석

2026.12.30 UTC  ·  Product Teardown Lab  ·  Place 115862955981341

<!-- page 001 -->

<a id="c00"></a>

### 언제 차를 세울 것인가

**51마일을 달리는 동안 가장 중요한 결정은 지금 내려서 무엇을 챙기고 누굴 데려갈지다.** 운전은 결정을 재촉한다. 짐칸은 그때 내린 결정들이 다음 위기에서 어떤 차이를 만드는지 보여 준다.

![Q262 · 연료가 떨어진 트럭 앞에 Young Candlewick이 나타났다. 짐칸에는 작은 적이 올라와 있다.](figures/Q262.jpg)

> **핵심 인사이트 · 트럭을 세울 이유와 다시 탈 이유가 한곳에서 생긴다.** [해석] 안전한 곳까지 달리고 싶어도 그곳에서 쓸 돈과 연료, 쓰러졌을 때 달려올 동료는 길 위에서 마련해야 한다.

|디렉터 판단|현행 게임에서 우선할 일|
|---|---|
|**먼저 만들 것**|[해석] 첫 정차에서 **줍기 → 싣기 → 쓰거나 팔기 → 다음 출발** 중 어디서 막히는지 기록한다. [주점에서 개당 $90인 물건 두 개](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=624s)를 찾은 뒤 [11초 만에](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=635s) 현금이 $342에서 $522로 늘었다.|
|**비교 실험할 것**|[해석] 첫 폐품 20개로 총좌를 권할 때 솔로와 파티에 다른 도움말을 보인다. 첫 하차 생존과 다음 출발을 함께 비교한다. [A의 총좌 제작](data/play_log.csv "P105") · [동료의 제작](https://www.youtube.com/watch?v=TmrG56BQfaY&t=185s)|
|**보류할 것**|[해석] 유료 부활 압박 확대와 외형 가짓수 추가. [Earl의 구조 예고](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1870s)에서 가격도 보였다. 구매 직전 혼선과 신규 외형의 사용 빈도부터 확인한다.|

**추가 분석에서 더해진 판단**

- [A1. 유저 연령대와 커뮤니티 운영](#a1-유저-연령대와-커뮤니티-운영) · 좋아요 목표를 로비 표지판에 걸고 달성 코드를 그 자리에서 공개한다. 다음 일정은 이번 공지 안에서 알린다.
- [A2. 시간대로 본 지역과 Discord 공지, 새해 코드](#a2-시간대로-본-지역과-discord-공지-새해-코드) · 코드와 보상, 종료 시각을 한 줄에 적는다. 부정행위의 차단 기준도 공개한다.

<!-- page 002 -->

### 세 번의 실패와 열 번의 완주에서 바뀐 판단

[확인] 일반 두 판과 북극 한 판을 직접 혼자 플레이했다. 세 판 모두 초반에 쓰러졌다. [관찰] 후반은 별도로 영상 열 편의 성공 결산을 대조했다. 아래 수치는 2026년 12월 30일 조회 기준이다.

|처음 세운 가설|판단을 바꾼 근거|의사결정에 미치는 영향 [해석]|
|---|---|---|
|기름이 떨어지면 끝난다|[확인] 일반 B에서 정지 뒤 13 MPH로 재출발했다. 북극 C에서는 급유 전에 0→6→12 MPH가 나왔다. [Q101\~102](data/play_log.csv "Q101") · [Q194\~196](data/play_log.csv "Q194")|느린 차로 위험 지대를 얼마나 오래 통과해야 하는지가 핵심이다. 고갈과 전멸 사이를 따로 측정한다.|
|구조는 수집 과제다|[관찰] [먼저 구조한 Earl](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=675s)이 [약 20분 뒤](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1875s) 쓰러진 플레이어를 일으켰다. 결산에도 이름이 남는다.|구조의 보상이 늦게 도착한다. 누가 누구를 구했는지 알려야 다음 판에 다시 샛길로 들어갈 이유가 생긴다.|
|거대한 적이 시간을 채운다|[관찰] 2인 영상에서 탐색과 파밍이 67/151, 전투 24/151이었다. 전투가 16/40인 솔로 편집본은 결과창의 105분을 약 20분에 압축했다. [행동 비중](data/time_shares.csv)|영상을 클릭할 이유와 실제로 오래 하는 행동에 다른 기준을 적용한다.|
|보상은 거리에 비례한다|[관찰] 51.0 MI 본선 여섯 건이 +202\~223 스탬프, 도심 27.7 MI 한 건은 +243이다. [결과 화면](data/run_results.csv)|경로별 목표와 계정 혜택을 먼저 분리한다. 장거리 보상이 부족하다는 진단은 아직 이르다.|

#### 성과와 위험 신호

[확인] [Roblox](https://games.roblox.com/v1/games?universeIds=10776816185)는 07:00 UTC 방문 **214,856,049회**, 동접 **42,017명**을 표시했다. [평가](https://games.roblox.com/v1/games/votes?universeIds=10776816185) 중 긍정은 **94.05%**였다. [관찰] [외부 시계열](https://www.rolimons.com/game/115862955981341)에서 12월 30일 06시로 끝나는 7일의 정각 평균 동접은 직전 주보다 **29.5% 낮았다**. 누적 호평과 현재 활동은 다른 방향으로 움직일 수 있다.

> **핵심 인사이트 · 첫 마을까지 간 사람과 그 전에 내려버린 사람을 나눠 봐야 한다.** [해석] 영상의 완주자만 보면 첫 하차에서 잃는 기회를 놓친다. 실제 신규 이용자별 첫 정차·첫 거래·다음 날 복귀는 [미확인]이다.

<!-- page 003 -->

<a id="ccontents"></a>

## 1. 게임 개요와 시장 성과

### CHAPTER 01. 게임 기본 정보와 시장 성과

#### 동명 게임을 가르는 세 번호와 공개 시점

[확인] [Road to Area 51](https://www.roblox.com/games/115862955981341/Road-to-Area-51)은 외계인이 점령한 도시에서 출발해 51마일을 달리고, 51구역에 들어가 침공을 끝내는 게임이다. 12월 30일 제목 앞에는 선물 아이콘이 있었다. 아래 세 번호 중 하나라도 맞지 않는 작품의 성과는 합치지 않았다.

|항목|공식 자료에서 확인한 것|남는 질문|
|---|---|---|
|작품 식별|[Universe 10776816185](https://games.roblox.com/v1/games?universeIds=10776816185) · 시작 Place **115862955981341** · 게시 그룹 [Road to Area 51](https://www.roblox.com/communities/51718762/Road-to-Area-51) (51718762)|별도 개발용 장소가 있는지와 한 서버 안의 세션 수는 공개 목록 밖이다.|
|개발 주체|[확인] [그룹 소유자](https://groups.roblox.com/v1/groups/51718762) vgmsgame, [관리자](https://groups.roblox.com/v1/groups/51718762/roles/918890005/users?limit=10&sortOrder=Asc) BigJuiceDev·CoolObbyGod. 07:48\~49 UTC 조회.|[미확인] 개인별 제작 범위, 법인·외주 관계는 크레디트가 필요하다.|
|기존 작품|[확인] [이 그룹의 공개 작품](https://games.roblox.com/v2/groups/51718762/gamesV2?accessFilter=Public&limit=100&sortOrder=Asc)은 1건이었다. [같은 소유자 ID의 다른 그룹](https://groups.roblox.com/v2/groups?groupIds=51718762%2C235636202%2C412605180)에 [67 Brainrots in the Forest 등](https://games.roblox.com/v1/games?universeIds=9872200849%2C9997826923)과 [DEEPER](https://games.roblox.com/v1/games?universeIds=10769243125)가 있다.|같은 팀의 전작으로 인정하려면 당시 소유 관계와 제작진 대조가 필요하다.|
|장르·규모|[확인] [공식 장르](https://games.roblox.com/v1/games?universeIds=10776816185) Adventure, 세부 항목 공란. 최대 50명. [공식 소개](https://www.roblox.com/games/115862955981341/Road-to-Area-51) 트럭당 4명. [인원 선택](data/play_log.csv "P21")은 1\~4명.|[해석] 차량을 거점으로 삼는 협동 생존 어드벤처다. 게임의 수용 설정과 파티 상한은 별개다.|
|플랫폼|[확인] Mac에서 키보드·마우스 사용. [관찰] [터치](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=150s)와 [게임패드 안내](https://www.youtube.com/watch?v=k5IcI-ZRglQ&t=146s). [추정] [첫 패치 보관본](https://pluvarion.com/games/10776816185/events/area51-release-patch-1--1YxhoRuzFvw/)에 콘솔 지원 기록.|[미확인] 지원 기종 전체·VR·콘솔별 동작. 패드 표시는 PC에서도 가능해 기기 확정에 쓰지 않았다.|

##### 최초 공개일과 첫 패치 사이의 공백

[확인] 그룹은 [11월 11일](https://groups.roblox.com/v2/groups?groupIds=51718762), 경험은 [11월 15일 05:36 UTC](https://games.roblox.com/v1/games?universeIds=10776816185) 생성됐다. [첫 탑승·일반 완주 배지](https://badges.roblox.com/v1/universes/10776816185/badges?limit=100&sortOrder=Asc)는 11월 30일 생성됐다. 게임 내 첫 패치 날짜는 [12월 6일](data/play_log.csv "P8")이다.

[관찰] [11월 30일 08시 방문 기록](https://rovitals.com/game/115862955981341)에 이미 192,768회가 있다. [미확인] 최초 일반 공개일은 공개 전환 이력이나 개방 공지가 필요하다. 테스트 가능성이 있는 방문과 자산 생성일은 단독으로 출시일을 확정하지 못한다.

<!-- page 006 -->

#### 한때 14만 명이 동시에 플레이했다

[확인] **2026년 12월 30일 07:00:04 UTC**에 [Roblox 게임 정보](https://games.roblox.com/v1/games?universeIds=10776816185)를 조회했다. 1초 뒤 [투표 응답](https://games.roblox.com/v1/games/votes?universeIds=10776816185)을 대조했다. 마지막 메타데이터 수정 표시는 12월 29일 22:48:28 UTC였다.

|누적 방문|순간 동접|즐겨찾기|좋아요|싫어요|긍정률|
|---:|---:|---:|---:|---:|---:|
|214,856,049|42,017|465,843|128,237|8,117|94.05%|

![12월 7일부터 30일까지 정각 동시접속 556개와 일평균](figures/ccu.svg)

[관찰] [Rolimon’s](https://www.rolimons.com/game/115862955981341) 12월 7일 03시\~30일 06시 정각 556개 평균은 **78,080명**이다. 19일 18시 **144,207명**은 보존된 정각 최댓값이다. [관찰] 같은 날의 추적기별 최고 기록은 [RoVitals 145,473명](https://rovitals.com/game/115862955981341), [Pluvarion 145,523명](https://pluvarion.com/games/10776816185/), [GameData.live 145,740명](https://gamedata.live/game/road-to-area-51)이다. 세 곳의 추적 시작일은 각각 11/27, 12/1, 12/2다.

> **핵심 인사이트 · 12월 19일 최고 정각 표본은 성탄 1부 시작보다 약 4시간 빠르다.** [해석] 업데이트 당일의 높은 수요에는 평소 토요일 흐름과 사전 기대도 섞인다. 12일에도 18시 정각에 139,933명이 보였다. [공개 행사 시각](https://pluvarion.com/games/10776816185/events/)

[미확인] 서비스 전체의 절대 최고·평균, 고유 계정 수와 연령·국가 분포. [관찰] [시계열 1,401행](data/market_history.csv)은 후반에 10분 단위로 촘촘해진다. 모두 같은 가중치로 평균하면 73,326명이 되어 후반 하락이 더 크게 반영된다. 위 선은 on_hour_utc가 1인 행만 썼다. 긍정률 분모는 찬반 합계 136,354표다.

<!-- page 007 -->

#### 방문은 커졌고, 방문당 즐겨찾기 증가는 둔해졌다

[관찰] [외부 일중 최고 동접](https://gamedata.live/game/road-to-area-51)이 12월 2일 1,622명에서 5일 19,943명, 8일 49,430명으로 늘었다. [Trendoday](https://trendoday.com/roblox/game/10776816185-road-to-area-51)는 8일 Up & Coming 1위, 13일 Most Played 12위, 14일 Trending 1위를 표시한다. 세 지면의 순위 기준은 다르다. 6일 패치 전에도 성장 중이었고, 12일 업데이트 전에 급상승 지면 첫 자리에 올랐다.

![완전한 하루의 방문 순증과 누적 방문 이정표](figures/market-growth.svg)

|UTC 7일씩|정각 평균 동접|방문 순증|즐겨찾기 순증|방문 천 회당 순증|
|---|---:|---:|---:|---:|
|12/8\~14|71,372|55,881,425|182,309|3.26|
|12/15\~21|96,007|77,489,555|149,600|1.93|
|12/22\~28|78,657|65,172,059|91,626|1.41|

[관찰] [누적 방문 표본](data/market_history.csv)에서 처음 1천만을 넘은 관측은 8일 10시, 1억은 18일 21시, 2억은 27일 22:50이었다. 20일 일평균은 122,495명, 일 방문 순증은 14,380,842회로 둘 다 완전한 하루 중 최대였다. 29일은 52,279명과 5,986,823회다.

[해석] 콘텐츠를 처음 발견한 사람이 줄었거나, 이미 즐겨찾기한 이용자가 더 자주 들어왔을 수 있다. 취소도 순증을 낮춘다. 이를 신규 유저의 전환율로 쓰려면 최초 방문과 기존 즐겨찾기 상태를 연결해야 한다.

[관찰] 표는 각 화요일 00시부터 일주일 뒤 00시까지 누적치의 차이와 168개 정각 평균이다. 별도로 16·23·30일 06시를 경계로 직전 7일과 마지막 7일을 비교하면 평균 동접 99,487→70,111명, 방문 80,522,574→58,511,919회다. 시작 정각을 빼고 끝 정각을 넣었다. [원자료](https://www.rolimons.com/game/115862955981341) · [이벤트 전후](data/market_windows.csv)

<!-- page 008 -->

#### 평균 13분과 74분 완주가 함께 보이는 이유

[추정] [Rolimon’s](https://www.rolimons.com/game/115862955981341)의 평균 플레이 시간 표시는 12월 30일 07:00:05 UTC에 **12.96분**이었다. 07:34 무렵 비교 조회에서는 **12.47분**이었다. 이는 외부 추정치다. [관찰] 서로 다른 여섯 본선 성공 장면의 게임 내 MIN 표시는 **36·63·73·75·80·105분**으로 중앙값이 74분이다. [결과창 대조](data/run_results.csv)

|대상|실제로 센 것|여기서 말할 수 없는 것|
|---|---|---|
|외부 체류값|[관찰] 정각 556개의 추정값 중앙 12.54분. 10\~90백분위 11.50\~13.47분. 12/10 00시 506.071분 이상치도 보존.|개별 이용자의 세션 중앙값과 평균. 여러 번 방문한 사람의 총시간.|
|성공 결산|[관찰] 51.0 MI 본선만, 같은 결산의 여러 프레임을 한 번으로 셌다. [스피드런](https://www.youtube.com/watch?v=-plOgOd7hcw&t=1322s)과 [편집 솔로](https://www.youtube.com/watch?v=envX6I81sRc&t=1197s) 포함.|전체 성공률, 대표 완주 시간, 계정당 평균 플레이 횟수.|
|실패 결산|[확인] A는 10분·1.1 MI, C는 13분·3.1 MI. B는 종료 화면을 놓쳤다. [A](data/play_log.csv "P129") · [C](data/play_log.csv "Q270")|신규 이용자의 평균 실패 시간. 조사를 위해 멈춘 시간이 섞여 있다.|

> **핵심 인사이트 · 한 판의 결말이 멀수록 초반에도 독립적으로 만족할 결과가 필요하다.** [해석] 첫 10분을 목적지까지의 준비로만 보면 출발 마당의 선택, 첫 구조, 배지나 짧은 실패 뒤의 레벨 상승을 놓친다.

##### 누가 들어오고 어디에 자리하는가

[관찰] [직접 해보고 싶어 이름을 묻는 시청자](https://www.youtube.com/watch?v=5Ryfjf2VcaM&lc=UgyZTnctnB8M1W4UZPd4AaABAg), [혼자와 친구 플레이를 함께 권하는 이용자](https://www.reddit.com/r/roblox/comments/1yeifpl/any_other_20_year_olds_with_good_games_to_suggest/), [다른 엔딩을 요청한 시청자](https://www.youtube.com/watch?v=NWm38NbYiUw&lc=UgzyTmvijk9wKNj1kZ14AaABAg), [고레벨 도전자](https://www.youtube.com/watch?v=Yq6BoHsDaVA&t=90s)가 각각 보였다. [해석] 이들을 구경 후 입문, 동행 놀이, 수집·공략의 행동 집단으로 나누는 것이 실용적이다. 연령과 시장별 비중은 [미확인]이다.

[확인] [동일 시각 비교](https://games.roblox.com/v1/games?universeIds=10776816185,5650396773,7018190066,10767732058,5221411178,10777975337)에서 본작의 순간 동접은 Dead Rails보다 높고 누적 방문은 작았다. [해석] 새로 주목받은 협동 여정이라는 위치는 보이지만 장기 선두 여부는 [24장](#c24)의 규모·운영 기간 차이를 함께 봐야 한다.

<!-- page 009 -->

<a id="c02"></a>

## 2. 핵심 재미와 반복 루프

### CHAPTER 02. 핵심 정체성과 재미

#### 멀리 가려면, 일단 내려야 한다

> **핵심 인사이트 · [해석] 한 대의 트럭으로 위기를 통과하면서, 길가에 놓인 사람과 물건 중 무엇을 다음 위기에 데려갈지 고르는 협동 생존 여행이다.**

[관찰] [38분 47초](https://www.youtube.com/watch?v=FxllhpHv7A0&t=2327s)에 운전자는 시속 78마일로 달린다. Lulu까지 120m, 오른쪽 진출로까지 425피트, 연료 부족 19, 동료의 급유 요청이 한꺼번에 나타난다. 멈추면 당장 뒤를 봐야 하고, 지나치면 다음 사람이나 연료를 언제 만날지 알 수 없다.

![Q85 · 일반 B에서는 Vance가 무전할 때 붉은 연기와 저연료 표시가 겹친다.](figures/Q85.jpg) ![Q245 · 북극 C에서 왼쪽 분기 안내가 뜬 순간에도 트럭은 오른쪽에 있다.](figures/Q245.jpg)

##### 입구에서 무엇을 약속하는가

[확인] [공식 소개](https://www.roblox.com/games/115862955981341/Road-to-Area-51)의 약속은 명료하다. 함께 트럭에 타고 51마일을 가서 침공을 끝낸다. [관찰] [친구가 TV만 보는 짧은 영상](https://www.youtube.com/watch?v=5Ryfjf2VcaM&t=0s)의 [한 댓글](https://www.youtube.com/watch?v=5Ryfjf2VcaM&lc=UgyZTnctnB8M1W4UZPd4AaABAg)은 게임 이름과 플레이 의향을 직접 적었다. [해석] 도착하면 무엇이 나올지와 내 친구가 그 상황에서 어떻게 할지가 서로 다른 진입 동기다. 어느 쪽이 더 큰지는 노출별 유입 추적이 필요하다.

##### 계속 달리는 이유

[해석] 초반에는 눈앞의 연료가, 중반에는 잃기 아까운 장비와 동료가, 끝에는 전진 거리와 결말이 기준이 된다. 앞에서 지나친 선택지가 다음 회차 목표로 남는다. [비밀 결말 요청](https://www.youtube.com/watch?v=uCx65hUn2KM&lc=UgzpzvznIxRZZl8TqbR4AaABAg)과 [성탄 플레이 요청](https://www.youtube.com/watch?v=tF_p3acDYK0&lc=Ugw2a9q5iTdZXM0uHfN4AaABAg)은 미지의 경로에 대한 관심을 보여 준다. 시청 요청을 실제 재접속으로 집계하지 않았다.

<!-- page 010 -->

#### 무엇이 재미를 만들고, 어디서 지루해지는가

|중요도 [해석]|플레이어가 느낄 수 있는 순간|왜 강하거나 약한가|
|---|---|---|
|핵심 · 정차|[확인] [수색 직후](data/play_log.csv "Q43") 가방 속 $12·$80을 보고 [저가 사체만](data/play_log.csv "Q62") 연료로 넣었다.|같은 칸에 든 물건의 미래 가치가 다르다. 연료가 모자랄수록 지금 태울 가치가 올라간다.|
|핵심 · 재출발|[관찰] [Earl 동승](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=675s) 후 [역으로 구조받아](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1885s) 다시 조작한다.|앞선 우회가 쓸모 있었다는 회답이다. 예상 밖의 생환과 자신이 내린 결정에 대한 보상이 한 장면에서 만난다.|
|핵심 · 완결|[관찰] [보라색 보스 바](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4455s) 뒤 [트럭과 구조 명단](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4525s)이 남는다.|마지막 적의 소멸, 누적 거리, 동료 생존을 한 번에 결산한다. 팀의 기억을 회수하는 시간이 된다.|
|증폭 · 분업|[관찰] [관람차 위 구조 시점](https://www.youtube.com/watch?v=NWm38NbYiUw&t=1043s)과 [외곽 엄호 시점](https://www.youtube.com/watch?v=NWm38NbYiUw&t=1048s)이 교차한다.|한 플레이어가 하던 일을 동시에 할 수 있다. 편집된 시점 사이의 정확한 동시성은 불명이다.|
|증폭 · 표현|[관찰] [트럼펫 연주](https://www.youtube.com/watch?v=TmrG56BQfaY&t=250s), [짐칸 실로폰](https://www.youtube.com/watch?v=TmrG56BQfaY&t=3630s), [동료의 TV 거절](https://www.youtube.com/watch?v=5Ryfjf2VcaM&t=29s).|승리 효율은 낮아도 동료를 웃기거나 화나게 한다. 자신의 파티에서 재현할 장면이 생긴다.|
|마찰 · 반복|[관찰] [가방 15칸 중 사체 12칸](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=3135s), 이후 [빈 가방](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=3195s), [다시 15칸](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=3225s).|가치 판단이 끝난 뒤에도 하역·재수납이 반복된다. 플레이어가 동작을 숙달할수록 노동으로 남을 수 있다.|

[해석] **가장 재미있는 순간**은 앞에서 구한 동료가 자신을 구할 때다. **가장 긴장되는 순간**은 갈림길과 고갈, 접근한 적이 겹칠 때다. **가장 지루할 수 있는 순간**은 기다리는 동승자와 반복 운반에 남은 선택이 없을 때다. 이는 분석자의 우선순위다. [친구와 함께 값비싼 물건을 모은 경험](https://www.tikwm.com/video/7718042241373097237.html)처럼 같은 반복이 놀이가 될 수도 있다.

[확인] 첫 실패에도 [레벨과 스탬프](data/play_log.csv "P129")가 올랐다. [해석] 다시 들어오는 실마리는 다음에는 감속 전에 대응할 수 있다는 학습과 숫자로 줄어드는 해금 격차다. 세션 안에서 가치를 바꾸는 선택이 핵심이고, 직업과 치장은 그 선택을 되풀이할 이유를 넓힌다.

<!-- page 011 -->

<a id="c03"></a>

### CHAPTER 04. 전체 게임 진행과 다섯 결말

#### 출발·반복·분기·결산을 한눈에 보기

![로비부터 다섯 성공 경로와 전멸 후 재도전까지](figures/progression.svg)

[확인] 파티에서 고르는 모드는 일반과 북극이다. [관찰] 일반은 본선과 여러 목적지로 갈라진다. 위의 다섯 끝점에는 모두 [성공 결과 화면](data/run_results.csv)이 있다. MI는 각 결과의 표시 거리다. 북극은 입구부터 별도로 선택한다. 다른 네 길이 같은 지점에서 동시에 열린다는 뜻은 아니다.

[해석] **출발 준비는 어디까지 할지 고를 수 있다.** B는 기름통과 총좌를 건너뛰었고 C는 주유 전에도 움직였다. 주행과 정차, 장비·보급은 추격전이나 최종 시설 진입 전까지 여러 번 반복된다. 파란색·초록색은 진행과 귀환, 주황색은 다운과 전멸 흐름이다.

[확인] [편성](data/play_log.csv "P21") · [급유 뒤 안내](data/play_log.csv "Q63") · [첫 주유 전](data/play_log.csv "Q194") · [전멸](data/play_log.csv "Q270") · [로비 복귀](data/play_log.csv "Q273")　[관찰] [다운](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1855s) → [구조](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1885s) · [시즌 결산](https://www.youtube.com/watch?v=m0ImEoWfzhE&t=2336s) · [본선 복귀](https://www.youtube.com/watch?v=TmrG56BQfaY&t=4966s)

<!-- page 016 -->

#### 첫 출발부터 끝까지, 무엇을 들고 통과하는가

[관찰] K는 75 MIN·51.0 MI 본선 결산을 담은 협동 영상이다. 아래 시각은 마을·사건의 장 표지와 실제 HUD를 함께 썼다. **각 구간의 전투·구조·거래가 모두 필수라는 뜻은 아니다.** 비용과 위험은 해당 장면에 근거한 [해석]이다.

|진입 → 이탈 기준|플레이어 행동 · 필요한 자원|받는 것과 남는 위험|
|---|---|---|
|로비 → 출발 확정|[확인] 빈 차 앞에서 모드·인원·친구 범위를 정하고 PLAY. [카운트다운](data/play_log.csv "P24") 뒤 트럭 로딩.|[관찰] [공개 편성 화면](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-north-pole-ending-shot-01-28617333-wm-tr.jpg). 인원과 계정 준비 상태가 이후 역할을 정한다.|
|주택 → 첫 주행|[확인] 이미 세워진 차에 짐을 올린다. 가방 5칸·$50, 추락지 폐품과 탄약, 작업대 선택. [P39\~111](data/play_log.csv "P39")|[관찰] [59 MPH](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=225s) 트럭. 급히 떠나면 탱크와 무장에 공백이 생긴다.|
|농가 → Elder Creek|[Earl 무전](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=405s), 정차·급유·헛간 전투. [동승](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=675s) 확인.|주행 지원자. [매각](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=735s)으로 현금 확보, [첫 총포상](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=795s)에서 현금 경쟁.|
|터널 → Timber Ridge|[터널](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=975s) 뒤 수색·[Ironback](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1125s)·모텔 열쇠. [Vance 합류](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1395s).|추가 인력·폐품. [출구 701 FT와 저연료 16](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1305s)이 동시 노출된다.|
|두 번째 마을 → 평야|[안전지대](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1545s)에서 상점 보급. [폐쇄교 표지](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1725s) 뒤 감염된 주유소와 [장신 적](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2025s).|급유와 전리품. [빈 총좌](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2145s)로 열차에 접근할 위험.|
|철로 → 세 번째 마을|[병행 열차](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2175s) 대응, [광산 다이너마이트](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2535s)와 엄호. [교역 거리](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2625s)로 복귀.|Dusty와 새 부품 접근. [방어 40%](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2775s)가 된 대신 현금 $85가 남는다.|
|사막 → 마지막 마을|[Patient Zero](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2985s), Rachel에서 거래·정보 수집. [Pike와 무리](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=3405s), [모래벌레](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=3495s).|[네 이름표](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=3555s)와 92 MPH. 닿기 전에 보급을 택할지 결정한다.|
|Last Chance → 기지|[마지막 상점](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=3645s)에서 휴대탄·의료품·총좌 점검. [추격전](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4005s)을 거쳐 [기지 표식](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4125s).|차 안에서 쓸 수 있는 화력과 하차 뒤 쓸 탄을 따로 마련해야 한다.|

[추정] [일반 경로 공략](https://9to5gaming.com/road-to-area-51-beginners-guide/)은 준비와 역할 분배의 참고다. 화면과 일치하지 않는 총연료 요구량, 각 마을의 확정 마일, 경로별 직업 제한은 단정하지 않았다.

<!-- page 017 -->

#### 승리 조건이 운전에서 보행으로 바뀐다

[관찰] 마지막 마을 뒤에는 강하게 키운 트럭의 화력을 쓰는 구간이 먼저 나온다. 기지 안에서는 같은 팀이 걸어 다니며 장치와 보스를 처리한다. 두세 영상의 유사한 화면을 묶되 시간을 이어 붙이지 않았다.

|전환|실제 장면|무엇을 시험하는가 [해석]|
|---|---|---|
|차량 추격|[66:45](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4005s)부터 [67:45](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4065s)까지 3개 표본에 총좌 ∞, 탄도와 추격 차량이 보인다. [다른 방송](https://www.youtube.com/watch?v=TmrG56BQfaY&t=4470s)도 차 위에서 쏜다.|오래 준비한 발사 장치를 쓰게 한다. 일부 구간의 무한대 기호를 모든 총좌에 적용할 수는 없다.|
|기지 지상|[릴레이 2개 남음](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4155s)·번개 3칸. [송전탑의 붉은 바](https://www.youtube.com/watch?v=TmrG56BQfaY&t=4530s), [모두 해제된 뒤 지면 개방](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=4052s).|승객이 내려 서로 다른 지점을 볼 이유가 생긴다. 차량 이동 보상에서 공간 점유로 바뀐다.|
|지하 진입|[승강기](https://www.youtube.com/watch?v=TmrG56BQfaY&t=4590s) → [장비 상자·소총탄 +43·+31](https://www.youtube.com/watch?v=TmrG56BQfaY&t=4650s). [해킹 28%](https://www.youtube.com/watch?v=k5IcI-ZRglQ&t=2034s)와 [88%·탄창 0](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4245s).|구간 안의 보급으로 준비 격차를 줄이되 장전과 방어를 겹치게 한다. 실제 제한 시간은 미확인이다.|
|붉은 바|[Overseer 약 8할](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4305s), [LMG 21/0](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4365s), [소총탄 보급](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4395s). [솔로](https://www.youtube.com/watch?v=envX6I81sRc&t=1066s)는 체력이 거의 없고 배트를 들었다.|시야와 탄약이 모자랄 때 보급품을 향해 움직일지 결정한다.|
|전환과 재개|[HUD 소멸](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4425s) 후 [보라색 막대·침수 발판](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4455s). [다른 표본](https://www.youtube.com/watch?v=envX6I81sRc&t=1126s)도 수면과 발판이 보인다.|끝을 기대한 순간에 공간을 바꿔 다시 주의를 요구한다. 보라색 값의 정확한 속성은 미확인이다.|
|탈출·귀환|[일행과 배지](https://www.youtube.com/watch?v=TmrG56BQfaY&t=4890s) → [80분·+202](https://www.youtube.com/watch?v=TmrG56BQfaY&t=4955s) → [로비](https://www.youtube.com/watch?v=TmrG56BQfaY&t=4966s). [K는 75분·+223](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4525s).|다음 직업·도감과 다른 길이 새 목표가 된다. 표시된 0:39를 의무 대기 시간으로 볼 수 없다.|

[관찰] [노란 단말기](https://www.youtube.com/watch?v=08ODhVdPf-o&t=1397s)에 3486을 입력하라는 표시가 있다. 다른 판에서도 통하는 번호인지는 [미확인]이다. [추정] [지하 공략](https://roadtoarea51.org/guides/ending/)의 S-4 방어·장치 순서는 보조 자료다. [미확인] 방어 시간, 필요한 연료 최소치, 모든 실패 장소별 재개 규칙은 연속 무편집 기록이나 개발자 기준이 필요하다.

<!-- page 018 -->

#### 다른 길에서는 성공의 마지막 동작도 바뀐다

[확인] [플랫폼 배지](https://badges.roblox.com/v1/universes/10776816185/badges?limit=100&sortOrder=Asc)에 다른 결말의 단서가 있다. [관찰] 아래는 결산까지 확인한 장면이다. 직업 조건과 갈림길 위치는 [결말 공략](https://cixgaming.com/articles/road-to-area-51-endings/) 및 [별도 경로 설명](https://roadtoarea51.net/endings/)을 대조한 [추정]으로 남긴다.

|경로 · 입구 [추정]|판독된 진행과 위험 [관찰]|결산 [관찰]|
|---|---|---|
|도심 · 중반 폐쇄교|[교외](https://www.youtube.com/watch?v=Yq6BoHsDaVA&t=602s) → [102 MPH와 Harvester](https://www.youtube.com/watch?v=Yq6BoHsDaVA&t=662s) → [Mothman](https://www.youtube.com/watch?v=Yq6BoHsDaVA&t=772s) → [보급과 모선](https://www.youtube.com/watch?v=Yq6BoHsDaVA&t=883s) → [녹색 빔](https://www.youtube.com/watch?v=Yq6BoHsDaVA&t=1043s). 무전 Dusty는 최종 명단에 없다.|[Mothership](https://www.youtube.com/watch?v=Yq6BoHsDaVA&t=1098s) 14분·27.7 MI. Ruth 한 칸, +243·812 XP.|
|달 · 후반 발사대, Rocket Scientist 관여설|[로켓](https://www.youtube.com/watch?v=PU0n4OEDFIk&t=2s)에서 시작한 편집본이다. [달의 네 표식](https://www.youtube.com/watch?v=PU0n4OEDFIk&t=2215s)과 [보스전](https://www.youtube.com/watch?v=PU0n4OEDFIk&t=2350s)이 이어진다. 장치와 전투 기둥은 구분한다.|[Grey Matter](https://www.youtube.com/watch?v=PU0n4OEDFIk&t=2430s) 71분·39.3 MI, 네 칸·+314. XP 가림.|
|산 · 왼쪽 용암길, Grey 요구설|[FACE SCAN](https://www.youtube.com/watch?v=oKReATQrUbs&t=20s) → [회색 외계 머리 동료](https://www.youtube.com/watch?v=oKReATQrUbs&t=35s) → [차단문 개방](https://www.youtube.com/watch?v=oKReATQrUbs&t=40s). [Siphon](https://www.youtube.com/watch?v=oKReATQrUbs&t=260s), [All Hands](https://www.youtube.com/watch?v=oKReATQrUbs&t=880s), [터널](https://www.youtube.com/watch?v=oKReATQrUbs&t=970s)을 통과한다.|[The Mountain](https://www.youtube.com/watch?v=oKReATQrUbs&t=1090s) 42분·48.9 MI. Dusty 한 칸, +421·1,490 XP.|
|북극 · 로비 선택 [확인]|[순록 2/4](https://www.youtube.com/watch?v=m0ImEoWfzhE&t=233s), [설원 열차](https://www.youtube.com/watch?v=m0ImEoWfzhE&t=1636s), [Mecha Santa](https://www.youtube.com/watch?v=m0ImEoWfzhE&t=2074s), [철창과 산타](https://www.youtube.com/watch?v=m0ImEoWfzhE&t=2214s), [설상차](https://www.youtube.com/watch?v=m0ImEoWfzhE&t=2244s) → [눈사태](https://www.youtube.com/watch?v=m0ImEoWfzhE&t=2274s) → [썰매](https://www.youtube.com/watch?v=m0ImEoWfzhE&t=2309s).|[The North Pole](https://www.youtube.com/watch?v=m0ImEoWfzhE&t=2336s) 38분·51 MI. 네 칸, +440·1,688 XP.|

> **핵심 인사이트 · 결산 거리는 지도 위의 갈림길 좌표가 아니다.** [해석] 도심과 산은 한 명만 체크돼도 성공 화면이 보인다. 인원·구조 수·성공 거리를 서로 독립된 변수로 관리해야 한다.

[관찰] [77 MPH](https://www.youtube.com/watch?v=R1NAc-3X064&t=728s)로 접근한 교량에서 [추락](https://www.youtube.com/watch?v=R1NAc-3X064&t=743s) 뒤 [TOP SPEED 77·NEEDS 90](https://www.youtube.com/watch?v=R1NAc-3X064&t=753s)과 운전석이 다시 보였다. 현금 $855와 폐품 51이 전후 같다. [미확인] 편집·재입장 가능성이 있어 ‘Crash’를 여섯 번째 결말로 세지 않았다. [산 공략](https://nerdschalk.com/road-to-area-51-mountain-ending/)과 [북극 공략](https://nerdschalk.com/mecha-santa-home-for-christmas-ending/)의 특수 도전도 일반 완주와 분리한다.

<!-- page 019 -->

<a id="c05"></a>

### CHAPTER 05. 네 가지 게임 루프와 행동 시간

#### 한 칸을 비우는 순간부터 다음 판의 직업까지

![같은 물건이 수초 단위 행동부터 다음 판까지 이어지는 네 종류의 루프](figures/loops.svg)

|루프|목표·비용·위험|보상과 다음 행동을 만드는 피드백|
|---|---|---|
|미세 행동|[확인] 물건을 조준하고 칸·손·탄약 중 어디에 넣을지 고른다. 손이 바쁘면 공격과 운전이 늦어진다.|[가방 가격](data/play_log.csv "Q43")과 [탄약 증가](data/play_log.csv "Q46")가 서로 다른 경로를 가르친다. 다음 물건의 비교 기준이 생긴다.|
|구간 반복|[관찰] 길을 선택하고 내릴 곳을 찾는다. 안전한 귀환에 필요한 탄과 연료를 수색 중에 쓴다.|[거점 매각](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1575s)과 [동료의 강화](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2745s)를 거쳐 다음 구간의 허용 속도와 전투 선택이 달라진다.|
|한 판|[확인] 출발부터 전멸 또는 [관찰] 성공까지. 거리가 늘수록 모은 장비와 시간이 걸린다.|[짧은 실패](data/play_log.csv "P129")와 [긴 성공](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4525s)에 모두 스탬프와 XP가 보인다. 다시 준비할 기준이 숫자로 남는다.|
|여러 판|[해석] 직업·동료 도감·다른 경로 중 다음 목표를 고른다. 남은 재화를 한 곳에 쓰면 다른 해금은 미뤄진다.|[부족분 32](data/play_log.csv "Q4")와 [구조 도감 1/8](data/play_log.csv "Q8")이 같은 판을 돈과 인물 두 방향에서 기억하게 한다.|

[해석] 연결점은 세 곳이다. **물건의 용도**가 정차 손익을 바꾸고, **정차 결과**가 다음 교전과 성공 가능성을 바꾸며, **결산 잔액**이 새 출발의 장비를 바꾼다. 가장 약한 연결은 실패 원인에서 다음 출발 전략으로 넘어갈 때다. 결과표만으로는 어느 하차가 무리였는지 알기 어렵다.

<!-- page 020 -->

#### 얼마나 자주 다시 결정하는가

|반복 단위|기준을 고정해 계산한 값|쓰임과 한계|
|---|---|---|
|수거·판매|[확인] P76→78→80 획득 간격 7.5초와 7.4초, 평균 7.45초. [관찰] [악기 발견](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=624s)부터 [잔액 확인](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=635s)까지 11초.|같은 마당의 2개 간격과 한 거래다. 조준·입력·이동·기록을 포함한다. 일반 획득 동작 재사용 시간은 미확인이다.|
|주 행동의 복귀|[추정] K에서 연속된 파밍 시점은 25묶음, 시작 간격 24개 평균 181초·중앙 150초. 전투는 15묶음, 14개 평균 287초·중앙 180초.|30초 사이의 짧은 행동을 빠뜨릴 수 있다. ‘다시 파밍이 주 행동으로 보일 때’까지의 값이다.|
|거점 사이|[관찰] K의 마을 장 시작 다섯 개 사이 **14:07·17:56·10:09·6:57**, 평균 12:17. 첫 마을\~마지막 마을은 총 49:09.|마을 안 거래와 샛길을 포함한다. 마을 밖에서 운전하는 시간만 재려면 출구별 추가 기록이 필요하다.|
|본선 한 판|[관찰] 별개 성공 화면 여섯 건의 표시 시간 합 432분, **평균 72분·중앙 74분**. 최단과 최장 차이 69분.|버전·인원·숙련이 다르며, 성공자가 영상을 올린 편향이 있다. 로비 대기와 실패를 빼고 비교했다.|
|해금까지|[확인] 같은 계정의 3회 로비 잔액 증가는 5·11·10. 출석과 배지 청구·구매 없이 138에서 164로 늘었다.|[미확인] 직업 구매까지 평균 몇 판인지는 완주 여부와 누적 미션에 따라 달라진다. 반복 관찰한 계정은 하나다.|

##### 15분 구간만 보면 무엇이 달라지는가

[관찰] K의 첫 두 마을 사이 28개 정시 표본에서 운전 11·탐색 10·주 행동 전투 0이다. 이때도 [Ironback 체력 바](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1125s)가 보인다. 생명 막대가 보인 순간의 주 행동은 운전이다. 중간 30초의 운전·사격 여부는 판정하지 않았다. 두 번째\~세 번째 마을에서는 36개 중 파밍 14·전투 7·운전 2다. [동료가 운전석](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1725s)에 있다.

[해석] **팀이 적과 싸우는 시간과 개인이 총을 쏘는 시간을 별도 측정해야 한다.** 둘을 한 값으로 합치면 차량 전투의 기여가 축소되거나 운전자의 실제 부담이 사라진다.

[간격 목록](data/route_intervals.csv) · [일곱 구간별 행동](data/route_phases.csv) · [결산 자료](data/run_results.csv). 표본 묶음은 같은 주 행동이 이웃한 시점에 연달아 보이면 첫 칸만 남겼다.

<!-- page 021 -->

#### 운전자에게 긴 길, 동승자에게 긴 대기인가

![주행·동승·탐색·파밍·전투·정비·거래가 차지한 비율과 편집 효과](figures/activity.svg)

|[관찰] 주 행동|Z 솔로 74점|K 협동 151점|Y10 방송 80점|T 편집 40점|
|---|---:|---:|---:|---:|
|운전 / 동승|22 / 0|23 / 12|4 / 16|9 / 0|
|탐색 / 파밍|10 / 17|31 / 36|13 / 14|5 / 1|
|전투 / 정비|7 / 11|24 / 5|15 / 5|16 / 5|
|거래 / 대기|3 / 0|10 / 2|4 / 0|0 / 0|
|구조 / 연출 / 기타|1 / 3 / 0|1 / 5 / 2|2 / 2 / 5|0 / 4 / 0|

[추정] Z의 주행은 **29.7%**, K의 파밍은 **23.8%**, Y10의 동승은 **20.0%**다. 탐색과 파밍을 묶으면 각각 36.5%, 44.4%, 33.8%다. 동승자는 관찰·채팅·조준을 할 수 있어 동승을 모두 대기로 처리하지 않았다.

[관찰] [Z 0:30\~73:31](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=30s)은 약 60초, [K 0:15\~75:15](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=15s)는 30초, [Y10 2:30\~81:30](https://www.youtube.com/watch?v=TmrG56BQfaY&t=150s)은 60초, [T 0:15\~19:46](https://www.youtube.com/watch?v=envX6I81sRc&t=15s)은 약 30초 간격이다. Y10은 방송 앞뒤를 빼고, T는 강하게 압축한 편집 사례로 분리했다. [행동별 원율과 격점 비교](data/time_shares.csv)

[해석] 시간 비중은 **같은 간격으로 살펴본 화면의 주 행동이 차지한 비율**로 추산한다. 정차만 보고 수색 시간을 추정하지 않았다. 전투·거래·정비·수집 등 명시적 행동이 먼저이며, 행동 목적이 불분명한 이동은 탐색이나 동승으로 분류했다. 시점 간 독립성을 가정한 신뢰구간은 제시하지 않는다.

<!-- page 022 -->

#### 역할이 바뀌면 같은 길에서도 다른 게임을 한다

![협동 장편 K의 30초 표본 151개를 재생 시각 순으로 배열](figures/strip.svg)

[관찰] [14:45](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=885s)에 총좌 옆 동료가 있는 트럭을 몰던 관찰자는 [28:45](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1725s)에 동료가 운전하는 차의 적재함에 서 있다. [35:45](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2145s) 지붕 총좌 탄이 떨어지고, [36:15](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2175s)에는 저격총으로 열차를 마주한다. 파란 칸이 줄었다고 차가 멈춰 있는 것은 아니다.

|시점 선택을 바꾼 검사|한 칸씩 건너뛴 A열|그 사이 B열|판정 [해석]|
|---|---|---|---|
|K의 최다 행동|탐색 19/76, 파밍 15/76|파밍 21/75, 탐색 12/75|세부 1위는 뒤집힌다. 둘의 합은 각 44.7%, 44.0%다.|
|Z의 최다 행동|운전 13/37|운전·정비 각 9/37|솔로에서도 정비가 길게 잡힐 수 있다.|
|Y10의 최다 행동|동승·파밍 각 8/40|동승·전투 각 8/40|4인 동승 시간이 길어도 어떤 일을 맡겼는지 본다.|
|T의 전투|6/20|10/20|컷 선택과 시점에 민감하다. 다른 세 편과 합산하지 않는다.|

> **핵심 인사이트 · 장편 세 편 모두 탐색과 수집을 합치면 세 번에 한 번 이상 보였다.** [해석] 한 행동만 따지면 운전·파밍·동승 중 어느 것이 가장 잦은지는 역할마다 달랐다. [미확인] 같은 판을 네 관점에서 녹화한 자료가 있어야 운전 중 동시 교전이나 역할별 공백을 직접 계산할 수 있다. [원시 345개 정시 표본과 보강 관찰](data/video_timeline.csv)

<!-- page 023 -->

<a id="c06"></a>

### CHAPTER 06. 차량과 운전

#### 짐칸은 보급소이자 전장이다

![트럭을 위에서 내려다본 기능 배치와 자원 의존 관계](figures/truck.svg)

[확인] 첫 차량은 출발 주택 앞에 있다. 열쇠를 찾아 조립해야 움직일 수 있다는 증거는 없었다. 적재함에 뛰어오른 뒤 사다리·벤치·주입구·작업대·운전석으로 이어진다. 직접 확인한 것은 [짐칸](data/play_log.csv "P53"), [벤치](data/play_log.csv "P108"), [운전석](data/play_log.csv "P110"), [사다리](data/play_log.csv "Q187")다.

[관찰] [한 명이 운전](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1725s)할 때 다른 사람은 위에 설 수 있다. [사체가 쌓인 차](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1965s)와 [지붕 총좌](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2595s), [무장 트레일러](https://www.youtube.com/watch?v=k5IcI-ZRglQ&t=2224s)가 보인다. [트럭당 최대 4명](https://www.roblox.com/games/115862955981341/Road-to-Area-51)은 사람 수를 뜻한다. 구조 동료와 화물, 기능별 좌석의 정확한 상한은 [미확인]이다.

[해석] 같은 공간에서 탄을 채우고 적을 쏘고 동료를 치료한다. 수납과 사격이 서로 보이는 만큼 협동의 기회와 실수도 늘어난다. [미확인] 도식은 기능 관계를 보이도록 배치했다. 실제 부품 좌표, 용접 방식, 하중과 충돌체를 재현하지 않았다. [차량·부품 261행](data/vehicles_parts.csv)

<!-- page 024 -->

#### 표시 최고속도가 같아도 운영은 달라진다

[관찰] 12월 20\~26일 공개된 차고 화면에서 읽은 상대 보정치다. **스탬프·눈송이·Robux를 한 가격 순위로 섞지 않는다.** 선택한 모델의 SPECS와 보유·시승·묶음 항목을 분리했다. [차량 기사](https://nerdschalk.com/road-to-area-51-vehicles-guide/) · [별도 차고 기사](https://nerdschalk.com/road-to-area-51-snow-crawler/)

|차량 · 화면|표시 비용|최고속|가속|연비|특징과 선택 [해석]|
|---|---:|---:|---:|---:|---|
|[Skoolie](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-all-vehicles-shot-02-ed66ac3d-wm-tr.jpg)|200 스탬프|−5%|−5%|+28%|주유 부담을 낮추고 속도를 양보한다.|
|[Dune Runner](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-all-vehicles-shot-03-9fed3c7f-wm-tr.jpg)|500 스탬프|+16%|+22%|−23%|정차 후 속도 회복과 다음 급유가 경쟁한다.|
|[Toy Truck](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-toy-truck-and-frostline-51-404-474-48575f823.jpg)|1,000 스탬프|+6%|+15%|+9%|가속에 무게를 둔 균형형이다.|
|[Candy Cruiser](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-snow-crawler-vehicles-shot-05-a5511d4f-wm-tr.jpg)|2,000 스탬프|+12%|+2%|+5%|긴 직선에서의 이점이 상대적으로 크다.|
|[Top Dog](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-all-vehicles-shot-04-e34ab604-wm-trf.jpg)|2,500 스탬프|+10%|+12%|+25%|핫도그 외관과 연비가 함께 팔린다.|
|[Night Runner](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-snow-crawler-vehicles-shot-03-c52dc183-wm-tr.jpg)|3,000 스탬프|−5%|−15%|−20%|충돌 감속 −50%, [피격 −25%](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-snow-crawler-vehicles-shot-10-a9871ce7-wm-tr.jpg) 문구.|
|[High Command](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-snow-crawler-vehicles-shot-04-57718c11-wm-bl.jpg)|3,500 스탬프|+14%|+18%|+11%|세 보정이 모두 양수인 고가 선택지다.|
|[Snow Crawler](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-snow-crawler-vehicles-shot-02-74b6e530-wm-tr.jpg)|10,000 눈송이|+6%|+20%|+14%|좀비를 차로 치면 +$5, [경적 동결](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-snow-crawler-vehicles-shot-01-a04e689d-wm-tr.jpg) 문구가 있다.|
|[Yeti Truck](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-all-vehicles-shot-05-601dccbc-wm-trf.jpg)|R$1,299 묶음¹|+16%|+22%|+14%|Dune Runner와 앞 두 값은 같고 연비는 37%p 높다.|

[확인] ¹ [12월 30일 로비](data/play_log.csv "Q273")에 나온 묶음 가격이다. [미확인] 차 한 대만의 가격과 같은 거리의 실제 연료 절약률. **Frostline 51**은 [개별 기사](https://nerdschalk.com/road-to-area-51-toy-truck-and-frostline-51/)와 [비교 기사](https://nerdschalk.com/road-to-area-51-vehicles-guide/)에 +10/+8/+18, +13/+16/+27로 달라 평균내지 않았다.

[관찰] [EQUIP·CUSTOMIZE](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-all-vehicles-shot-01-518935fb-wm-trf.jpg)와 [시승](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-snow-crawler-vehicles-shot-06-28c9b2b2-wm-tr.jpg)이 있고, [Top Dog 장착](https://www.youtube.com/watch?v=Yq6BoHsDaVA&t=110s) 뒤 [같은 외관 주행](https://www.youtube.com/watch?v=Yq6BoHsDaVA&t=587s)이 보인다. [추정] [파티장 차량 사용설](https://9to5gaming.com/road-to-area-51-beginners-guide/)이 맞다면 차량 혜택이 일행으로 퍼진다. [미확인] 소유권 이전·여정 중 교체·호스트 이탈 시 승계는 서로 다른 차를 가진 두 계정의 대조가 필요하다.

<!-- page 025 -->

#### 빈 탱크에서 움직였다. 얼마나 갈 수 있을까

![Q194 · 북극 C에서 첫 주유 전 OUT OF GAS와 00 MPH가 함께 보인다.](figures/Q194.jpg) ![Q196 · W를 두 차례 입력한 뒤 12 MPH다. 집의 상대 위치도 변했다.](figures/Q196.jpg)

|검사|입력과 판독 [확인]|판단 가능한 범위|
|---|---|---|
|소진 뒤 정지|일반 B Q101 00 MPH → W 5.321초 → Q102 13 MPH. 두 장의 간격은 11.1초다.|탄력으로 굴러가던 상황과 구분했다. 주유 없이 저속으로 다시 움직였다.|
|급유 전 출발|북극 C Q194 00 → W 1.21초 뒤 06 → W 3.58초 추가 뒤 12 MPH. Q197에 무입력으로 다시 정지했다.|첫 주유를 완료하기 전에도 위치가 바뀐다. 속도 상한과 지속 가능 거리는 모른다.|
|정지 뒤 S|Q198\~199 무연료에서 S 4.559초와 2.245초. Q233 연료 33%에서도 S 3.276초. 00 MPH, 가로등 위치 동일.|해당 조건에서는 후진이 보이지 않았다. 후진이 모든 입력·지형에서 불가능하다고 할 수 없다.|
|연료 표시|Q204와 Q230은 223.1초 간격으로 33%. 달리면서 Q238 LOW FUEL 19 → Q241 FUEL LOW 2 → Q243 1이 됐다.|정차 중 미세 소모, 시간과 이동 거리 중 어느 쪽을 쓰는지, 탱크별 소모식은 미확인이다.|

> **핵심 인사이트 · [해석] 기름을 아끼는 이유는 적과 나란히 달리는 시간을 줄이기 위해서이기도 하다.** C에서 무연료 14 MPH로 큰 적과 작은 적을 동시에 만났다. ‘무조건 정지’로 설계 의도를 설명하면 이 압박을 놓친다.

[미확인] 같은 차·장비·적재물로 무풍 평지의 같은 거리를 속도별로 반복하고 주유 전후 소수점 계기와 정지시간을 재야 연비 공식을 비교할 수 있다. [입력과 시각 원표](data/play_log.csv) · [C의 복합 위기](data/play_log.csv "Q262")

<!-- page 026 -->

#### 속도계와 진출로 표지를 함께 읽기

![Q87 · 일반 B의 오른쪽 진출로. EXITING 491 FT와 OUT OF GAS가 겹친다.](figures/Q87.jpg) ![Q257 · 북극 C에서 TURN OFF NOW가 떠도 트럭은 오른쪽 본선에 있다.](figures/Q257.jpg)

[확인] B에서 V로 시점을 바꾸고 L로 전조등, O로 와이퍼를 켜고 껐다. A의 W 뒤 69 MPH, Shift+W 5.2초 뒤 83 MPH, S 약 1.8초 뒤 23 MPH가 보였다. 사이에 관찰 공백이 있어 차이를 입력 초로 나눈 가속·제동률은 제시하지 않는다. [P114\~118](data/play_log.csv "P114")

|비교|입력·지형·화면|결론과 한계|
|---|---|---|
|맞는 차선|[확인] B는 오른쪽에서 EXITING 491→37 FT, 44.5초 차. 이후 W로 오른쪽 지선 13 MPH.|그 진입은 추가 조향 없이 가능했다. 차로 자동 고정과 조향 보조는 분리되지 않았다.|
|반대 차선|[확인] C는 왼쪽 A EXIT LANE 457→110 FT가 9.5초. 72 FT에서 정지 후 54 FT, TURN OFF NOW, 본선으로 이어졌다.|A 또는 왼쪽 방향키와 W를 번갈아 입력했다. 동시 입력 가능 장비로 진입 시점과 주행 속도를 맞춰야 회전 반경·조향 실패를 판정할 수 있다.|
|고속과 경사|[관찰] [내리막 59](https://static.allthings.how/wp-content/uploads/2026/12/road-to-area-51-starter-guide-494518507-3.webp), [오르막 20](https://static.allthings.how/wp-content/uploads/2026/12/road-to-area-51-classes-guide-2122441512-27.webp), [도심 102](https://www.youtube.com/watch?v=Yq6BoHsDaVA&t=662s), [설원 분사 129 MPH](https://www.youtube.com/watch?v=m0ImEoWfzhE&t=1641s).|공통 최고속도는 미확인이다. 경사·적재물·마찰·분사 효과가 섞여 눈길이 더 빠르다는 결론도 낼 수 없다.|

[해석] 조향의 재미는 가속 곡선을 외우는 것보다 **남은 진출 거리 안에서 팀의 다음 목표를 고르는 순간**에 크다. [좌측 787 FT](https://static.allthings.how/wp-content/uploads/2026/12/road-to-area-51-starter-guide-494518507-4.webp)와 [우측 581 FT](https://static.allthings.how/wp-content/uploads/2026/12/road-to-area-51-selling-and-buying-items-9538220886-18.webp)에서 선행 입력 안내를 볼 수 있다. 남은 FT만큼 중요한 정보가 현재 차로가 맞는지 여부다.

<!-- page 027 -->

#### 폐품 20개로 고를 수 있는 두 가지 생존 방식

![Q108 · Bed Gun의 노란 설치 위치와 부족량 20. 앉아서 사격하는 무장이다.](figures/Q108.jpg) ![Q109 · Front Armor도 20이다. 앞에 달려 잔해와 적을 밀어내는 설명이 보인다.](figures/Q109.jpg)

[확인] B의 작업대에서 **17개 행을 순서대로** 열었다. A에서는 폐품 20을 얻은 상태에서 두 항목 모두 제작 가능했고, 총좌를 선택하니 0이 됐다. 총좌를 만든 뒤 Roof Gun에 45가 보였다. [P84](data/play_log.csv "P84") · [P105\~107](data/play_log.csv "P105") · [Q108\~124 화면](data/images.csv)

|분기|초기 메뉴 또는 선행|다음 선택과 잠금|
|---|---|---|
|직접 사격|Bed Gun 20|[Roof Gun 45](https://www.youtube.com/watch?v=TmrG56BQfaY&t=1741s). 둘을 준비하는 데 65. [관찰] [지붕 탄 고갈](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2145s)이 생긴다.|
|앞쪽 방어|Front Armor 20|Steel Ram은 로드킬당 폐품 2 문구. [별도 화면 55](https://www.youtube.com/watch?v=-plOgOd7hcw&t=670s). Grinder는 로드킬로 연료를 얻는 설명.|
|연료·속도|[Spare Drums 25](https://www.youtube.com/watch?v=TmrG56BQfaY&t=1728s), Blower 35|Jerry Cans에는 드럼 필요. 두 탱크 항목 모두 +25% 표시. Blower +8 MPH, Boost Tanks +6 MPH. 중첩식 미확인.|
|공간 확장|Tow Trailer 40|Trailer Gun은 후방 사격용이다. [공개 작업대](https://static.allthings.how/wp-content/uploads/2026/12/road-to-area-51-starter-guide-494518507-25.webp)에서 견인 선행을 대조했다.|
|자동 화력|Auto Gun·Twin Auto Guns|한 문과 두 문이 스스로 쏜다는 안내다. 추적 우선순위와 탄 소비는 미확인.|
|차체와 후방|Side Plating·Spike Rails|승무원 피해 25% 경감, 오르는 적에 대한 가시 피드백을 구분한다.|
|야간·추격|Floodlights·Flamers|어두운 곳의 적 식별, 뒤쫓는 적 공격. 단계별 수치와 범위는 미확인.|

[해석] 첫 5종은 폐품 예산, 다음 2종은 선행 부품, 나머지 10종은 초기 NEXT TOWN 표시가 선택을 제한했다. [미확인] 각 마을의 해금 순서와 실제 보정 합산. [VP212\~228 부품 및 VP229 총좌 탄약](data/vehicles_parts.csv)

<!-- page 028 -->

#### 차량이 고립되거나 물건이 뒤엉킬 때

|상대|실제 단서|플레이 영향과 확인할 점|
|---|---|---|
|사람|[관찰] [램프와 피아노](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=435s), [치료 대상 Vance](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2385s), [미니건과 금시계](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=3975s)가 하나의 적재함에 나온다.|[해석] 이동 중에도 놀고 정리하고 구조한다. 조준이 틀리면 다른 사람·물체를 선택할 수 있다.|
|물건|[관찰] [짐칸 위로 사체를 들면 Z WELD](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2448s), [TV·랜턴을 묶은 외형](https://www.youtube.com/watch?v=TmrG56BQfaY&t=510s), [앞유리 쪽 소파](https://www.youtube.com/watch?v=F-sbpIup6S4&t=398s).|[관찰] 수동 용접 명령이 있다. [미확인] 자동 고정 여부, 해제 권한, 급회전 때 낙하. Z 입력 전후와 주행 후 같은 화물을 대조해야 한다.|
|적|[확인] A·C 모두 작은 적이 짐칸에 올라왔다. C는 [운전 중 적 노출](data/play_log.csv "Q262"), [하차 직후 붉은 피격 효과](data/play_log.csv "Q263") 순이다.|[미확인] 플레이어와 트럭 각각의 피해량. 운전자가 맞은 장면에서 차의 내구 감소를 추론하지 않았다.|
|지형·장애물|[관찰] [90 MPH 요구](https://www.youtube.com/watch?v=R1NAc-3X064&t=753s)와 [충돌 감속 감소](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-snow-crawler-vehicles-shot-03-c52dc183-wm-tr.jpg) 안내. [TT1 0:07](https://www.tiktok.com/@zetdongyu/video/7718042241373097237)에는 옆으로 누운 트럭이 보인다.|[미확인] 실제 반발 계수·전복 조건·플레이어 차량 여부·리셋. 끊어진 교량의 연출과 노상 충돌을 별개로 다룬다.|
|고립·분실|[확인] 무연료 저속 접근은 재현했다. [관찰] [뒤집힌 길가 차](https://static.allthings.how/wp-content/uploads/2026/12/road-to-area-51-classes-guide-2122441512-26.webp)가 보인다. [다른 폐차](https://static.allthings.how/wp-content/uploads/2026/12/road-to-area-51-classes-guide-2122441512-3.webp)에 E SEARCH가 뜬다.|[미확인] 자차 파괴·이탈 거리 제한·견인·재생성. 길가 폐차를 자차의 최종 상태로 보지 않았다.|
|수리|[추정] [일반 물가표](https://roadtoarea-51.wiki/guides/items-and-prices/)의 62→100%에 $14, [북극 기사](https://nerdschalk.com/road-to-area-51-north-pole-towns-shops/)의 손상 11%에 $5라는 PATCH 설명이 있다.|[미확인] [아이콘](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-north-pole-towns-shops-shot-03-0e329b96-wm-br.jpg)만으로 수리 대상과 파손 부위를 특정하기 어렵다. 차량과 사람의 전후 계기·잔액 동시 화면이 필요하다.|

[해석] 운전의 고점은 도약과 급격한 진출 판단이다. 차량 관리의 고점은 **새 장비가 정차 방식 자체를 바꿀 때**다. 혼자서는 총좌를 쓰기 위해 운전 자리를 비워야 하고, 함께라면 주행과 엄호가 겹친다. 운전 시간만으로 차량 시스템 전체의 기여를 재면 두 경험이 사라진다.

[관찰] 영상·기사 사진에 나온 커스터마이징은 [국기](https://www.youtube.com/watch?v=Yq6BoHsDaVA&t=441s)·[휠 발광](https://www.youtube.com/watch?v=Yq6BoHsDaVA&t=572s)·[차고 버튼](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-all-vehicles-shot-01-518935fb-wm-trf.jpg)이다. [추정] 번호판·경적·하부 조명은 [차량 안내](https://nerdschalk.com/road-to-area-51-vehicles-guide/)를 참고했다. 정확한 파츠별 비용과 보유 지속 조건은 [차량표](data/vehicles_parts.csv)에 구분했다.

<!-- page 029 -->

<a id="c07"></a>

### CHAPTER 09. 적과 전투

#### 도감 33칸과 적·NPC 104행이 다른 이유

![Q9 · 상시 4/33과 #1 Shambler의 진행. 처치 17/25, 다음 보상까지 8이 보인다.](figures/Q9.jpg) ![Q12 · #25는 미발견 상태에도 발견 비율과 보상 단계를 볼 수 있다.](figures/Q12.jpg)

|도감 [확인]|발견 표기 · 계정 진행|만남부터의 처치 문턱과 스탬프 합|
|---|---|---|
|[#1 Shambler](data/play_log.csv "Q9")|74% · 27,332,620명 · 17/25|만남·25·50·100·250·500·1천 → 10+20+40+75+125+200+300 = **770**|
|[#2 Skeeter](data/play_log.csv "Q10")|68% · 25,083,726명 · 2/10|만남·10·25·50·100·250 → 10+10+20+35+75+100 = **250**|
|[#3 Thrall](data/play_log.csv "Q11")|53% · 19,554,787명 · 1/5|만남·5·10·25·50·100 → 10+10+20+35+50+75 = **200**|
|#25 미상|40% · 14,679,173명 · 미발견|만남·3·5·10·25 → 25+35+50+75+100 = **285**|

[관찰] [12월 중순 도감](https://cixgaming.com/wp-content/uploads/2026/12/road-to-area-51-index-lamplighter-tip.webp)은 26/27, [겨울 도감](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-winter-road-bosses-shot-17-528497ba-wm-tr.jpg)은 26/33에 #42도 있다. [해석] 표기된 발견 비율은 한 판의 출현 확률로 바꿀 수 없다. 흔한 적에게도 누계 목표를 줘서 **사격 한 번을 다음 판의 진척으로 남긴다.**

[확인·관찰] [104행](data/enemies_npcs.csv) 중 12행은 직접, 25행은 공개 화면에서 이름·목표·결과 중 하나 이상을 읽었다. 나머지는 2차 자료 32, 변형 10, 가칭 5, 보류 20이다. 전투·장애물 후보 66, 구조·비전투 31, 번호만 아는 카드 7로도 나눌 수 있다. 중복 후보를 포함한다.

<!-- page 039 -->

#### 적마다 포기하게 하는 행동이 다르다

|위협|화면과 공략의 구분|플레이어에게 요구하는 대응 [해석]|
|---|---|---|
|노상·실내 근접|[확인] [Shambler](data/play_log.csv "Q9")는 머리 조준을 안내한다. [A](data/play_log.csv "P121")는 22 MPH에 붉은 방향 표시를 봤다.|가방을 더 열지, 배트를 휘둘러 공간부터 벌릴지 결정한다. 안전한 파밍 시간을 줄인다.|
|추격·탈취|[확인] [Skeeter](data/play_log.csv "Q10")는 트럭을 따라온다. [추정] [Mimic·Hoarder](https://cixgaming.com/articles/road-to-area-51-all-bosses/)는 각각 의료품 위장·총기 탈취.|주행 중에도 뒤를 살핀다. 좋은 물건을 알아보고 집는 행동 자체에 위험이 붙는다.|
|시야·사격각|[관찰] [Ironback 등판과 복부](https://cixgaming.com/wp-content/uploads/2026/12/road-to-area-51-ironback-glowing-belly.webp). [추정] Lamplighter는 불빛 밖에서 등불을 조준하고 Grinning Man은 시선을 유지한다.|운전자와 사수가 보는 방향을 나눈다. 시선 고정은 다른 목표에 대한 대응을 늦춘다.|
|탑승자 분리|[추정] [Stiltwalker](https://cixgaming.com/articles/road-to-area-51-all-bosses/)의 낚아채기, Krampus의 착지와 자루. [관찰] [격파와 업적 두 개](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-snow-crawler-vehicles-shot-07-76db6da6-wm-tr.jpg).|손실은 체력과 사격 인원에 동시에 난다. 출구까지 직진하는 비용이 커진다.|
|차선 봉쇄|[관찰] [Mothman의 붉은 선](https://cixgaming.com/wp-content/uploads/2026/12/road-to-area-51-mothman-red-lane.webp), [노면의 원](https://www.youtube.com/watch?v=envX6I81sRc&t=646s). [추정] 차량 투척·지뢰 설치.|조향이 회피기다. 적을 전부 처치할 필요가 줄어든다.|
|장치·보스|[관찰] [릴레이](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4155s), [붉은 바·공중 형태](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-north-pole-ending-shot-11-1c50a207-wm-tr.jpg)와 [노란 바·구체](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-north-pole-ending-shot-10-e0988c40-wm-trf.jpg).|처치 외에 방어 해제, 발판 이동, 탄 보충에 시간을 쓴다. 경로별로 준비할 무기가 달라진다.|

[관찰] [전면 장갑의 밀어내기](https://static.allthings.how/wp-content/uploads/2026/12/road-to-area-51-starter-guide-494518507-25.webp)와 [Night Runner의 충돌·피격 안내](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-snow-crawler-vehicles-shot-03-c52dc183-wm-tr.jpg)는 충돌을 방어 수단으로 소개한다. [미확인] 적의 탑승 경로와 조건, 어그로 우선순위, 차체와 사람에게 피해를 나누는 방식은 운전자·동승자의 거리와 선공만 바꾼 반복이 필요하다.

[미확인] DB에서 체력·속도·공격력은 각 91행, 탐지 반경은 74행이 결측이다. 나머지는 해당 없음이다. [광부 머리](https://9to5gaming.com/road-to-area-51-enemies/)와 [헬멧](https://cixgaming.com/articles/road-to-area-51-all-bosses/) 설명이 달라 같은 무기로 몸통·머리 피해를 분리하기 전까지 배율을 부여하지 않았다.

<!-- page 040 -->

#### 한 구간, 서로 다른 전투 방식

[관찰] 같은 이름과 체력 막대를 두 경로에서 짝지었다. K는 협동, T는 솔로 편집본이다. 아래 비율은 화면의 남은 막대를 읽은 근삿값이다.

|도로의 위협|K에서 한 일|T에서 한 일|
|---|---|---|
|Ironback|[63 MPH · 지붕 위 동료](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1125s) → [07 MPH](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1155s). 막대가 사라졌다.|[51 MPH · 약 60%](https://www.youtube.com/watch?v=envX6I81sRc&t=195s) → [하차 · 총 5/91 · 약 15%](https://www.youtube.com/watch?v=envX6I81sRc&t=225s).|
|Stiltwalker|[도로를 가로지른 다리](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2025s). 광선총은 2/28이다.|[BITTEN](https://www.youtube.com/watch?v=envX6I81sRc&t=316s) → [E TAP · 86 MPH](https://www.youtube.com/watch?v=envX6I81sRc&t=346s) → [보스와 의료 표식](https://www.youtube.com/watch?v=envX6I81sRc&t=406s).|
|Patient Zero|[우측 분기 91 MPH](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2955s) → [머리 위 차량](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2985s). 남은 막대 약 10%, 소총 0/38.|[D 출구 719 FT](https://www.youtube.com/watch?v=envX6I81sRc&t=526s) → [50 MPH · 약 1/3](https://www.youtube.com/watch?v=envX6I81sRc&t=556s).|
|Sand Worm|[폭발과 발사기 3/8](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=3495s). 남은 막대 약 30%.|[구호 표식 세 개 · 76 MPH](https://www.youtube.com/watch?v=envX6I81sRc&t=616s) → [붉은 원](https://www.youtube.com/watch?v=envX6I81sRc&t=646s).|

[해석] K의 동료는 차 위에서, T의 플레이어는 차 밖에서 보스를 마주했다. [미확인] 감속 의도와 그 사이의 운전·공격 주체, 막대가 사라진 이유와 각 총의 피해 기여는 화면만으로 알 수 없다.

##### 본선 최종전에서 부족해지는 것

[관찰] [K](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4155s)·[T](https://www.youtube.com/watch?v=envX6I81sRc&t=706s) 모두 RELAY DOWN 2 LEFT 뒤 [실험실](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4215s)과 보스전으로 이어진다. K는 [붉은 단계](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4395s)에서 탄을 확보하고 [침수 뒤](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4455s)에도 재보급한다. T는 [SMG](https://www.youtube.com/watch?v=envX6I81sRc&t=946s)와 [발사기](https://www.youtube.com/watch?v=envX6I81sRc&t=976s)의 탄이 비고 [배트를 들고 외곽을 돈다](https://www.youtube.com/watch?v=envX6I81sRc&t=1036s).

> **핵심 인사이트 · 도로에서는 얼마만큼 싸울지를 고른다. 기지에서는 싸움을 버틸 자리를 찾아야 한다.** [해석] 이동 능력을 보존하는 장비와 공격 수단을 따로 평가해야 한다. 배트를 들고 있는 장면만으로 배트가 보스를 끝냈다고 볼 수 없다.

<!-- page 041 -->

#### 보스 이름이 뜨고 무기를 들기까지 19초

![Q260 · 북극 C 12:22. 정지한 차 앞에 Young Candlewick 이름과 빈 막대가 떴다.](figures/Q260.jpg) ![Q263 · 12:41. 하차하고 권총을 들었을 때 이미 가까운 적과 붉은 표시가 보인다.](figures/Q263.jpg)

[확인] [첫 이름](data/play_log.csv "Q260")이 뜨고 11.4초 뒤인 [12:33](data/play_log.csv "Q262")을 아래 표의 **0초**로 두었다. 차는 14 MPH, 왼쪽에는 거인, 오른쪽에는 붉은 원, 적재함에는 산타 모자를 쓴 적이 있다. 3.6초 앞선 [표본](data/play_log.csv "Q261")에서는 거인 막대가 붉어졌다. 저음에 타악 리듬이 더해졌다.

|경과|행동과 결과 [확인]|판독 한계|
|---|---|---|
|+7.6초|Space 하차 후 3번 Peppermint Pistol 15/0 선택. 피해 방향이 표시됐다.|보스 공격과 근접 피해를 나눌 수 없다.|
|+18.6초|[DOWN 0:27](data/play_log.csv "Q264")과 45 Robux가 보인다. 그 사이 발사를 6회 시도했다.|다운과 입력이 겹쳤다. 실제 발사·명중 횟수는 미확인이다.|
|+29.8\~47.7초|[흰 효과](data/play_log.csv "Q265")와 충격음이 이어지고 [0:00](data/play_log.csv "Q269")에도 보스 막대가 보였다.|첫 이름부터 0:00까지 59.1초에 다운 대기가 포함된다.|

[해석] 왼쪽 거인과 오른쪽 원, 짐칸 적을 동시에 살피면 무장을 바꿀 여유가 줄 수 있다. **혼자일 때는 차의 속도와 사격을 동시에 확보하기 어렵다.** 동승자의 가치는 추가 피해량보다 이 시간에 더 클 수 있다.

[추정] [거점 뒤 조우](https://cixgaming.com/articles/road-to-area-51-all-bosses/)나 [야간 조건](https://roadtoarea51.net/bosses/)은 밝은 하늘의 이 표본만으로 일반화하기 어렵다. [미확인] 도감 #36과 Young의 처치 수 공유는 처치 전후 기록이 필요하다. [W02](data/enemies_npcs.csv) · [F25](data/events.csv) · [겨울 보스 공략](https://nerdschalk.com/road-to-area-51-north-pole-bosses/)

<!-- page 042 -->

<a id="c10"></a>

### CHAPTER 10. 생존과 자원 우선순위

#### 기다리면 체력이 얼마나 돌아오는가

![모텔 체력 표시 길이 · 전투와 대기](figures/recovery.svg)

![Q134 · 두 차례 휘두르는 소리와 추가 공격 뒤 배트 2/5와 근접 목표 2/15가 떴다.](figures/Q134.jpg) ![Q136 · 대기 뒤 열쇠는 15m 밖에 있다. 왼쪽 막대가 더 길어졌다.](figures/Q136.jpg)

[확인] B에서 모텔 앞 정차 뒤 [두 관측](data/play_log.csv "Q104")은 60.4초 간격이었다. 두 번째에도 적재함에 적은 보이지 않았다. 수영장을 지나 방을 보자 [오른편에서 접근](data/play_log.csv "Q133")했다. 휘두르는 소리와 둔탁한 타격, 낮은 신음 뒤 체력 표시가 **8초 사이 388→41px**로 줄었다.

[확인] [이후](data/play_log.csv "Q135") 77.2초간 별도 입력을 하지 않았다. 회복제 사용 없이 **47→132px**, 처음 길이의 12.1→34.0%다. [다음 7.5초](data/play_log.csv "Q137") 사이 36.1%에서 노란색으로 바뀌어 있었다.

[추정] 전투 뒤 자동 회복과 일치한다. [미확인] 내부 HP, 최대 회복량, 개시 지연, 실제 판정 횟수. 막대가 선형이라고 보장할 수도 없다. [같은 위치 3개 수평선의 중앙값](data/health_bar.csv)을 썼다. 점선은 관찰 사이를 이은 것이다.

<!-- page 043 -->

#### 다음 행동을 가능하게 하는 자원이 먼저다

|상황·우선순위 [해석]|판단을 뒷받침하는 장면|예외·필요한 확인|
|---|---|---|
|물린 직후 ① 퇴로·체력 ② 치료 ③ 전리품|[관찰] [BITTEN](https://www.youtube.com/watch?v=envX6I81sRc&t=316s)과 [E TAP](https://www.youtube.com/watch?v=envX6I81sRc&t=346s), [방어 50%](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-north-pole-ending-shot-06-bdcdba40-wm-tl.jpg), [FULL HEALTH](https://www.youtube.com/watch?v=envX6I81sRc&t=796s).|[미확인] 물림의 연속 피해, 방어 차감 순서와 시간. 같은 적 한 마리로 방어 전후의 두 막대를 재야 한다.|
|도로 ① 연료·속도 ② 경계 인원 ③ 여유 화력|[확인] [고갈 후 저속 이동](data/play_log.csv "Q102"). [관찰] [Ironback과 0%](https://static.allthings.how/wp-content/uploads/2026/12/road-to-area-51-starter-guide-494518507-19.webp).|[해석] 속도 여유가 적을 때는 후방을 비우지 않는 편이 낫다. [미확인] 매초 소모와 공회전 비용.|
|거점 ① 다음 적에 맞는 탄 ② 회복 ③ 수리·확장|[관찰] [총좌 탄 0](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2145s), [폐품 20→150발](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=3765s), [보스 전 소총탄 90](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-north-pole-ending-shot-08-f7b7e317-wm-tr.jpg).|[미확인] 무기 자체 내구도·파손·잼. 슬롯 교체, 탈취, 탄 고갈은 따로 기록해야 한다.|
|최종전 ① 안전 발판 ② 탄 상자 ③ 방어·장비|[관찰] [바닥 경고](https://www.youtube.com/watch?v=envX6I81sRc&t=1096s)와 [떠 있는 발판](https://www.youtube.com/watch?v=envX6I81sRc&t=1126s).|[해석] 이 구간에는 남은 연료가 직접 도움이 되기 어렵다. 보급 위치의 고정 여부는 미확인이다.|

##### 별도 관리가 필요한 자원인지 판정하기 어려운 것

[확인] [달린 후 파란 막대](data/play_log.csv "Q131")가 줄었고 [공식 설명](https://www.roblox.com/games/115862955981341/Road-to-Area-51)과 일반 B에서 낮밤의 전환, 눈발과 안개가 보였다. [추정] 파란 막대는 질주 자원 후보다. [냉수 피해](https://cixgaming.com/articles/road-to-area-51-north-pole/)와 야간 침입 증가도 대조가 필요하다.

[미확인] 시간에 따라 줄어드는 허기·체온·독, 기상과 적 구성의 연결, 스태미나 회복 주기. 음식 판매만으로 허기 피해를 가정하지 않았다. [관찰] [105분 성공](https://www.youtube.com/watch?v=envX6I81sRc&t=1197s) 사례가 있다. [추정] [40분 도전](https://9to5gaming.com/road-to-area-51-badges/)은 별도 목표로 보인다. 일반 모드 전체의 강제 종료 제한은 미확인이다.

<!-- page 044 -->

#### 열쇠까지 4m 남기고 놓친 것

![Q141 · 열쇠와 왼쪽 적이 동시에 보인다. 체력 표시 길이는 약 46%다.](figures/Q141.jpg) ![Q143 · 다운 0:29, 부활 45, 열쇠 839m, 가방 0/5, 현금 $50이다.](figures/Q143.jpg)

[확인] **10.9초 사이 상황이 바뀌었다.** B에서 열쇠를 4m 앞에 두고 배트를 휘두르자 [5m 표식과 피격](data/play_log.csv "Q142")이 함께 보였다. 체력 막대는 178px에서 60px가 됐다. 4.6초 뒤 쓰러졌다. [미확인] 시점 전환 뒤 839m로 표시된 이유. 원래 물체가 멀리 이동했다는 근거는 없다.

|구분|확인한 경계|
|---|---|
|다운과 물품|[확인] [A](data/play_log.csv "P123")·[B](data/play_log.csv "Q142")는 1/5→0/5에 현금 $50 유지. A에는 바닥 물건도 보였다. 전부 떨어뜨리는지, 누가 회수할 수 있는지는 미확인이다.|
|구조와 부활|[확인] A·B·C 모두 45 Robux 안내. [관찰] [NPC 구조 성공](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1885s). [미확인] 다른 사람의 구조 거리, 무적 시간, 실제 차감, 부활 뒤 장비 복구.|
|전멸과 복귀|[확인] [A](data/play_log.csv "P129")·[C](data/play_log.csv "Q270")는 0:00 뒤 전멸과 보상. B는 0:10과 로비 사이 관찰 공백. [미확인] 전원 다운·이탈 조합별 종료 조건, 중간 거점 부활과 재접속.|
|이어지는 것|[확인] [이전 Earl 기록](data/play_log.csv "Q8"), [레벨과 잔액](data/play_log.csv "Q148")이 남았다. B의 다음 북극 출발은 [$50와 빈 가방](data/play_log.csv "Q181")이다. 일반 B와 북극 C 모두 [사탕 무늬 권총](data/play_log.csv "Q46")이 보였다.|

> **핵심 인사이트 · 살 수 있는 시간과 물건을 함께 비교해야 한다.** [해석] 이 사례에서 77초의 기다림은 눈에 보이는 회복을 줬다. 다음 문 앞에서 안전하게 탐색할 시간까지 보장하지는 못했다.

<!-- page 045 -->

<a id="c11"></a>

### CHAPTER 12. 예정된 사건과 돌발 상황

#### 어떤 일이 벌어질지는 어디까지 알 수 있나

![Q223 · 북극 마당에 해가 떠 있다. 골드 AK47은 99 Robux로 표시된다.](figures/Q223.jpg) ![Q224 · 같은 진열대에서 밤으로 변했다. 일정한 주기나 난수 여부는 이 두 화면으로 알 수 없다.](figures/Q224.jpg)

|사건이 열리는 조건|실제 단서와 대응|위험·보상과 불확실성|
|---|---|---|
|도달·진행|[확인] [첫 1마일 +1](data/play_log.csv "Q13"). [관찰] [릴레이](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4155s)와 [해킹 방어](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4245s).|거리와 목표 달성에 기록·통과를 연결한다. 전투 중 보급이 빈다.|
|구간과 경로|[관찰] [광산 무전](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2475s)은 세 번째 마을 전, [같은 인물의 요청](https://www.youtube.com/watch?v=TmrG56BQfaY&t=3930s)은 모래벌레 뒤다.|샛길에서 비용을 들여 동료를 더한다. [미확인] 경로·버전·선택과 난수의 기여.|
|시간·날씨|[확인] [밤](data/play_log.csv "Q224")과 [안개](data/play_log.csv "Q259"). [추정] [특정 거인과 안개](https://cixgaming.com/articles/road-to-area-51-all-bosses/), 야간 침입 변화.|[해석] 빠른 우회와 느린 탐색 중 선택. 고정 주기와 출현 확률은 미확인이다.|
|특정 행동|[추정] [농장의 전지](https://9to5gaming.com/road-to-area-51-survivors/)와 [호루라기·썰매](https://nerdschalk.com/road-to-area-51-st-nick-rescue/).|단서를 찾고 장치를 작동해야 공격할 대상이 생긴다. 주행 중 시야와 시간을 쓴다.|
|숨은 단서|[추정] [실내 TV](https://allthings.how/road-to-area-51-how-to-rescue-earl-haskins-and-buy-early-truck-upgrades/), [겨울 금고](https://nerdschalk.com/road-to-area-51-safe-codes/)와 서까래의 상자.|목적지 표시에 없는 보상을 찾느라 위험을 감수한다. 반복 가능한 이스터에그인지 미확인이다.|
|서로 겹치는 사건|[확인] [동시 위협](data/play_log.csv "Q262"). [관찰] [탄이 빈 총좌](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2145s) 뒤 열차.|[해석] 다음 적이 같아도 직전의 실수와 남은 탄에 따라 다른 일이 된다.|

[확인·관찰] [이벤트 DB 152행](data/events.csv) 중 현행 직접 30, 외부 화면 59, 공식 문구만 2행이다. [추정] 2차 재구성 41, 변형 10, 가칭·해석 5, 보류 5다. 무전·현장·결산처럼 다른 대응이 필요한 순간을 나눴다.

[해석] 특수 조우 40, 동료 17, 본선·분기 44, 상태·협동·우발 12, 선택 도전 7, 운영·도감 12, 북극 12, 추가 상호작용 8이다. 지속 시간은 직접 잰 구간 또는 종료 조건으로 썼다. [미확인] 정확한 빈도는 같은 버전·같은 모드에서 실패와 우회를 포함해 도달 횟수를 세야 한다.

<!-- page 052 -->

#### 같은 구조 대상이 계절에 따라 다른 행동을 요구한다

[확인] [동료 도감](data/play_log.csv "Q8")에는 상시 1/8, 성탄 0/1, 북극 0/8이 나뉜다. 아래는 [일반](https://9to5gaming.com/road-to-area-51-survivors/)과 [북극 구조 공략](https://nerdschalk.com/free-vance-ruth-dusty-dr-pike-north-pole/)의 [추정]이다. 직접·영상 대조 범위는 아래에 따로 적었다.

|동료|일반 경로에서 필요한 일|북극에서 달라진 일|
|---|---|---|
|Earl|농장의 견인 광선 전지 파괴|순록 4마리 귀환. 몰아야 하는지 경비 제거 뒤 자동인지는 상충|
|Vance|모텔 사무실 열쇠로 7호실 진입|장난감 가게 선반의 철사 풀기|
|Dusty|선로에서 다이너마이트를 찾아 광산 입구 열기|석탄 수레 연료와 호위, 탑 표적 사격|
|Dr. Pike|Site Four 관제실 접근|폭풍 장치 뒤 녹색 부품과 고리 해제|
|Walt|헛간 전기톱을 찾아 나무뿌리 절단|거목을 오르며 낙하하는 거미 퇴치|
|Lulu|유원지 방어와 관람차 작동|표시된 종을 차례로 맞혀 5/5|
|Ruth|트럭에 붙은 둥지 제거|언 호수의 눈 4곳 제거·견인·균열 회피|
|Dale|배터리나 발전기 방어|활주로 조명 해동·접시 안테나로 썰매 추적|

[확인] [C의 Ruth](data/play_log.csv "Q243")는 얼어붙은 호수와 제설차를 언급했다. 본선에 남자 [미구조](data/play_log.csv "Q270")로 끝났다. [관찰] K에서 Dusty는 [무전 140m](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2475s) → [현장 19m](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2505s) → [다이너마이트](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2535s)가 60초 표본 안에 이어진다. 이후 [짐칸](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2925s)과 [결산](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4525s)에 보인다.

[관찰] [24% 해킹](https://www.youtube.com/watch?v=envX6I81sRc&t=796s)에서 [Earl·Walt·Dale·Lulu 완주](https://www.youtube.com/watch?v=envX6I81sRc&t=1197s)로 이어진다. Dr. Pike가 최종 해킹에 필수라는 가설에는 반례다. 소요 시간 차이는 [미확인]이다.

[추정] 성탄의 아홉 번째 일반 임무 [St. Nick](https://nerdschalk.com/road-to-area-51-st-nick-rescue/)은 Orson → Rachel의 Old Mae → 주행 중 피리 → 썰매 격추 → 좌석의 Free 순이다. 공방 엘프와 별도다.

> **핵심 인사이트 · 같은 구조 무전이 들려도 현장에서 풀 일이 바뀐다.** [해석] 익숙한 신호를 유지하고 대응을 바꾸면 기존 이용자도 목적지에 도착해서 새로 판단해야 한다.

<!-- page 053 -->

#### 열차가 접근할 때 총좌가 비어 있었다

[관찰] 같은 협동판의 세 장면에서 설계된 과제, 플레이어가 만든 상황과 화면만으로 알 수 없는 부분을 나눴다.

|경과·사건|실제로 본 일|무엇이 이야기를 만드는가 [해석]|
|---|---|---|
|철길 90초|[35:45](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2145s)에 ROOF GUN EMPTY, [36:15](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2175s)에 열차 보급칸과 짐칸이 붙고 불꽃·피격·배지가 겹친다. 저격총 3/19. [37:15](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2235s)에는 연기를 뒤로하고 09 MPH.|열차는 준비된 위협이다. 탄을 채우지 못한 순간에 어떤 개인 총으로 버틸지는 팀이 결정한다. 탄 고갈이 열차를 불렀다는 근거는 없다.|
|금고 90초|[ROSCOE](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=3285s)가 관측소 금고를 언급하고 [출입 코드](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=3375s)가 보인다. 5분 뒤 별개 장면에서 [NELL](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=3675s)이 피아노 방에서 대화한다.|상점 밖의 사람과 대화하면 다음 실내를 더 살피게 된다. 두 화면이 같은 금고인지, [다른 금고의 번호](https://games.gg/roblox/guides/road-to-area-51-safe-code-how-to-find-your-combination/)를 쓸 수 있는지는 미확인이다.|
|출발 후 짐칸|[선곡 창](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=345s), [피아노와 램프](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=435s), [트럼펫 $40과 연주 안내](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=705s). [사체 여러 단](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1965s)도 보인다.|물건을 팔기 전 장난감·장식·방해물로 쓴다. 소리가 전원에게 들리는지와 사체의 물리 고정 원리는 별도 문제다.|

##### 예상 밖의 낙하를 어느 쪽으로 분류할까

![교량 진입 전후 35초, 장면이 바뀌어도 남은 세 가지 단서](figures/bridge.svg)

[관찰] R은 [교량 앞 77 MPH](https://www.youtube.com/watch?v=R1NAc-3X064&t=728s) → [도약](https://www.youtube.com/watch?v=R1NAc-3X064&t=733s) → [절벽 아래](https://www.youtube.com/watch?v=R1NAc-3X064&t=743s) → [잔해](https://www.youtube.com/watch?v=R1NAc-3X064&t=748s) → [90 MPH 필요 안내](https://www.youtube.com/watch?v=R1NAc-3X064&t=753s)다. 재등장한 운전석에는 같은 주사위 장식, $855와 폐품 51이 있다.

[해석] 정해진 연출에 진입 속도라는 개인의 선택이 결합했다. 물리 버그로 분류할 근거는 약하다. [미확인] 편집·재시작 여부. 낙오·연료를 둘러싼 갈등·도약 직전 급조향도 [J06\~08](data/events.csv)에 가능한 상황으로만 적었다.

<!-- page 054 -->

<a id="c13"></a>

## 3. 첫 플레이

### CHAPTER 03. 첫 플레이 경험과 이탈 지점

#### 작품을 발견해 트럭 앞에 서기까지

[확인] [Roblox가 반환한 가로 썸네일 9장](https://thumbnails.roblox.com/v1/games/multiget/thumbnails?universeIds=10776816185&countPerUniverse=10&defaults=true&size=768x432&format=Png&isCircular=false)을 열어 보니 8장에 차량과 위협이 함께 나온다. 운전석에서 보는 [긴 다리의 괴물](https://tr.rbxcdn.com/180DAY-2d69c28c8129e3052bda57dd0ca65c9c/768/432/Image/Png/noFilter)과 [지면을 뚫은 웜](https://tr.rbxcdn.com/180DAY-9faabb13256062c95788cc05d700f9c5/768/432/Image/Png/noFilter), [총좌 사격](https://tr.rbxcdn.com/180DAY-defaecef41fb6295da34ecd21eab27c5/768/432/Image/Png/noFilter), [붉은 화살표가 가리키는 사수](https://tr.rbxcdn.com/180DAY-7db270fd922f0202c47f265d4c722bd2/768/432/Image/Png/noFilter)가 있다. 남은 한 장은 [울타리를 짚은 외계인](https://tr.rbxcdn.com/180DAY-67d400c52b59bba5846bdc623485966a/768/432/Image/Png/noFilter)이다. [북극 아이콘](https://tr.rbxcdn.com/180DAY-c3ea531b8d8a36226b26129c2fc03d03/512/512/Image/Png/noFilter)은 이 얼굴에 산타 모자와 시즌 표지를 붙였다. [열 장의 원문과 판독표](data/thumbnails.csv)

![Q24 · 일반 B로 넘어갈 때도 북극 표지가 있는 시즌 아이콘이 뜬다.](figures/Q24.jpg) ![Q25 · 검은 배경과 하단 트럭이 전환을 알린다.](figures/Q25.jpg) ![Q26 · B의 실제 오프닝은 ‘실종된 소’가 나오는 6번 뉴스였다.](figures/Q26.jpg)

|접점|보이는 정보와 행동|판단과 장벽 [해석]|
|---|---|---|
|발견|[확인] 정사각 아이콘은 북극, 가로 그림은 도로와 거인 중심이다. [모래 먼지 속 추격](https://tr.rbxcdn.com/180DAY-46695de61ceec918ffbf39aa262b8ae1/768/432/Image/Png/noFilter) · [앞유리 침입](https://tr.rbxcdn.com/180DAY-c5a3412ae39aaf7afc26a2bbd3dbbbf5/768/432/Image/Png/noFilter)|큰 적을 상대로 운전하거나 사격할 것이라는 예상이 선다. 작게 줄인 아이콘만 보면 트럭 단서가 약하다.|
|상세|[확인] [소개](https://www.roblox.com/games/115862955981341/Road-to-Area-51)는 51마일·한 차 4명·마을 거래를 적는다. [관찰] [소개 영상](https://www.youtube.com/watch?v=TmrG56BQfaY&t=15s)은 운반과 주유량부터 보인다.|완주 시간과 친구를 기다리는 방식은 들어가기 전 가늠하기 어렵다.|
|선택|[확인] 로비에서 일반을 골라도 북극 아이콘을 거친다. [B 설정](data/play_log.csv "Q20") · [B 로딩](data/play_log.csv "Q24") · [C 설정](data/play_log.csv "Q165")|가입한 모드를 확신시키는 단서는 이후 방송과 목적지다. 시즌 마케팅과 실시간 상태를 분리해 읽어야 한다.|

[미확인] 특정 계정의 발견 지면에서 무엇이 먼저 노출되는지, 각 썸네일의 클릭률과 유효 유입률은 알 수 없다. [해석] 소재별 클릭 후 첫 주행·첫 하차까지 연결해야 과장된 위기 연출의 순효과를 확인할 수 있다.

<!-- page 012 -->

#### 접속 후 첫 20분을 두 시계로 읽기

[확인] A는 서버 대기 진입부터의 경과다. [관찰] Y10은 LV1·스탬프 50이 보이는 4인 실황의 영상 시각이다. 조작 난도는 쉬움 1\~어려움 5, 감정과 위험은 [해석]이다. 보상 없음은 해당 표본에서 지급을 읽지 못했다는 뜻이다.

|경과|A의 화면·행동·제공 정보 [확인]|이벤트와 보상 · Y10 대조 [관찰]|요구 판단 · 난도 · 감정과 이탈 위험 [해석]|
|---|---|---|---|
|0\~5초|P0 서버 대기. 조작 전.|[로비](https://www.youtube.com/watch?v=TmrG56BQfaY&t=2s)가 이미 열려 있다. 로딩은 안 보인다.|1 · 대기. 기대가 큰 만큼 무반응으로 느낄 수 있다.|
|5\~15초|P1 8.4초 출석표, LV3·138. 수령하지 않았다.|[상세](https://www.youtube.com/watch?v=TmrG56BQfaY&t=10s)로 전환. Past Day 0분. 보상 없음.|1 · 수령 또는 닫기. 출석은 반갑지만 시작을 미룰 수 있다.|
|15\~30초|P2\~3 빈 0/4, 차고, 바퀴. 23.2초부터 W.|[캐릭터 겹침](https://www.youtube.com/watch?v=TmrG56BQfaY&t=25s), 30초 우편함 앞 이동.|2 · 출발 위치 선택. 군중과 장식이 길을 가려 당황하기 쉽다.|
|30\~60초|P4 달력과 복구 49·전체 499 Robux. 미구매.|[차고·순위판](https://www.youtube.com/watch?v=TmrG56BQfaY&t=45s)과 군중, 60초 검은 화면.|2 · 시즌 확인 또는 이동. 기한을 신경 쓰다 출발을 놓친다.|
|1\~3분|P8\~22 패치 확인 뒤 빈 트럭으로 이동. 일반·1인 선택.|[주유 4m](https://www.youtube.com/watch?v=TmrG56BQfaY&t=115s) → [급유 완료](https://www.youtube.com/watch?v=TmrG56BQfaY&t=165s) → 폐품 20.|2 · 모드·인원·공개 범위. 혼자 시작할 때 잘못 합류할까 불안하다.|
|3\~5분|P23\~45 PLAY, 방송, 84° 날씨, 침공, 주유 5m, F로 $12 회수.|[동료 총좌 완성](https://www.youtube.com/watch?v=TmrG56BQfaY&t=185s), 본인은 집 탐색과 악기 연주.|3 · 생략·수거·연료 선택. 첫 획득이 반가워도 현금은 늘지 않아 헷갈린다.|
|5\~10분|P48\~76 기름통, 적재함, 화로, 작업대, 폐품 +20.|[42 MPH](https://www.youtube.com/watch?v=TmrG56BQfaY&t=315s), 첫 마일, 적·헛간, [권총탄 +6](https://www.youtube.com/watch?v=TmrG56BQfaY&t=420s).|4 · F·E·숫자키·조준을 바꾼다. 성공은 기쁘지만 팀원이 대신하면 놓친다.|
|10\~20분|P78\~129 총좌 완성, 출발, 집중 공격. 13:52 전멸·+5·179 XP.|[첫 마을](https://www.youtube.com/watch?v=TmrG56BQfaY&t=810s), [가방 확장](https://www.youtube.com/watch?v=TmrG56BQfaY&t=930s)으로 다음 파밍을 준비한다.|5 · 감속·반격·부활 선택. 속도감 뒤에 혼자 대응하지 못한 허탈감이 크다.|
|이후|A 복귀 LV4·143. B는 다른 준비 방식으로 출발.|[모텔 합류](https://www.youtube.com/watch?v=TmrG56BQfaY&t=1530s), [80분 완주](https://www.youtube.com/watch?v=TmrG56BQfaY&t=4955s).|2\~5 · 재편성의 기대와 긴 판을 더 이어갈 때의 피로.|

[미확인] 최초 이용자임을 입증하는 계정 이력이 없다. [첫 플레이를 표방한 영상](https://www.youtube.com/watch?v=k5IcI-ZRglQ&t=0s)도 첫 컷이 LV9였다. Y10의 55\~60초 사이 파티 선택·로딩은 확인되지 않는다. [21구간 × 9항목](data/ftue_windows.csv) · [시계별 실측표](data/ftue_milestones.csv)

<!-- page 013 -->

#### 첫 이동·수거·교전·실패를 따로 재다

[확인] P23의 PLAY를 접속 후 약 187.7초로 맞췄다. 첫 정상 조작 화면은 254.7\~261.2초 사이에 나타났다. 아래 시각은 입력을 기록했거나 변화가 보인 첫 표본이다. 쉬지 않고 플레이할 때의 최소 시간은 더 짧을 수 있다.

|사건|접속 경과|PLAY 후|화면·행동과 측정 범위 [확인]|
|---|---:|---:|---|
|첫 이동|0:23\~0:26|시작 전|P3 로비 W. 본편 W 뒤 P40은 4:27이다.|
|첫 아이템|4:34|1:27|P41 사체 F → 가방 1/5. 최초 기본 장비 지급과 구분한다.|
|첫 차량 진입|6:02|2:54|P53 점프로 짐칸. 첫 벤치 착석은 P108 12:06이다.|
|첫 자원 보상|9:57|6:49|P76 해체 E를 약 1.97초 눌러 폐품 +20. 첫 물건·계정 보상과 별도다.|
|첫 강화|11:50|8:42|P105 Enter, Bed Gun 20→0. 제작하면 안내가 출발로 바뀐다.|
|첫 운전석|12:16|9:08|P110 운전석과 후방 카메라, 속도 00.|
|첫 운전|12:26|9:18|P111 W 입력. P114에서 69 MPH 확인.|
|첫 지상 적|12:57|9:49|P118 갓길 폐차와 적 무리. 연출 안의 적은 제외했다.|
|첫 피격·위기|13:10|10:02|P121 적재함과 운전실 방향, 22 MPH·붉은 피격. A의 직접 반격 미확인.|
|첫 직접 공격|B 기준|12:59|B의 Q133에서 배트 공격 입력. B의 플레이 버튼부터 778.5초. A 기록과 더하지 않는다.|
|다운·전멸|13:20→13:52|10:12→10:44|P124 잔여 26초 → P129 전멸 1.1 MI. 표시 10 MIN은 정수다.|
|첫 계정 보상|13:52|10:44|P129 +5 스탬프·+179 XP, LV4. Q0 로비에서 143 확인.|

[해석] 첫 출발부터 지상 적 확인까지 **31.5초**, 다운을 본 시점까지 **54.1초**였다. 10분에 걸쳐 익힌 조작이 처음으로 충돌하는 구간이다. 첫 운전 후 1분 안에 오는 감속과 하차를 독립된 학습 단계로 점검할 가치가 있다.

[확인] [원시 기록](data/play_log.csv)에는 소수점 초가 있다. 표는 초 단위 반올림이다. P53\~54 사이 약 108초는 기록 공백을 포함한다. P124의 0:26은 다운 시작 시각을 확정하지 못하므로 54.1초는 첫 판독까지의 값이다.

<!-- page 014 -->

#### 친절한 안내를 따라도 혼자서는 총을 쏘기 어렵다

![첫 주택 HUD를 기준으로 준비와 출발까지 걸린 시간](figures/first.svg)

[확인] 방송을 끝까지 본 A는 PLAY 후 73.5초에 첫 HUD를 확인했다. B는 방송을 건너뛰어 22.7초 뒤, 북극 C는 방송 전환 뒤 약 49초에 첫 주택 장면을 확인했다. 기기와 네트워크, 생략 입력 시점이 통제되지 않아 차이를 스킵 기능의 절감량으로 해석하지 않았다.

|학습 대상|작동하는 부분 [확인·관찰]|배우기 어려운 결과 [해석]|
|---|---|---|
|찾아가기|[5m·초록 선](data/play_log.csv "Q28")은 다음 위치를, 흰 외곽선은 당장의 물체를 알려 준다.|문턱과 짐칸 높이에서 선을 따라가도 오르기·조준·투입을 따로 배워야 한다.|
|무엇을 쓸까|[두 물건 중 사체 선택](data/play_log.csv "Q61") 뒤 F. [남은 합금](data/play_log.csv "Q62")은 팔 수 있다.|화로와 가방의 F가 정반대 방향으로 작동한다. 가격이 떠도 돈이 즉시 늘지 않는다.|
|무엇을 만들까|P76의 20/20과 [완성 후 출발 지시](data/play_log.csv "P105")가 끝을 알려 준다.|[총좌에 앉아야 사격](data/play_log.csv "Q108")한다. 달리는 솔로에게 쓸모가 생기는 시점은 따로 설명되지 않는다.|
|함께 배우기|[제작 지시](https://www.youtube.com/watch?v=TmrG56BQfaY&t=175s) 10초 뒤 다른 사람이 총좌를 완성한다.|팀 출발은 빨라도 이 플레이어가 다음 판에 혼자 같은 단계를 할 수 있을지는 별도다.|

> **핵심 인사이트 · 안내의 성패는 혼자 다시 할 때 드러난다.** [해석] 튜토리얼 완료율과 함께 첫 단독 주유 성공률, 주입구를 조준만 한 횟수, 첫 감속 뒤 생환을 본다.

<!-- page 015 -->

<a id="c04"></a>

## 4. 화면·공간·연출

### CHAPTER 07. 맵과 레벨 디자인

#### 다섯 마을 사이에 다른 목적지가 끼어든다

![본선 다섯 마을과 대체 경로의 개념도](figures/map.svg)

[관찰] 마을과 지역명은 [협동 완주 K의 장 표지](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=47s)를 썼다. 00:47은 주택에서 조작이 시작되는 부근이고, [03:45](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=225s)에는 이미 주행 중이다. 지도에는 편집자가 표시한 시각을 썼으므로 같은 곳에 여러 시점이 있을 수 있다. 초록 숫자는 이 경로에서의 마을 순번이다.

[추정] 중반 도심과 후반의 산·달 갈림길은 [도약·경로 공략](https://cixgaming.com/articles/road-to-area-51-endings/) 및 [다른 엔딩 안내](https://roadtoarea51.net/endings/)의 상대 위치다. [미확인] 같은 거리에서 항상 같은 출구가 열리는지, 순서·거리·입구가 매 판 얼마나 바뀌는지는 알 수 없다.

<!-- page 030 -->

#### 도로 위 시선을 멀리, 옆으로, 아래로 돌린다

![Q208 · 주택과 가판대 사이에 안내선이 이어진다. 오른쪽에는 추락 잔해와 불길이 보인다.](figures/Q208.jpg) ![Q241 · 설원 도로 왼쪽의 붉은 연기와 오른쪽 철로가 보인다.](figures/Q241.jpg)

|공간|유도 장치와 실제 행동 [확인·관찰]|반복을 줄이는 방식 [해석]|
|---|---|---|
|주택·마당|[추락물·기름통·트럭·가판대](https://static.allthings.how/wp-content/uploads/2026/12/road-to-area-51-selling-and-buying-items-9538220886-3.webp), [울타리를 가르는 초록 선](https://static.allthings.how/wp-content/uploads/2026/12/road-to-area-51-selling-and-buying-items-9538220886-2.webp). Q50에서 넘기 안내를 확인했다.|주유를 가르치면서 경로에서 벗어나 폐품과 합금을 줍게 한다. 진열된 상품도 시선을 끈다.|
|농지·숲|[선로 뒤 헛간](https://www.youtube.com/watch?v=TmrG56BQfaY&t=375s), [터널](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=975s), [보안관 건물과 물탑](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1035s), [모텔 사무실의 열쇠](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1365s).|빈 땅에서 건물과 연기를 발견하기 쉽다. 실내에서는 같은 전진 입력보다 작은 물체를 찾는 일이 중요해진다.|
|평야·철로|[도로에 붙은 선로](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2115s), [화물칸과 불꽃](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2175s). [광산 표지 왼쪽](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2475s)에 HELP DUSTY 140m가 보인다.|옆으로 진행하는 위협을 만들고, 본선으로 돌아갈지 샛길에 멈출지 고르게 한다.|
|사막·마지막 마을|[모래 안개](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2955s), [금고 단서](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=3285s), [마지막 상점](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=3645s).|연료가 충분한 숙련자에게도 코드·특수 분기와 추가 동료가 우회할 이유가 된다.|
|겨울 변형|[Frostfield](data/play_log.csv "Q238"), [Mistletoe Market](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-north-pole-towns-shops-shot-06-358e2126-wm-tr.jpg), [레일 위 설상차와 별 문](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-north-pole-ending-shot-16-20ae3c99-wm-tr.jpg).|눈·오로라로 지역을 바꾸면서 GAS·GUNS·STORE·SELL 표기는 재사용한다.|

> **핵심 인사이트 · 연기와 지명은 장소를, 무전은 사람을, 가격과 키 표시는 손이 닿는 물체를 알려 준다.** [해석] 곧은 길에서도 시선은 먼 위험과 옆길, 차 안의 재고를 오간다. 수집 목표가 끝나고 재고가 충분해지면 지나칠 이유도 늘어난다.

<!-- page 031 -->

#### 마일 대신 촬영 시각으로 잰 구간 리듬

|K의 장 표지 구간|소요|주요 행동 표본|다음 변화|
|---|---:|---|---|
|첫 프레임 → Elder Creek|11:35|23점 중 운전 6·파밍 5|Earl 동승, 첫 매입처|
|Elder Creek → Timber Ridge|14:07|28점 중 운전 11·탐색 10|숲과 모텔 수색|
|Timber Ridge → Copper Junction|17:56|36점 중 파밍 14·전투 7|주유소·열차·광산|
|Copper Junction → Rachel|10:09|방어 40%와 Patient Zero|장비의 효용과 소모|
|Rachel → Last Chance|6:57|Pike·모래벌레·교량|구조와 마지막 보급|
|Last Chance → Dreamland|5:30|11점 중 탐색 5·파밍 3|출구를 앞둔 정리|
|Dreamland → 기지|2:46|6점 중 전투 3·운전 2|총좌에서 보행으로|
|기지 → Ending 장|5:40|릴레이·해킹·보스|45초 뒤 결산 판독|

[관찰] [단계별 행동](data/route_phases.csv)은 사막 두 구간을 묶고, 마지막은 75:30까지의 표본창으로 잡았다. 위 경계로 다시 계산할 때는 [원표](data/video_timeline.csv)의 초를 기준으로 한다. 장 마지막에서는 화면에 뜬 지명으로 세 판을 대조한다. 전체 이용자의 통과 시간은 [미확인]이다.

|추산 대상|이번에 가능한 값 [추정]|측정 제약|
|---|---|---|
|시설·마을|마을 5/51 = **0.098곳/MI**. 집부터 격납고까지 서로 다른 시설 단서 14개를 고르면 0.275곳/MI, 13간격 평균 **5:14**.|선택한 장소의 표본 밀도다. 전체 건물 수·실제 첫 발견은 양쪽 가시 범위와 건물 ID를 전수 기록해야 한다.|
|주요 사건|마을 5, 구조 4, 보스 5, 둥지·열차·기지 3개로 정하면 17/51 = **0.33건/MI**. 첫 구조\~결전 16간격 평균 **4:03**.|스폰율을 뜻하지 않는다. 지역명과 결말까지 포함한 22개 표지로 바꾸면 약 3:15이다.|
|전투·자원|야외 보스 4종의 등장 장 사이 평균 K 13:05, T 2:27. K 파밍 묶음 3:01, 전투 묶음 4:47.|편집과 촬영 역할에 따른 차이다. 첫 피격·마지막 이탈·획득 수량 로그 없이는 전 구간 실제 평균을 알 수 없다.|

[관찰] 같은 마을 장들 사이의 평균은 12:17이다. [계산용 시각과 정의](data/route_intervals.csv) · [행동 묶음과 간격](#c05)

<!-- page 032 -->

#### 폭은 화면에서, 순서는 서로 다른 판에서 잰다

[확인] Q257의 북극 도로에서 차 밑을 지나는 황색 점선 두 줄과 갈라지는 길을 볼 수 있다. [추정] 원본 1,600×1,264에서 y=1,180의 가로선을 기준으로 본선과 눈의 경계는 x=120과 1,098로 판독했다. 투영 폭 **978픽셀**, 화면 가로의 61.1%다. 두 점선 중심 간격은 약 297픽셀이다.

[추정] 수평선 위치를 위아래 3픽셀, 밝기 경계를 170·180·190으로 바꾸면 [9가지 조합에서 970\~982픽셀](data/road_width.csv)이다. Pillow로 JPEG를 열고 RGB 평균을 정수로 내린 뒤 9×7 이웃의 중앙값으로 경계를 읽었다. 카메라 원근과 트럭 높이가 달라 미터나 스터드, 통과 가능한 차의 수로 환산하지 않는다. [직접 판독](data/play_log.csv "Q257") · [다른 도로 화면](https://static.allthings.how/wp-content/uploads/2026/12/road-to-area-51-starter-guide-494518507-3.webp)

##### 무엇이 고정이고 무엇이 달라지는가

|주장|대조한 장면|판정|
|---|---|---|
|Dusty는 세 번째 마을 전에 온다|[관찰] [광산 표지](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2475s) 뒤 Copper Junction. Y10은 [Lulu](https://www.youtube.com/watch?v=TmrG56BQfaY&t=2610s), [Copper Junction](https://www.youtube.com/watch?v=TmrG56BQfaY&t=2730s), [모래벌레](https://www.youtube.com/watch?v=TmrG56BQfaY&t=3390s), [Dusty 무전](https://www.youtube.com/watch?v=TmrG56BQfaY&t=3930s) 순이다.|이 두 여정에서 다르다. 버전·선택·난수 중 원인은 [미확인]이다.|
|마을·거인의 뼈대가 반복된다|[관찰] K·T에서 Ironback → Stiltwalker → Patient Zero → Sand Worm. K·Z·Y10의 마을 다섯 곳은 순서가 같다. [첫 마을](https://www.youtube.com/watch?v=TmrG56BQfaY&t=810s) · [마지막 마을](https://www.youtube.com/watch?v=TmrG56BQfaY&t=4170s)|[추정] 마을 순서와 개별 사건이 일어나는 구간은 따로 볼 필요가 있다.|
|안전지대가 저장점이다|[관찰] [SAFE ZONE](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1545s)은 보급 기능을 보인다. [확인] A·C 실패 뒤 로비로 복귀했다.|마을에서 다시 시작하는 기능은 [미확인]이다. 마을 진입 뒤 전멸한 표본이 필요하다.|

[미확인] **직선·곡선 비율**은 동일 거리마다 노면 방향이 필요한데 카메라가 회전한다. **맵 외곽·이동 반경**은 [길 밖 보행](https://www.youtube.com/watch?v=TmrG56BQfaY&t=385s)만 확인했다. 경계 밖 복귀·낙사와 절차 생성·로딩을 확정하려면 같은 모드의 동일 선택 경로 반복, 위치별 생성·소멸과 기기별 메모리 자료가 필요하다. [기술 가설](#c20)

<!-- page 033 -->

#### 마지막 두 마을 사이가 세 판 모두 가장 짧았다

[관찰] 안전지대에 들어서면 지명과 상점 표식이 뜬다. 이때의 재생 시각을 세 영상에서 따로 읽었다. 앞의 지도는 제작자가 넣은 장 구분이다. 예를 들어 K의 Rachel은 장 시작보다 9초 먼저 보인다.

|지명을 읽은 장면|Z · 터치 솔로|K · 2인|Y10 · 4인|
|---|---:|---:|---:|
|1 Elder Creek|[09:50](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=590s)|[11:38](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=698s)|[13:27](https://www.youtube.com/watch?v=TmrG56BQfaY&t=807s)|
|2 Timber Ridge|[24:01](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=1441s)|[25:43](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1543s)|[29:04](https://www.youtube.com/watch?v=TmrG56BQfaY&t=1744s)|
|3 Copper Junction|[38:52](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=2332s)|[43:37](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2617s)|[45:30](https://www.youtube.com/watch?v=TmrG56BQfaY&t=2730s)|
|4 Rachel|[52:36](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=3156s)|[53:38](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=3218s)|[63:05](https://www.youtube.com/watch?v=TmrG56BQfaY&t=3785s)|
|5 Last Chance|[60:39](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=3639s)|[60:44](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=3644s)|[68:53](https://www.youtube.com/watch?v=TmrG56BQfaY&t=4133s)|

![마을 이름을 읽은 시각 사이의 간격과 세 편의 평균](figures/town-gaps.svg)

[추정] 앞뒤 지명 시각을 뺀 12개 구간의 평균은 **12분 57초**다. 운전 외에 쇼핑·구조·전투가 포함된다. 편집이 뚜렷한 T는 뺐다. 마지막 구간은 5:48\~8:03으로 짧고, 바로 앞 구간은 10:01\~17:35로 편차가 컸다. 인원별 속도 우위나 실제 도로 길이를 뜻하지 않는다.

∗ [관찰] 15번 중 14번은 지명이 없던 표본과 읽은 표본이 1\~5초 차이다. Y10의 두 번째 마을은 [교량 부근](https://www.youtube.com/watch?v=TmrG56BQfaY&t=1718s) 뒤 [작업대](https://www.youtube.com/watch?v=TmrG56BQfaY&t=1728s)가 가려 26초 차이다. [추정] 그 사이에 지명이 떴다면 첫 구간 15:11\~15:39, 둘째 16:21\~16:52다. [마을 지명 노출 · 전후 시각과 계산 범위](data/route_intervals.csv)

[관찰] 모래벌레의 체력 막대는 [솔로 48:31](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=2911s)과 [4인 56:30](https://www.youtube.com/watch?v=TmrG56BQfaY&t=3390s)에서 Rachel **진입 전**에, [2인 58:15](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=3495s)에서는 **진입 후**에 보였다. [해석] 똑같은 상점에서 탄약을 사도 앞의 두 판은 교전 후 보충, 뒤의 판은 보스전 준비일 수 있다. 구매 동기를 분석할 때는 직전 교전 기록까지 봐야 한다.

<!-- page 034 -->

<a id="c08"></a>

### CHAPTER 14. 화면과 조작 체계

#### 파티·직업·도보·운전 화면을 다시 그렸다

![파티·직업·도보·주행 화면의 정보 우선순위](figures/wire-1.svg)

[해석] 기능의 상대 위치와 먼저 읽을 정보를 남긴 도식이다. 실제 배율과 배색은 직접 화면에서 확인할 수 있다. [UI 25종의 화면·우선순위·모바일 확인 항목](data/ui_screens.csv)

|화면|시선이 이동하는 순서|잘 보이는 것과 놓치는 것 [해석]|
|---|---|---|
|로비·파티|[확인] [계절과 인원](data/play_log.csv "Q165") → 공개 범위 → 시작. [관찰] [인원과 초읽기](https://static.allthings.how/wp-content/uploads/2026/12/road-to-area-51-classes-and-vehicles-63353307-8.webp).|한 장에 결정이 모인다. 한정 판매와 연속 접속 창을 닫아야 출발대가 온전히 보인다.|
|클래스·차고|[확인] [좌측 잔고](data/play_log.csv "Q4") → 모형 → 특전·부족액. [관찰] [차의 세 수치](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-all-vehicles-shot-03-9fed3c7f-wm-tr.jpg).|부족액이 분명하다. 오른쪽 특전 글씨와 차량별 음수 표시는 작은 화면에서 재확인이 필요하다.|
|도보|[확인] [조준](data/play_log.csv "Q42") → 대상 키 → [가격과 가방](data/play_log.csv "Q43").|가격만 먼저 보이면 이미 현금이 생긴 듯하다. 체력·장비·보유량도 하단을 쓴다.|
|운전|[관찰] [좌우 조향·우측 가속군](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=150s) 사이에 STAND와 연료 막대.|손 위치가 고정돼도 무전과 출구까지 읽으려면 시선을 옮겨야 한다.|

<!-- page 058 -->

#### 거래·제작·구조·결산에서 우선할 정보

![거래·작업대·다운·성공 정산의 정보 우선순위](figures/wire-2.svg)

|화면|판독한 장면|정보의 우선순위 [해석]|
|---|---|---|
|매각·상점|[관찰] [단품 $80·전체 $359](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-north-pole-towns-shops-shot-02-93e1dda0-wm-br.jpg). [거래창 $522·HUD $342](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=630s) → [HUD $522](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=635s).|보유액과 팔릴 액수를 먼저 분리한다. 두 잔액이 잠시 다른 이유는 미확인이다.|
|장비·개조|[관찰] [무기 비교 화살표](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-north-pole-towns-shops-shot-04-d7c03908-wm-br.jpg). [확인] [설치 모형](data/play_log.csv "Q108")과 [NEXT TOWN](data/play_log.csv "Q124").|무슨 성능이 얼마나 달라지며 재료·선행·거점 중 무엇이 부족한지 본다.|
|다운·부활|[확인] [남은 초와 45](data/play_log.csv "Q264"). [관찰] [구조 막대](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1875s).|구조자가 오는지, 시작했는지, 남은 시간이 줄고 있는지를 구매보다 먼저 알아야 한다.|
|성공·전멸|[관찰] [도착 연출](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4515s)과 [결과](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4525s), [확인] [전멸의 MISSED](data/play_log.csv "Q270") → [로비](data/play_log.csv "Q272").|어느 길을 끝냈고 다음에는 누구를 더 구할지 답한다. 복귀 시각은 성과 시간과 구분한다.|

[관찰] [중간 표시 +126·동료 하나](https://www.youtube.com/watch?v=m0ImEoWfzhE&t=2334s)가 [+440·동료 넷](https://www.youtube.com/watch?v=m0ImEoWfzhE&t=2336s)으로 바뀐다. [해석] 화면을 곧바로 넘긴 사람에게 최종 수령액이 남는지 확인해야 한다.

<!-- page 059 -->

#### 같은 버튼이 세 가지 동작을 한다

![Q124 · 작업대 아래에 배트와 3번 권총이 보인다.](figures/Q124.jpg) ![Q125 · 키 입력 뒤 작업대는 열려 있고 권총 칸이 보이지 않는다.](figures/Q125.jpg)

|상황|PC · 직접 확인과 화면 안내|태블릿·패드 영상 [관찰]|
|---|---|---|
|걷기·이동|[확인] W·A·D 이동, Shift+W 달리기, Space 점프·[울타리 넘기](data/play_log.csv "Q50"), Alt 자유 커서, 휠 버튼 PING 안내.|[좌하단 조이스틱, 우하단 달리기·점프·몸 낮춘 아이콘](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=60s). [R3 커서·방향 위 핑·L3 질주](https://www.youtube.com/watch?v=k5IcI-ZRglQ&t=81s).|
|줍기·들기|[확인] [F 가방](data/play_log.csv "P40"), [E 휴대](data/play_log.csv "P49"), [E 유지 해체](data/play_log.csv "P75"), B 가방, 숫자 장착, G 놓기. [관찰] [R·T 회전](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2445s), [Z 용접 안내](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2448s).|[TAKE](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=90s), [TAP과 POUR](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=120s), [DRIVE](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=125s). [R2 운반·□ 탄약](https://www.youtube.com/watch?v=k5IcI-ZRglQ&t=101s), [□ 돌리기](https://www.youtube.com/watch?v=k5IcI-ZRglQ&t=116s), [□ 가방](https://www.youtube.com/watch?v=k5IcI-ZRglQ&t=121s).|
|운전|[확인] E 착석, W 가속, S 감속, A 좌측 입력, Shift 부스트. [관찰] [D 출구 581 FT](https://static.allthings.how/wp-content/uploads/2026/12/road-to-area-51-selling-and-buying-items-9538220886-18.webp) 안내. [확인] [좌클릭 경적·우클릭 보기 안내](data/play_log.csv "Q232"), V 시점, L 조명, O 와이퍼, Space 하차.|[R2 가속·L2 제동·좌스틱 조향·우스틱 시야](https://www.youtube.com/watch?v=k5IcI-ZRglQ&t=146s). L1 경적, R1 부스트, R3 카메라, 방향 위·아래 조명·와이퍼. [화살표와 STAND](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=155s).|
|사격·무기|[확인] [근접 공격](data/play_log.csv "Q133")과 [권총 선택](data/play_log.csv "Q263") 뒤 클릭 시도. [작업대에서 Backspace·방향키](data/play_log.csv "Q125") 이후 3번 권총 칸 소실.|[왼편 탄 아이콘, 오른편 조준 원](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=330s). [□ 재장전과 탄창 1/180](https://www.youtube.com/watch?v=k5IcI-ZRglQ&t=2034s).|

[확인] 한국어 입력 환경에서는 영문 키가 한글 자모로 보이기도 했다. [운전석 우측 7줄](data/play_log.csv "Q232")이 [PING·하차 두 줄](data/play_log.csv "Q233")로 줄었다. [관찰] [시승](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-snow-crawler-vehicles-shot-06-28c9b2b2-wm-tr.jpg)은 H 경적이고 본편은 다른 안내다. [해석] 한 번 사라진 키를 다시 찾는 비용까지 학습 난도에 들어간다.

[미확인] Backspace 단독 효과·총의 실제 낙하·재획득, 패드 하차 키와 실제 콘솔 기종, 터치 변경 저장과 동시 입력. [PC 창에도 화살표](https://www.youtube.com/watch?v=TmrG56BQfaY&t=315s)가 떴다. 태블릿은 Z의 기종 설명과 터치 전용 동작을 함께 근거로 삼았다.

<!-- page 060 -->

#### 버튼의 위치가 다른 정보와 겹치는 세 지점

![Q221 · 미니건 아래의 구매·선물 안내에 체력 막대와 2·3번 슬롯이 겹친다.](figures/Q221.jpg) ![Q222 · 옆의 광선총을 보자 구매와 선물이 막대 위아래로 나뉜다.](figures/Q222.jpg)

[확인] 같은 1,600×1,264 화면에서 시점만 바꿨다. [골드 AK47](data/play_log.csv "Q223")은 선물 안내 위를 막대가 지난다. [해석] 월드 안 물건을 따라 움직이는 구매 영역과 고정 HUD의 우선순위를 함께 다뤄야 한다. [미확인] 시각적 겹침이 실제 터치 판정까지 막는지. 구매·선물 버튼을 누르지 않았다.

|위치|확인한 불편 후보|재현할 일과 지표 [해석]|
|---|---|---|
|오른쪽 아래|[관찰] [CLIMB과 달리기](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=185s)가 겹친다.|같은 병을 보며 걷기→달리기→등반 순서를 반복해 의도한 첫 동작과 반대 동작, 취소 시간을 잰다.|
|도로 하단|[확인] [457 FT는 중앙, 연료 1은 오른쪽](data/play_log.csv "Q245")에 동시에 표시된다. [해석] 시야를 나눠 써야 한다.|속도와 시작 차로를 고정한 뒤 손가락이 덮는 위치, 저연료를 처음 읽은 때, 목표 분기 통과를 함께 잰다.|
|화면 전환|[확인] 검은 로딩과 연출이 이어진다. [관찰] [결과도 집계 중](https://www.youtube.com/watch?v=m0ImEoWfzhE&t=2334s)일 수 있다.|시작·건너뛰기·결산·다시 출발을 한 묶음으로 본다. 이중 누름, 대기 이탈, 결산 회상을 나눠 잰다.|

> **핵심 인사이트 · 조준을 바꾸면 구매 안내에 체력 막대가 겹친다.** [해석] 구매·선물 안내는 생존·출구·구조를 가리지 않는 빈 자리로 옮겨 본다. 한 판 한정 조건의 이해와 오선택을 함께 잰다.

<!-- page 061 -->

<a id="c15"></a>

### CHAPTER 15. 아트와 사운드 디자인

#### 낮과 밤에 같은 길을 알아보게 하는 것

![Q232 · 북극의 밤. 전조등은 전방을, 붉은 후미등은 차 뒤와 가장자리를 밝힌다.](figures/Q232.jpg) ![Q243 · 북극의 낮. 길의 윤곽 위로 구조 요청과 저연료가 동시에 뜬다.](figures/Q243.jpg)

![화면에서 읽은 낮·밤과 안내색 12개](figures/palette.svg)

[확인] 위 두 화면과 [모텔 피격](data/play_log.csv "Q134"), [열쇠](data/play_log.csv "Q141")에서 [12개 지점](data/palette.csv)의 가로·세로 5px 안 RGB 채널별 중앙값을 읽었다. 서로 다른 조명과 압축을 거친 참고색이다. 실제 원본 재질과 UI 색상 토큰은 [미확인]이다.

[해석] 밤에는 어두운 도로와 하늘 사이에 가로로 긴 전구와 헤드라이트가 길을 만든다. 낮에는 원경이 안개에 묻혀도 **가까운 차선과 표지의 명도 차이**가 남는다. 녹색은 구조 가능한 목표, 노랑은 손이 닿는 물건, 적색은 인물·차량의 위험으로 자주 쓰인다.

[해석] 같은 노랑을 열쇠와 체력 막대에 써도 원형 핀과 가로 막대로 구분할 수 있다. 반대로 붉은 연료 문구·피격 방향과 위험 원이 함께 보일 때는 원인을 분리하기 어렵다. 무채색 화면에서 각 위험의 위치와 종류를 맞히는 시간으로 확인할 만하다.

<!-- page 062 -->

#### 거리는 실루엣으로, 조작은 표면으로 읽는다

![Q78 · Haskins County 진입. 밤에는 차선과 전조등이 길을 보여 준다.](figures/Q78.jpg) ![Q81 · 하늘이 밝아지면서 도로와 눈의 색 차이가 줄어든다.](figures/Q81.jpg) ![Q84 · 햇빛이 도로 끝을 가린다. 길가 물체는 실루엣으로 구별된다.](figures/Q84.jpg)

|표현|근거|플레이에 미치는 영향 [해석]|
|---|---|---|
|캐릭터·적|[관찰] [각진 팔다리](https://static.allthings.how/wp-content/uploads/2026/12/road-to-area-51-starter-guide-494518507-30.webp), [붉은 눈과 머리 장비](https://static.allthings.how/wp-content/uploads/2026/12/road-to-area-51-upgrades-and-rescue-earl-6871515795-7.webp), [도로를 가로지른 다리](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2025s).|작은 인물은 얼굴과 모자가 역할을 전한다. 거인은 몸 전체를 보기 전에도 길을 막는 모양으로 구분된다.|
|차량·재질|[관찰] [목판·탄띠·드럼통](https://static.allthings.how/wp-content/uploads/2026/12/road-to-area-51-upgrades-and-rescue-earl-6871515795-14.webp), [마모된 레버와 안전 색띠](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-mountain-ending-lever-9ff05abf2.jpg), [광택 있는 검은 표면](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-mountain-ending-target-9e3da1361.jpg).|차량 뒤판의 식별점이 많아 위에서 보아도 총좌·연료·사람의 자리를 구분할 수 있다.|
|건축·자연|[관찰] [원반 연기와 울타리·홍학·기름통](https://static.allthings.how/wp-content/uploads/2026/12/road-to-area-51-selling-and-buying-items-9538220886-3.webp), [시장 표지](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-north-pole-towns-shops-shot-06-358e2126-wm-tr.jpg), [안개](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-north-pole-ending-shot-03-3b42a1db-wm-tr.jpg), [눈가루](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-north-pole-ending-shot-17-928dc183-wm-tr.jpg).|주택은 익숙한 물건으로 이동 동선을 나눈다. 겨울은 지형의 대비와 먼 위협을 알아볼 시간을 줄인다.|
|목표·안내|[관찰] [주유기 셋 중 노란 하나](https://static.allthings.how/wp-content/uploads/2026/12/road-to-area-51-starter-guide-494518507-8.webp), [초록 스캐너](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-mountain-ending-scan-fe9b5f3c2.jpg), [별 장식 문](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-north-pole-ending-shot-07-ef4a5fc2-wm-br.jpg).|먼 곳의 랜드마크 → 중간 안내선 → 가까운 외곽선으로 바뀐다. [큰 간판](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-north-pole-towns-shops-shot-01-9ce80e47-wm-tr.jpg)은 주행 시야를 가리기도 한다.|
|타격·상태|[관찰] [노란 구체와 막대](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-north-pole-ending-shot-10-e0988c40-wm-trf.jpg), [붉은 막대와 공중 형태](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-north-pole-ending-shot-11-1c50a207-wm-tr.jpg), [폭발](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=3495s)과 [명중색](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2565s).|형태 변화와 색이 겹쳐 다음 공격 시점을 예측하게 한다. 연기와 빨간 가장자리는 시야를 더 줄인다.|
|동작·연출|[확인] [연료가 흐르는 동작](data/play_log.csv "P59"). [관찰] [재장전](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2205s), [바깥에서 본 도약](https://www.youtube.com/watch?v=R1NAc-3X064&t=733s), [검은 띠](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4425s).|작은 손동작은 입력이 먹혔다는 확신을 준다. 시점 전환은 조작에서 관람으로 넘어가는 경계다.|

[미확인] 실제 폴리곤·머티리얼 슬롯 수, 애니메이션 길이와 타격 판정의 동기, 연기·빛의 생성 방식. 촬영 영상의 프레임만으로 제작 파일이나 엔진 설정을 단정하지 않았다. [기능별 제작 범위](data/assets.csv)

<!-- page 063 -->

#### 눈은 도로에 두고 구조 요청을 듣는다

[확인] 클라이언트 플레이 중 일부 구간의 시스템 출력을 직접 들었다. 아래는 화면으로 유추한 소리와 구분한 청취 노트다. 시점은 [실측 기록](data/play_log.csv)에 연결했다.

|상황|들린 소리와 함께 보인 화면|기능과 한계 [해석]|
|---|---|---|
|[일반 뉴스](data/play_log.csv "P30")|금속성 짧은 충격과 높아지는 바람 같은 소리 뒤 저음. 방송국이 흔들린다.|익숙한 뉴스 화면을 흔들어 화면 밖에서 다가올 위협을 예고한다.|
|[북극 뉴스](data/play_log.csv "Q177")|현장 카메라 뒤 약 4초에 두 목소리, 눈과 이상 현상에 대한 발화.|같은 도입 형식에서 겨울 장소와 문제가 바뀌었음을 알린다.|
|[폐품 +20](data/play_log.csv "P76")|렌치 아이콘과 제작 안내 옆으로 짧은 금속성 딸깍 소리.|입력 종료와 수량 보상을 한 순간에 준다. 소리 하나로 획득량은 모른다.|
|[모텔 전투](data/play_log.csv "Q133")|약 2초 안에 두 차례 휘두르는 소리, 둔탁한 타격, 낮은 신음.|공격 동작과 접촉을 구분하게 한다. 적별 음성인지와 적중 수는 미확인이다.|
|[출발](data/play_log.csv "Q234")·[Ruth](data/play_log.csv "Q243")|현·관악기처럼 들리는 리듬. 이후 약 9.5초 구간에서 바람 같은 바탕, 두 쌍의 신호와 무전 잡음, 여성 음성.|도로를 보면서도 사람의 요청임을 구분한다. 방향과 거리는 화면 상단에 있다.|
|[거인](data/play_log.csv "Q261")·[다운](data/play_log.csv "Q268")|저음이 불어나고 긁는 소리 뒤 타악. 쓰러진 뒤 약 13초간 충격과 금속성 잔향 네 차례.|직접 움직이지 못할 때도 외부의 위험이 진행 중임을 전한다.|
|[전멸 직전](data/play_log.csv "P128")|낮은 반주의 규칙적인 리듬과 현 같은 소리.|쓰러진 시점을 길게 체감할 수 있다. 별도 결과 보상음은 분리하지 못했다.|

> **핵심 인사이트 · 무전은 귀로 시작하고 진출로 선택은 눈으로 끝난다.** [해석] 신호와 목소리로 요청을 알아차릴 수 있어도 거리와 방향을 알려면 다시 화면을 봐야 한다. 음소거 때 같은 정보를 알아채는지 확인할 지점이다.

[미확인] 엔진 회전수에 따른 음높이, 경적과 충돌음, 총기별 발사음, 적의 개별 음성, 승리 징글, BGM 전환 규칙. 같은 도로에서 한 동작씩 반복하고 기기 믹스·거리·소리를 고정해야 한다. 위의 선후는 청취 구간 안의 관계이며 신호가 UI보다 몇 초 먼저 울렸다는 측정은 아니다.

<!-- page 064 -->

<a id="c16"></a>

## 5. 성장과 경제

### CHAPTER 08. 아이템과 파밍

#### 손에 든 물건, 가방 한 칸, 차량 연료의 차이

![Q43 · B에서 사체 $12와 추락지 파편 $80을 함께 넣은 뒤 가방은 2/5다.](figures/Q43.jpg) ![Q62 · 사체를 넣으면 가방에는 $80 물건만 남는다. 현금은 $50이다.](figures/Q62.jpg)

|단계|조작·변화|선택의 결과|
|---|---|---|
|식별|[확인] [추락지](data/play_log.csv "Q42")의 흰 윤곽과 매각액, 사체의 FUEL, 탄약의 E를 읽는다.|가격이 있어도 돈이 들어온 것은 아니다. 같은 표지라도 용도가 다르다.|
|획득|[확인] F 수납은 칸, 기름통 E는 단축바를 썼다. Q46 권총탄 +11 뒤에도 2/5였다.|서로 다른 보유 한도가 있다. [F FULL](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=915s)을 보고 폐품·탄약까지 포기할 이유는 적다.|
|운반|[관찰] [5/5 항아리](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1605s), [10/10 사체](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2445s)를 손에 들고 R·T 회전. [집 앞 매트리스](https://www.youtube.com/watch?v=TmrG56BQfaY&t=226s)에도 F·R·T가 뜬다.|가방 밖의 추가 수익과 공격·재탑승이 늦어질 위험을 맞바꾼다.|
|적재|[관찰] [짐칸 위에서 Z 추가](https://www.youtube.com/watch?v=TmrG56BQfaY&t=231s), [사체에 Z WELD](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2448s), [겹친 사체](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1965s), [홍학](https://static.allthings.how/wp-content/uploads/2026/12/road-to-area-51-selling-and-buying-items-9538220886-8.webp).|가방이 꽉 차도 [라디오의 E PLAY](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1618s)가 [STOP](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1619s)으로 바뀐다. 수납·작동·용접은 구분된다. 자동 매각은 미확인이다.|
|사용·판매|[확인] 짐칸 화로에서 F 투입. [관찰] [매입처](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=629s)에서 한 개와 전체 판매를 구분한다.|사라진 물건은 다음 장면의 연료나 잔액으로 검산해야 한다.|
|폐기·교체·손실|[관찰] [바닥 총과 SWAP](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2085s). [확인] P124 DOWN에서 1/5→0/5, 바닥 전리품·현금 $50.|교환·투하·다운이 모두 칸을 비울 수 있다. 자동 회수와 잔류시간은 미확인이다.|

> **핵심 인사이트 · 가방이 가득 찬 순간이 첫 번째 가격 비교 화면이다.** [해석] 값싼 물건을 빼고 무엇을 채울지, 손으로 하나 더 들지, 미리 급유해 자리를 낼지 고르게 한다.

<!-- page 035 -->

#### 사체 한 구로 실제로 얻은 것

![Q202 · 산타 모자를 쓴 BODY $12를 든 상태다. 탱크는 0%, 현금은 $50이다.](figures/Q202.jpg) ![Q204 · 같은 화로에 한 구를 넣은 뒤 33%와 현금 $50이 보인다.](figures/Q204.jpg)

[확인] C의 Q202→203→204에서 사체를 가방에서 꺼내 화로에 넣자 **가방은 1/5에서 0/5로 먼저 줄고 연료 표시는 나중에 33%가 됐다.** 처음과 끝 표본은 8.9초 차이다. 서버 처리 시간이나 고정 연출 길이는 아니다. 이때 잃은 것은 매각 후보 $12와 물건 한 개다.

##### 다섯 칸에 들어간 물건을 얼마로 볼까

[관찰] [한 가방](https://static.allthings.how/wp-content/uploads/2026/12/road-to-area-51-selling-and-buying-items-9538220886-13.webp)에 $80·$5·$5·$12·$12, 현금 $59, 탱크 53%가 함께 나왔다. 표시 합은 **$114**다. [추정] 전부 팔 수 있고 [매장 사례](https://allthings.how/road-to-area-51-selling-and-buying-items-at-elder-creek/)의 펌프 샷건 $144, [별도 가격표](https://roadtoarea-51.wiki/guides/items-and-prices/)의 여분 산탄 $42를 적용한 계산이다. 실제 구매를 재현한 값은 아니다.

|가정 [해석]|매각 수입|보유 현금|총 구매 뒤|여분 산탄까지 부족|
|---|---:|---:|---:|---:|
|다섯 개 전량 판매|$114|$173|$29|$13|
|사체 한 개 사용|$102|$161|$17|$25|
|사체 두 개 사용|$90|$149|$5|$37|
|전량 판매와 은화 $30 추가|$144|$203|$59|부족 없음 · $17 남음|

[해석] 첫 행에서 $5 하나를 $12로 바꾸면 $7 늘어도 산탄을 못 산다. 같은 한 칸을 [$80 합금](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=3585s)으로 바꾸면 $75 늘어난다. 다음 구매의 부족액을 넘기는 물건을 알아보는 순간이 파밍의 보상이다.

[미확인] 탱크 53%에서 사체 두 개를 모두 받을 수 있는지, 초과분 환급, 장치별 효율과 연료 1단위의 정의. 이 표에서 사체 사용은 판매 가능 목록에서 제외했다는 가정이다.

<!-- page 036 -->

#### 가방을 늘리면 몇 번 만에 본전을 찾는가

[관찰] Y10은 [0/5 가방](https://www.youtube.com/watch?v=TmrG56BQfaY&t=870s)을 확인한 뒤 [Hiking Pack −$120과 1/10](https://www.youtube.com/watch?v=TmrG56BQfaY&t=930s)을 보여 준다. 나중에 [가방에 든 열 물건](https://www.youtube.com/watch?v=TmrG56BQfaY&t=1770s)의 표시가는 $90·20·12·12·60·18·90·20·5·5다. [북극 가방 매대](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-north-pole-towns-shops-shot-03-0e329b96-wm-br.jpg)에도 5칸 확장이 보인다.

|표시값으로 계산한 한 번의 짐 [해석]|기본 5칸|확장 10칸|확장으로 더 가져온 몫|
|---|---:|---:|---:|
|비싼 물건부터 넣었을 때|90+90+60+20+20|열 개 모두|18+12+12+5+5|
|한 번의 매각 후보|$280|$332|$52|
|같은 짐 두 번|$560|$664|$104|
|같은 짐 세 번|$840|$996|$156|

[해석] **추가 다섯 칸으로 세 번을 실어야 이 화물 조합에서 구입비를 회수한다.** 손 운반·짐칸·팀원 여유가 없고 모두 팔 수 있을 때다. [다른 가방](https://www.youtube.com/watch?v=TmrG56BQfaY&t=3510s)의 여섯 물건이 $30·60·60·12·12·12라면 여섯 번째의 가치는 $12다. 남는 물건 하나만 쌓이면 열 번이 필요하다.

##### 수납을 늘리는 대신 무엇을 할 수 있나

- [관찰] [꽉 찬 가방](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=315s)과 [F FULL·E TAKE](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1425s)가 모두 보인다. 등짐 한도와 손·탄약·소모품의 한도가 다르다는 단서다.
- [관찰] [사체 열두 구](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=3135s)를 넣은 15칸에는 $5 물건 두 개와 구급약도 보인다. 읽을 수 있는 매각액만 $154다. 귀중품 한두 개가 이 금액을 넘기도 한다.
- [해석] 트럭과 매장이 가까우면 늘린 가방의 주된 가치는 추가 수입보다 **왕복과 빈손 조작을 줄이는 시간**이다. 같은 장소를 다시 오가고 동료까지 기다리면 이 반복은 비용이 된다.

[미확인] [4/20 가방](https://www.youtube.com/watch?v=0v7p-ffQ3Gk&t=3156s), 직업 Scavenger +5, 매장 가방, Big Backpack이 정확히 어떻게 합쳐지는지는 확인되지 않는다. 같은 캐릭터·길·장비로 각 조건을 하나씩 바꿔 복귀 횟수, 온전한 인도액과 동료의 대기를 비교해야 한다.

<!-- page 037 -->

#### 아이템 304행을 읽는 기준

[확인·관찰] [아이템 DB](data/items.csv)는 분류, 식별 단서, 기능과 수치, 획득 장소와 조건, 빈도·희귀도, 사는 값과 파는 값, 조작·소모·중첩·보관·연계·판단·근거를 **35개 열**로 구성했다. 후보까지 보존한 조사 범위다. 고유한 현행 드롭 수가 304개라는 뜻은 아니다.

|기능 묶음|대표 행과 실제 사용|비교할 때의 함정|
|---|---|---|
|재화·권리|IT001\~005 현금, 폐품, 스탬프, 눈송이, 부활. XP는 별도 성장 지표.|전리품 표시가와 즉시 쓰는 현금, 결산 수치와 계정 재고가 다르다.|
|잡동사니·귀중품|IT007 피아노, 008 주크박스, 009 합금, 046 랜턴. [홍학 두 개](https://static.allthings.how/wp-content/uploads/2026/12/road-to-area-51-selling-and-buying-items-9538220886.webp)는 각각 한 칸.|표시 RARE는 등급이다. 등급별 출현 확률은 모른다.|
|연료·생존|IT096 Gas Can, 097 구급약, 098 붕대, 099 Patch, 100 가방. [매대 대조](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=1529s).|통의 1/3이 세 번의 사용을 보증하지 않는다. 수리 도구와 수리 서비스도 구분한다.|
|식량·음료|IT294 Energy Drink에 [E TAKE](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1425s). 도감에 음식 이야기도 있다.|[미확인] 섭취 효과와 허기·갈증에 쓰이는 식량 체계. 동물 사체를 음식으로 일괄 분류하지 않았다.|
|공격·방어|근접 8, 일반 원거리 28, 탄약 6, 일반 방어구 4행에 별도 상품·시즌 변형. IT103 투구, IT111\~116 탄종.|IT168\~181은 무기 별칭·후보 14행이다. 다른 이름을 별도 무기 수로 합하지 않는다.|
|차량·상호작용|작업대 부품 17, 폐차·매대·밸브 등 환경 상호작용 19행. [흡유와 수색](https://static.allthings.how/wp-content/uploads/2026/12/road-to-area-51-classes-guide-2122441512-3.webp).|소유품과 사용하는 장소, 트럭에 고정되는 부품이 다르다.|
|임무·특수 도구|IT183 다이너마이트, 185 모텔 열쇠, 201 Rivet Gun, 203 순록 호루라기. [폭약 설치](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2535s).|Rivet Gun 획득은 [상자설](https://nerdschalk.com/road-to-area-51-mountain-ending/)과 [Roller 처치설](https://cixgaming.com/articles/road-to-area-51-endings/)이 달라 [미확인]이다.|

[해석] 우선순위로 한 번씩 나누면 직접 단서 47, 그 밖의 공식 등록 10, 외부 화면 85, 일반 공략 116, 변형·가칭 28, 독립성 보류 18행이다. 한 행 안에서도 필드별 신뢰도가 다르다. 빈도·중첩·정확한 가격이 없을 때 필요한 자료는 동일 버전의 반복 수색, 전체 매대와 구매 전후 화면이다.

<!-- page 038 -->

<a id="c09"></a>

### CHAPTER 11. 성장과 경제

#### 마을에서 바꾸는 것과 로비에 남는 것

![거래·차량·계정의 세 장부와 유료 진입점](figures/economy.svg)

|기간|성장을 느끼는 시점|초기화·보존을 판정한 범위|
|---|---|---|
|같은 교전|[관찰] [방어 40%](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=1554s)와 [소총 30/0](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=1559s). 장착 직후 바로 바뀐다.|[미확인] 같은 부위 방어구의 합산, 총 자체의 영구 강화·합성.|
|같은 차|[관찰] [강화 안내](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2745s), [92 MPH](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=3555s). [확인] [총좌 설치](data/play_log.csv "P105").|[추정] [작업대 개조](https://nerdschalk.com/road-to-area-51-workbench-upgrades/)와 [현금·폐품](https://9to5gaming.com/road-to-area-51-shop-guide/)은 판마다 다시 쌓는다.|
|다음 출발|[확인] [레벨·잔고](data/play_log.csv "Q148"), [구조 기록](data/play_log.csv "Q8"), [장착 직업](data/play_log.csv "Q3"). [관찰] [차고](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-snow-crawler-vehicles-shot-03-c52dc183-wm-tr.jpg), [추첨](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-polar-vault-crates-shot-10-fcc2b97e-wm-br.jpg).|[추정] 해금은 선택권을 늘린다. [미확인] 레벨 자체가 피해량을 올리는지와 미사용 부활권·선물의 이월 규칙.|

[확인] [공식 패스](https://apis.roblox.com/game-passes/v1/universes/10776816185/game-passes?passView=Full&pageSize=100)는 시작 현금과 스탬프 보너스를 구분한다. [선물용 상품](https://apis.roblox.com/developer-products/v2/universes/10776816185/developerproducts?limit=100)도 있다. [관찰] [CHIP IN](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=3765s)은 제작에 기여하는 표현이다. [미확인] 사용자끼리 가격을 정해 거래하는 기능, 현금·스탬프 송금, 선물 재판매는 양쪽 잔고와 거래 이력 없이는 판정하기 어렵다.

<!-- page 046 -->

#### 피아노와 주크박스가 가방 열 칸을 이겼다

[관찰] 터치 솔로 Z의 첫 마을과 4인 Y10의 마지막 마을에서 판매 직전과 직후의 가방·지갑을 대조했다. 중간에 다른 거래가 있는 구간은 장부를 나눴다.

|영상 시각|거래와 확인 방법|현재 구매력 [해석]|
|---|---|---|
|[10:20](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=620s)|가방 10/10을 비운 뒤 +$121, 잔액은 아직 $221. [4초 뒤](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=624s) $342.|한 칸당 $12.1. 알림과 지갑의 갱신 순서가 다르다.|
|[10:25](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=625s)\~[10:29](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=629s)|주점의 주크박스와 피아노 각 $90. 가방 2/10, 일괄 $180.|두 칸만 써도 직전 열 칸보다 **$59** 더 크다.|
|[10:35](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=635s)|다음 가게와 가방 0/10, 잔액 $522.|두 번째 거래만으로 첫 마을의 [등산 가방 가격](https://www.youtube.com/watch?v=TmrG56BQfaY&t=930s)을 넘는다.|
|[69:08](https://www.youtube.com/watch?v=TmrG56BQfaY&t=4148s)\~[69:15](https://www.youtube.com/watch?v=TmrG56BQfaY&t=4155s)|4인의 마지막 마을. 같은 두 물건 $90씩, [수입 $180과 0/15](https://www.youtube.com/watch?v=TmrG56BQfaY&t=4153s), 잔액 $526→706.|다른 마을과 다른 가방 크기에서도 두 물건의 판매액이 일치했다.|

##### 같은 현금을 어디에서 쓸 것인가

[추정] [북극 상점 자료](https://nerdschalk.com/road-to-area-51-north-pole-towns-shops/)에 나온 각 품목을 한 번씩 구매하는 조건이다. 다른 경로에서 관찰한 $180을 공통 예산으로 뒀다. 반복 인상분과 별도 수리는 제외했다.

|마을|연료통|구급약|붕대|폐품 12|합계|$180 대비|
|---|---:|---:|---:|---:|---:|---:|
|Snowbell|45|35|10|70|160|+20|
|Tinselwood|49|38|11|76|174|+6|
|Icicle Harbor|52|41|12|81|186|−6|

[해석] 같은 바구니가 **16.25%** 비싸진다. 먼저 사면 가격 이익과 그 구간에서 쓸 기회를 얻고, 나중에 사면 그동안 현장에서 주운 물건에 중복 지출할 위험을 줄인다. 같은 물건이 항상 같은 위치에서 다시 나오는지는 [미확인]이다.

[관찰] 일반 경로도 [$156](https://static.allthings.how/wp-content/uploads/2026/12/road-to-area-51-classes-guide-2122441512-14.webp)에서 [96.0×$1.04와 $56](https://static.allthings.how/wp-content/uploads/2026/12/road-to-area-51-classes-guide-2122441512-13.webp), 이후 [$52](https://static.allthings.how/wp-content/uploads/2026/12/road-to-area-51-classes-guide-2122441512-15.webp)를 보인다. 계산액 $99.84는 FILLING $100과 두 컷의 잔액 차이에 가깝다. [다른 펌프](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=3271s)에 +32 FUEL·−$51과 잔액 $0가 보인다. 고정 단가와 반올림 규칙은 미확인이다.

<!-- page 047 -->

#### 마지막 소총탄 20발의 가격은 거의 두 배다

![소총탄 일곱 묶음의 실지출 가격과 잔액 변화](figures/ammo.svg)

[관찰] [Timber Ridge](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=1441s)의 [총포상](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=1544s)에서 $1,415로 시작했다. [투구 $194와 총좌탄 두 묶음 $97·$102](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=1549s)을 사면 $1,022가 된다. [소방도끼 교체 $238](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=1554s), [돌격소총 $225](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=1559s) 다음 잔액은 **$559**다.

|구매|표시와 잔액 [관찰]|효율 [해석]|
|---|---|---|
|[소총탄 1\~2](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=1569s)|$53+$56 → $450. 다음 60→90.|처음 30발은 발당 약 $1.77.|
|[3\~6](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=1570s)|$58+$61+$64 → $267. $66 → $201.|누적 180발에 $358. 발당 약 $1.99.|
|[마지막 7](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=1571s)|$69 → $132. 180→200 FULL. **$71은 다음 표시가**다.|한도 때문에 실증가 20발. 발당 $3.45로 첫 묶음의 1.95배.|
|[산탄 2회](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=1576s)|$45+$48 → $39. 저격탄 5발 $68이 빨간색이다.|7번째 묶음을 건너뛰면 $108로 같은 저격탄까지 사고 $40이 남는다.|

[해석] **상한 근처에서 한 번 더 사는 행동은 다른 탄종을 포기하게 한다.** 다음 전투에서 쓸 무기에 따라 마지막 20발의 가치가 달라진다. 혼합 구매 때 나머지 가격이 같다는 가정이다.

[미확인] 인상률·초기화 시점·다른 이용자와의 공유 여부. [다른 거점](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=3705s)에서는 권총탄 150 FULL, 별도 소총탄 차감이 보인다. 한 매장의 일곱 가격을 전역 공식으로 늘리지 않았다. [거래 장부 12행 검산](data/shop_ledger.csv)

<!-- page 048 -->

#### 직업 22개가 바꾸는 첫 선택

![Q3 · 기본 Survivor 장착. Medic은 75 스탬프, 두 가지 속도 혜택과 회복품이 보인다.](figures/Q3.jpg) ![Q4 · Scavenger는 175다. 잔액 143에서 부족한 32를 버튼에 표시한다.](figures/Q4.jpg)

[확인] 로비에서 시작 직업과 일곱 직업의 가격을 읽었다. Speedster 이름은 다른 플레이어에게서 봤다. [관찰] Rocket Scientist도 공개 로비에 나온다. [추정] 나머지 숫자와 조건은 [클래스 공략](https://nerdschalk.com/road-to-area-51-classes/)·[대조표](https://road2area51.wiki/classes)와 [공식 신설 공지](https://www.roblox.com/events/261949649728963346)를 구분해 적용했다. [22행 근거·장비·행동 변화](data/classes.csv)

|자료 시기|스탬프 가격이 있는 17종|기타 5종·해금 조건|
|---|---|---|
|12월 초|75 Medic·Mechanic, 175 Scavenger·Firebug, 250 Hustler·Trucker·Sharpshooter·Tinfoil, 375 Vampire, 500 Juggernaut·Lazarus|Survivor 기본, Grey 일반 탈출|
|12/12 이후|400 Speedster, 750 Rocket Scientist|[추정] 로켓 발사와 달 진입에 연계|
|12/19 이후|750 Hotshot, 1,000 Foreman|Astronaut 달 결말|
|12/24 이후|1,500 Yeti, 1,000 Cowboy|Santa 북극 성공, Swordsman [추첨](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-polar-vault-crates-shot-10-fcc2b97e-wm-br.jpg)|

[해석] 17종 합은 8,275다. 첫 해금과 후반의 보전 속도가 다르다. **Medic**은 구급품 두 개와 빠른 구조로 당장 고비를 넘기고 **Scavenger**는 벽 너머 전리품과 가방 +5로 다음 정차를 줄인다. [추정] [Foreman](https://nerdschalk.com/road-to-area-51-classes/)이 하루 한 과제만 두 배로 한다면 [25·60·125 과제](https://nerdschalk.com/road-to-area-51-christmas-calendar-rewards/)를 각각 매일 완료할 때 추가 지급분만으로 1,000을 회수하려면 40·17·8일이 걸린다. 과제 고정·선택 가능 여부는 미확인이다.

<!-- page 049 -->

#### 실패가 해금까지의 거리를 얼마나 줄였나

![Q0 · 첫 복귀. 출석 첫날은 25 스탬프이며 계정 잔고는 143이다.](figures/Q0.jpg) ![Q13 · 개인 배지 4/71. 일괄 수령 +4 안에 First Mile +1이 포함된다.](figures/Q13.jpg)

[확인] 같은 계정으로 출석·배지 수령, 직업 구매, 결제 없이 세 판을 관찰했다. [해석] 마지막 두 열은 Scavenger 가격 175와 출석 첫날 25가 그대로 유효하다고 가정한 비교다.

|시점|LV|보유 스탬프|눈송이|175까지 부족|출석 후 잔액|
|---|---:|---:|---:|---:|---:|
|출발 전|3|138|0|37|163|
|[A 전멸 후](data/play_log.csv "P129")|4|143|10|32|168|
|[B 복귀 후](data/play_log.csv "Q148")|5|154|40|21|179|
|[C 전멸 후](data/play_log.csv "Q273")|5|164|70|11|189|

[해석] A 뒤 출석과 배지 전부를 더해도 **172**다. Thrall 4회 추가 처치로 [다음 문턱 +10](data/play_log.csv "Q11")을 받는다면 182로 7이 남는다. B 뒤에는 출석만 더해도 4가 남는다. C 뒤에도 배지만 받으면 168로 7이 모자란다. [미확인] B의 +11과 눈송이 증가분은 출처별로 나눌 수 없다.

[확인] [7일 출석](data/play_log.csv "Q0")의 스탬프 표시는 25·25·50·50·100으로 합이 250이다. 사이에 부활과 회복품이 낀다. [해석] **출석만으로도 초기 직업 가격 여러 개가 일주일 내의 목표가 된다.** 같은 사람이 매일 접속·수령해야 하며 첫날 가난한 신규 계정의 실제 소요 판수는 다를 수 있다.

<!-- page 050 -->

#### 완주 속도, 보상량, 성장 속도는 다르다

|상황·근거|MI · 분|스탬프|XP|구조 체크|
|---|---:|---:|---:|---:|
|[확인] [A 일반 실패](data/play_log.csv "P129")|1.1 · 10|5|179|0|
|[확인] [C 북극 실패](data/play_log.csv "Q270")|3.1 · 13|10|47|0|
|[관찰] [본선 빠른 판](https://www.youtube.com/watch?v=-plOgOd7hcw&t=1322s)|51.0 · 36|213|1,350|4|
|[관찰] [본선 협동](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4525s)|51.0 · 75|223|2,173|4|
|[관찰] [본선 장기전](https://www.youtube.com/watch?v=envX6I81sRc&t=1197s)|51.0 · 105|212|1,553|4|
|[관찰] [도심](https://www.youtube.com/watch?v=Yq6BoHsDaVA&t=1098s)|27.7 · 14|243|812|1|
|[관찰] [북극](https://www.youtube.com/watch?v=m0ImEoWfzhE&t=2336s)|51.0 · 38|440|1,688|4|
|[관찰] [북극 2X 표기](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-north-pole-ending-shot-20-540e1764-wm-tr.jpg)|51.0 · 86|860|1,565|4|

> **핵심 인사이트 · 같은 직업의 가격도 첫 완주 전후로 부담이 달라진다.** [관찰] 본선 성공 여섯 건 중 가장 적은 202개도 Scavenger의 175개를 넘는다. [추정] 0에서 시작해 실패 A의 +5만 반복하면 35회다. [해석] 초반에 자주 막히는 사람일수록 계정 과제와 출석을 발견하는 일이 중요해진다. [결산 13건과 B의 잔액 기록](data/run_results.csv)

[미확인] 거리·시간·처치·동료·계정 보너스의 분리 효과와 2X의 반영 순서. 36분 판은 105분 판과 스탬프가 한 개 차이다. 이를 속도 보너스나 고정 지급의 증거로 삼을 수 없다.

##### 시즌 차 한 대에 필요한 것

[관찰] [Snow Crawler](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-snow-crawler-vehicles-shot-02-74b6e530-wm-tr.jpg)는 눈송이 10,000, [일반 처치 상한 표기](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-snow-crawler-vehicles-shot-08-d8c09c8e-wm-bl.jpg)는 2,500, [Santa 1.5X](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-snow-crawler-vehicles-shot-09-527bfa9a-wm-tr.jpg)는 3,750이다. [룰렛 1회](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-polar-vault-crates-shot-11-6f8d4774-wm-br.jpg)는 500이다. [추정] 0에서 매번 상한을 채우고 다른 수입도 지출도 없다면 각각 4회와 3회가 필요하다. 일반 상한 네 번에 룰렛 한 번이면 9,500이다. 실제 완주 횟수와 다르다. [공지](https://www.roblox.com/events/261949649728963346)는 차량명을 Artic Crawler로 쓴다.

<!-- page 051 -->

<a id="c12"></a>

### CHAPTER 16. 밸런스와 난이도

#### 구매 직후 낮아지는 난도와 기지에서 바뀌는 규칙

![K의 상황 난도와 누적 준비를 읽은 상대 곡선](figures/balance.svg)

[해석] 상황 난도 1은 여유 있는 정비, 3은 운전·위험·목표의 동시 판단, 5는 다운 또는 실패가 가까운 복합 목표다. 누적 준비 1은 기본 상태, 3은 일부 장비·인력 확보, 5는 후반 장비와 여럿의 지원이다. **적 레벨과 플레이어 공격력을 직접 측정한 값은 아니다.** [K 열두 시점의 근거](data/experience_curve.csv)

|구간|공급과 위협의 변화 [관찰]|우선할 판단 [해석]|
|---|---|---|
|출발·첫 마을|[농장 접근 적](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=615s) → [방어 10%·$37](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=825s). 가방은 작고 첫 제작이 열린다.|익숙한 탄종과 돌아올 연료부터 확보한다. 첫 사수 없는 총좌는 쓸 시점을 따로 배워야 한다.|
|모텔·열차|[무전·연료·진출로](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1305s)와 [다운](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1875s). 열차 직전 지붕 탄이 비었다.|상시 방어를 한 무기에만 맡기지 않는다. 하차할 때 엄호와 재탑승 순서를 정한다.|
|재정비·거인|[방어 40%·$85](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2775s) 뒤 [대형 위협](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=3495s).|용량·장갑 투자와 다음 도보 구간의 개인 장비를 함께 본다.|
|기지·결전|[해킹 88%·0/19](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4245s), [침수 중 소총탄 보급](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4455s).|차체 투자의 효용이 줄어든다. 발판·탄약 위치를 알고 있어야 이미 준비한 무기를 살린다.|

[미확인] 적 수와 강도, 전리품 공급이 거리에 비례한다는 자료는 없다. 거점과 보스, 개인 잔탄이 어긋나는 시점이 난도를 끌어올린다는 해석이다.

<!-- page 065 -->

#### 강한 능력이 실제로 앞당기는 것은 무엇인가

[추정] [클래스 공략](https://roadtoarea51.net/classes/)과 [직업별 설명](https://nerdschalk.com/road-to-area-51-classes/)의 효과가 그대로 적용된다는 조건을 뒀다. [획득 근거와 확인할 예외](data/classes.csv)를 각 직업에 붙였다. 아래 산술은 **특정 전략이 강해지는 경계**를 찾는 용도다.

![초반 폐품 20으로 기본 조합과 Mechanic 공략 가정을 대조](figures/perk.svg)

|후보|비교한 두 상태|과도해지는 조건과 제약 [해석]|
|---|---|---|
|Mechanic|일반은 [폐품 20](data/play_log.csv "P76")으로 첫 장치 하나. 시작 +25, 25% 할인이라면 45에서 15씩 두 장치를 만든 뒤에도 15가 남는다.|첫 전투 전에 두 역할을 열 수 있다. [후반에는 남는다는 평가](https://robloxden.com/game-codes/road-to-area-51/guides/the-best-classes-in-road-to-area-51-tier-list)와 양립한다.|
|Hustler|[$114 전량](https://static.allthings.how/wp-content/uploads/2026/12/road-to-area-51-selling-and-buying-items-9538220886-13.webp)에 1.5배가 붙으면 $171. 시작 $100까지 합쳐 일반 대비 +$157.|첫 샷건 $144 한 자루의 차이다. 사체·업적품 예외와 가격 반올림은 미확인이다.|
|Trucker · Speedster|같은 거리에서 소비를 1로 두고 30% 절약 대 20% 증가를 적용하면, 같은 탱크의 거리 비는 1.2÷0.7 ≈ 1.71이다.|연료가 거리에 비례한다는 가정이 깨지면 결과도 바뀐다. 빠른 도착이 시간 비례 소비를 상쇄할 수 있다.|
|Lazarus · Santa|[추정] 판당 자력 복귀 1회와 [관찰] [1.5X Santa](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-snow-crawler-vehicles-shot-09-527bfa9a-wm-tr.jpg) 표기.|솔로 전멸을 한 번 피하거나 시즌 목표에 먼저 닿는다. 부활 고갈과 시즌 종료 후 효용은 다르다.|

[해석] 가장 먼저 대조할 대상은 **Hustler의 초기 구매력**이다. 첫 마을을 지난 동일 가방 인벤토리·잔금으로 총과 호환 탄약, 다음 급유가 모두 가능한지를 본다. 이점이 매장마다 누적되면 다른 역할의 가격 제약을 통째로 넘을 수 있다.

[미확인] 주행 원자료 없이 특정 직업이 승률을 지배한다고 결론내릴 수 없다. 클래스 없이도 달성 가능한 진행 구간, 숙련자 선택 편향과 낮밤을 나눠야 한다.

<!-- page 066 -->

#### 부품을 살 때 놓치기 쉬운 두 번째 비용

[확인] [폐품 가격표](data/play_log.csv "P65")와 [총좌 뒤 지붕 총좌 45](data/play_log.csv "P107"). [추정] [후속 비용](https://nerdschalk.com/road-to-area-51-workbench-upgrades/)을 붙여 **할인 없이 모든 선행을 사는 경로**를 비교했다. 개별 마을 잠금은 추가 제약이다.

|어디에 쓰나|조건을 적용한 폐품 합|포기하게 되는 것 [해석]|
|---|---|---|
|용량·지붕|25+40 = **65**와 20+45 = **65**|같은 비용이 운행 여유 또는 두 번째 사격 위치로 바뀐다. 용량을 사도 연료는 따로다.|
|자동화|65+120+180 = **365**|사수의 시간을 덜 쓰는 대신 무인 총좌까지 재료를 모아야 한다. 도중 탄 소모가 변수가 된다.|
|속도·후방|35+70 = **105**와 40+75 = **115**|도약 접근 속도와 추가 적재·사격 위치. 수색 안 하고 달릴 때 후자의 가치가 떨어진다.|
|방어·가시|90+130 = **220**|승무원 보호가 도보 결전까지 이어지는지 미확인이다.|
|로드킬|[55짜리 Ram](https://www.youtube.com/watch?v=-plOgOd7hcw&t=670s)에 [처치당 2](data/play_log.csv "P96")라면 28회, 전면 20도 들면 38회. Grinder 160까지 사면 235다.|28·38은 Ram까지의 본전이다. Grinder까지 동시에 폐품을 주는지 모른다. 보상을 위해 위험한 방향으로 꺾는 비용도 있다.|

##### 총좌 탄약을 돈과 폐품 중 어느 쪽으로 사야 할까

[관찰] [작업대](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=3765s)는 폐품 20에 150발이다. [추정] [총포상 150발 $90\~125](https://road2area51.wiki/weapons), [폐품 12개 $87](https://road2area51.wiki/truck-upgrades)을 가정한다. 이미 8개가 있으면 현금은 $87만 추가해도 된다. 0개일 때 두 묶음이 같은 값이면 $174를 써야 하고 4개가 남는다.

[해석] 기존 8개의 용도가 없다면 제작이 유리하다. 하지만 $90 매입과 비교할 때 8개를 잃는 대가로 아낀 돈은 **$3**뿐이다. 다음 개조가 8개 때문에 늦어지면 차라리 탄을 사는 쪽이 낫다.

<!-- page 067 -->

#### 어려움이 억울함으로 바뀌는 경계

![Q101 · 고갈 뒤 00 MPH로 멈췄다. 도로 너머는 흐리다.](figures/Q101.jpg) ![Q102 · W 입력 뒤 13 MPH로 이동했다.](figures/Q102.jpg) ![Q106 · 차에서 나와 바라본 짐칸. 권총은 15/11, 폐품은 0이다.](figures/Q106.jpg)

|판정하고 싶은 주장|반례·비교 근거|판정과 대조 조건|
|---|---|---|
|숙련자는 모든 구조를 마친다|[관찰] [LV101과 직업](https://www.youtube.com/watch?v=Yq6BoHsDaVA&t=90s) → [Top Dog](https://www.youtube.com/watch?v=Yq6BoHsDaVA&t=110s) → [Dusty 무전](https://www.youtube.com/watch?v=Yq6BoHsDaVA&t=506s) → [14분 도심 결산과 Ruth만 체크](https://www.youtube.com/watch?v=Yq6BoHsDaVA&t=1098s).|[해석] 완주 속도가 목표면 구조를 포기할 수 있다. 한 명만 필요한 최소 조건을 입증하지는 않는다.|
|차량 속도만 높이면 해결된다|[관찰] [102 MPH와 Harvester](https://www.youtube.com/watch?v=Yq6BoHsDaVA&t=662s) 뒤 [Mothman과 황색 체력](https://www.youtube.com/watch?v=Yq6BoHsDaVA&t=772s). [77 대 요구 90](https://www.youtube.com/watch?v=R1NAc-3X064&t=753s) 안내는 추락 뒤 보였다.|[해석] 가속의 이점과 위험을 피하는 능력은 다르다. 요구 속도가 선택 전에 보이는지를 확인해야 한다.|
|보급이 바닥나면 끝이다|[관찰] [0](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2145s) → [516](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2805s) → [추격전 ∞](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4005s). [LMG 21/0](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4365s) 후 [소총탄 추가](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4395s).|[미확인] 같은 총인지·전용 구역 혜택인지. 고갈 시점과 다음 보급점 사이의 노출 시간을 잰다.|
|둘이면 난도가 반이 된다|[관찰] [8/20](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-north-pole-ending-shot-05-431b1308-wm-tr.jpg)·[22/22](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-north-pole-ending-shot-06-bdcdba40-wm-tl.jpg)·[13/25](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-snow-crawler-vehicles-shot-09-527bfa9a-wm-tr.jpg). [추정] [솔로 네 방](https://nerdschalk.com/mecha-santa-home-for-christmas-ending/) 20+22+18+25 = 85, [2인 자료](https://cixgaming.com/articles/road-to-area-51-north-pole/) 26+28+23+33 = 110.|목표 합이 29.4% 다르다. 방명·장비·버전이 달라 인원별 배수는 미확인이다.|
|운으로만 실패한다|[확인] 출발 옆 권총탄이 [+7](data/play_log.csv "P80")과 [+11](data/play_log.csv "Q46")로 달랐다. A는 후방 위협, B는 열쇠 앞 교전, C는 전환 중 쓰러졌다.|[해석] 자원 차이와 행동 차이가 섞였다. 전투 전에 쓸 수 있던 탄수와 실제 명중 여부를 나눠야 한다.|

> **핵심 인사이트 · 패배한 뒤에도 무엇을 달리할지 모를 때 같은 실패가 반복될 수 있다.** [해석] 신규 이용자의 첫 저연료 경고, 무장 전환, 진출로 선택 직전과 직후를 비교한다. 사유를 알려 줘도 재도전 결과가 같으면 적 배치와 자원량을 다음 순서로 검토한다.

<!-- page 068 -->

<a id="c17"></a>

## 6. 수익화

### CHAPTER 19. 수익화와 사업 모델

#### 가격표에는 451개가 있다. 무엇을 세었나

![판매 플래그가 켜진 등록 439건의 Robux 가격대](figures/pricebands.svg)

[확인] 2026년 12월 30일 UTC에 Universe 10776816185의 [패스](https://apis.roblox.com/game-passes/v1/universes/10776816185/game-passes?passView=Full&pageSize=100)와 [개발자 상품](https://apis.roblox.com/developer-products/v2/universes/10776816185/developerproducts?limit=100)을 조회했다. 개발자 상품의 다음 페이지 커서를 따라 다섯 페이지를 모두 집계했다. [상품별 36열](data/monetization.csv)은 기능·가격·효력·동기·노출·영향·ID·화면 근거를 담았다.

|공식 목록|등록|판매 플래그 참|거짓·가격 공란|
|---|---:|---:|---:|
|게임패스|8|3|5|
|일반 개발자 상품|252|249|3|
|선물용 개발자 상품|191|187|4|
|합계|451|439|12|

[확인] 판매 플래그가 참인 비선물 252건은 패스 3개와 일반 개발자 상품 249개다. 등록가 중앙값은 999, 선물용은 1,999 Robux다. [해석] 일반 개발자 상품에 전차 74, 공기부양정 39, 경주차 34, 비행 썰매 1을 식별했다. **차체별 외형이 가격표의 대표값을 끌어올린다.** 차종이 불명확한 외형 32개도 따로 있다.

[미확인] 439개가 동시에 보이는지, 계정마다 살 수 있는지, 전용 구독이 있는지. 공란은 무료가 아니다. 등록 개수와 중앙값으로 구매 수, 1인 지출, 매출, ARPU와 전환율을 추산하지 않았다.

<!-- page 078 -->

#### 처음과 마지막에 서로 다른 것을 판다

[확인] 아래는 12월 30일 등록가와 설명이다. 가격 단위는 Robux다. [해석] 오른쪽은 구매 이유와 경험 변화다. 실제 지급과 구매 승인 절차는 [미확인]이다.

|상품|가격과 지속|왜 이때 필요한가|
|---|---|---|
|[Big Backpack](https://apis.roblox.com/game-passes/v1/universes/10776816185/game-passes?passView=Full&pageSize=100)|79 · 착용 가방 위에 매 판 +5|수색 후 돌아오는 횟수를 줄인다. 직업·매대 가방과의 전체 상한은 불명이다.|
|[Pro Pack](https://apis.roblox.com/game-passes/v1/universes/10776816185/game-passes?passView=Full&pageSize=100)|199 · 매 판 $500 추가, 샷건·산탄 32, 구급약·기름통 둘·추가 탄|출발 전에 보급과 초반 교전 준비를 끝낸다. 첫 판매의 비중이 준다.|
|[VIP](https://apis.roblox.com/game-passes/v1/universes/10776816185/game-passes?passView=Full&pageSize=100)|399 · 금색 이름·차·트레일러·깃발·시작 장비, 스탬프 +10%|눈에 띄는 지위와 반복할수록 쌓이는 성장 이득을 묶었다.|
|[Starter Pack](https://apis.roblox.com/developer-products/v1/developer-products/3734514472/details)|49 · 1회 구매, 부활 1회·스탬프 100개와 다음 두 판에 펌프 샷건|첫 실패와 직업 해금에 함께 답한다. [100개 단독 71](https://apis.roblox.com/developer-products/v1/developer-products/3737195127/details)보다 22 낮다.|
|[보급 상자](https://apis.roblox.com/developer-products/v1/developer-products/3737977333/details)·[총좌 탄약](https://apis.roblox.com/developer-products/v1/developer-products/3737947825/details)·[Mega](https://apis.roblox.com/developer-products/v1/developer-products/3737977315/details)|19·19·79 · 다음 판용. 미니건 탄약은 로비 방문당 3회 문구|출발 전 준비가 줄어든다. Mega에는 현금 $300도 있다.|
|[다음 판 샷건](https://apis.roblox.com/developer-products/v1/developer-products/3737977239/details)과 [영구 지급](https://apis.roblox.com/developer-products/v1/developer-products/3735986910/details)|29·99 · 각각 샷건과 산탄 24발|3회 87, 4회 116. 네 번째부터 영구형이 싸다. 비활성 패스 Shotgun은 별개다.|
|[광선총](https://apis.roblox.com/developer-products/v1/developer-products/3738791591/details)·[AK47](https://apis.roblox.com/developer-products/v1/developer-products/3738710502/details)·[미니건](https://apis.roblox.com/developer-products/v1/developer-products/3738779448/details)|79·99·199 · 이번 판만. 50·100·300발|출발 직후 화력을 얻는다. 미니건은 이후 소총탄을 쓴다.|
|[세이버](https://apis.roblox.com/developer-products/v1/developer-products/3740690106/details)·[4연장](https://apis.roblox.com/developer-products/v1/developer-products/3740690121/details)·[레일건](https://apis.roblox.com/developer-products/v1/developer-products/3740690085/details)|99·129·149 · 이번 판만|탄약 없는 근접 무기와 동시 4발·충격 폭발탄이 판 안의 대응 선택을 바꾼다.|
|[본인](https://apis.roblox.com/developer-products/v1/developer-products/3731747547/details)·[동료](https://apis.roblox.com/developer-products/v1/developer-products/3736019422/details)·[사망 동료](https://apis.roblox.com/developer-products/v1/developer-products/3736019425/details)|45·45·67 · 해당 복귀 1회|이번 판에 들인 시간과 팀의 대기를 줄일 기회다.|
|[둘](https://apis.roblox.com/developer-products/v1/developer-products/3736239519/details)·[셋](https://apis.roblox.com/developer-products/v1/developer-products/3736239523/details)·[넷](https://apis.roblox.com/developer-products/v1/developer-products/3736239525/details)·[전원](https://apis.roblox.com/developer-products/v1/developer-products/3734416824/details)|129·189·249·200 · 해당 복귀|전원과 x4의 노출 조건이 불명이다. 단순 묶음 할인을 가정할 수 없다.|

<!-- page 079 -->

#### 기간과 재고가 겹치는 로비

|거래|등록 가격 · 제공 범위 [확인]|경험 변화 [해석]|
|---|---|---|
|[미완료 과제 교체](https://apis.roblox.com/developer-products/v1/developer-products/3747054685/details)·달력|교체 19. 하루 복구는 49\~299의 등록 6개, 전체 499. [그날 49·499](data/play_log.csv "P4").|포기한 과제나 놓친 날에 다시 접근한다. 복구 가격이 매번 오르는지는 미확인이다.|
|[Snowman](https://apis.roblox.com/developer-products/v1/developer-products/3749942627/details)·[Elf](https://apis.roblox.com/developer-products/v1/developer-products/3750591554/details)|199·599. 계정당 1회. 각 트럭과 매 판 권총 또는 샷건, 부활 1·3회. Elf에 스탬프 200.|사라지는 복구 자원과 남는 시작 혜택이 한 가격이다.|
|[Yeti](https://apis.roblox.com/developer-products/v1/developer-products/3749942504/details)·[Sleigh](https://apis.roblox.com/developer-products/v1/developer-products/3751161449/details)|1,299·3,999. 각 Yeti Truck·Jet Sleigh, Yeti·Cowboy, 부활 5·10회와 스탬프 500·1천.|차를 전시하고 직업을 먼저 쓴다. 해당 직업은 스탬프 경로도 보고됐다.|
|[전차](https://apis.roblox.com/developer-products/v1/developer-products/3745116555/details)·[경주차](https://apis.roblox.com/developer-products/v1/developer-products/3741811143/details)·[공기부양정](https://apis.roblox.com/developer-products/v1/developer-products/3751316714/details)|999·1,999·3,499 사례. 영구 소유 설명. Tailfin에는 두 좌석·미사일 포탑·전용 트레일러가 있다.|외형과 이동·무장 차이가 묶인다. 도색마다 별도 성능이 있는지는 미확인이다.|

[확인] [복귀](data/play_log.csv "Q0") 당시 1주 한정 두 간판에 211/250·155/199가 보였다. [북극 파티 선택](data/play_log.csv "Q166") 옆에는 Sleigh 3,999와 1D 14H가 붙었다. [북극 복귀](data/play_log.csv "Q273") 때 Yeti 1,299와 1D 13H, 두 간판에는 209/250·154/199가 보였다.

[미확인] 재입장 후 같은 재고 서버, 같은 상품과 같은 집계 시점인지 알 수 없다. 표시 차이를 판매 수량으로 바꾸지 않았다. [관찰] [Blaster Tank 999](https://www.youtube.com/watch?v=Yq6BoHsDaVA&t=90s)와 [Terraformer 1,999](https://www.youtube.com/watch?v=k5IcI-ZRglQ&t=2219s)도 별개 시점이다.

##### 같은 예산이라면 사라지는 것부터 비교한다

[해석] 199 Robux라면 [미니건](https://apis.roblox.com/developer-products/v1/developer-products/3738779448/details)으로 당장 한 판의 화력을 사거나, [Pro](https://apis.roblox.com/game-passes/v1/universes/10776816185/game-passes?passView=Full&pageSize=100)로 이후 출발의 짐을 마련할 수 있다. 다른 선택은 45씩 개인 부활 네 번과 19짜리 과제 교체 한 번이다. 합계는 199다. 반복 구매가 가능하고 등록가가 적용된다고 가정한 **기회비용**이다. 실제 구매나 판매량을 뜻하지 않는다.

> **핵심 인사이트 · 반복 효과, 이번 판 효과, 소모 횟수를 구분해야 가격이 보인다.** [해석] 미니건과 Pro는 모두 199다. 전자는 이번 판의 우위, 후자는 다음 판들까지의 보급 우위다.

<!-- page 080 -->

#### 같은 상품에서 세 가격을 읽는 법

![Q6 · 12월 30일 충전 화면. 왼쪽부터 60\~4,500개, 49\~1,999 Robux다.](figures/Q6.jpg) ![Q220 · 북극 출발지. 세 무기의 이번 판 가격과 시작 탄 수를 안내한다.](figures/Q220.jpg)

|표본|확인한 표시가 · Robux|어디까지 비교할 수 있나|
|---|---|---|
|직접 15종|[확인] 충전 6, 시즌 광고 3, 마당 3, 부활과 달력 2종.|각각 대응 등록가와 일치. 실제 결제창 ID까지 대조하지 않았다.|
|기사 24종|[관찰] [충전 화면](https://static.allthings.how/wp-content/uploads/2026/12/road-to-area-51-classes-and-vehicles-63353307-7.webp), [상자](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-polar-vault-crates-shot-09-c13a366e-wm-br.jpg) 등. 표시가÷등록가 중앙값 **39.87%**, 23종은 38\~41% 구간이다.|나머지 Snow Drop 1회는 19÷39. 이 비율을 특정 국가의 할인율로 볼 수 없다.|
|영상 교차|[관찰] 미니건은 [기사 79](https://static.allthings.how/wp-content/uploads/2026/12/road-to-area-51-upgrades-and-rescue-earl-6871515795.webp), [협동 199](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=165s), [직접 199](data/play_log.csv "Q220"). 입문 팩은 [16](https://www.youtube.com/watch?v=Gn14VWUBHJk&t=2s), [19](https://static.allthings.how/wp-content/uploads/2026/12/road-to-area-51-classes-and-vehicles-63353307-1.webp), [49](https://www.youtube.com/watch?v=-plOgOd7hcw&t=0s).|외부 총 28종과 직접 15종 중 11종이 겹쳐 **중복 없는 게임 내 표시 32종**이다.|

[확인] Q6의 여섯 팩은 60·150·325·700·1,800·4,500개에 각각 49·99·199·399·899·1,999다. **1 Robux당 1.224→2.251개**, 상대 차이 83.84%로 BEST +84%와 맞는다. 일반 충전 등록은 24종이다.

[추정] [Roblox 지역별 가격](https://create.roblox.com/docs/production/monetization/regional-pricing)은 가능한 설명 중 하나다. [미확인] 국가·할인·계정·노출 시각을 고정하지 못했다. 등록가와 차감액은 다른 질문이다.

<!-- page 081 -->

#### 상단 당첨과 원하는 상품 획득은 다르다

[관찰] [Polar Vault](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-polar-vault-crates-shot-10-fcc2b97e-wm-br.jpg)는 600 스탬프 또는 1·3·10회 39·109·339 Robux, 상단 진입 8%, 보장까지 10회를 표시한다. [확인] [1회](https://apis.roblox.com/developer-products/v1/developer-products/3750143350/details)·[3회](https://apis.roblox.com/developer-products/v1/developer-products/3750143372/details)·[10회](https://apis.roblox.com/developer-products/v1/developer-products/3750143661/details) 등록가는 99·269·849다.

|상단에 들어간 뒤의 후보|상단 내 표기 [관찰]|일반 1회의 결합 확률 [추정]|
|---|---:|---:|
|Swordsman|49.9%|3.992%|
|Holly and Jolly|45%|3.6%|
|Tankenbaum|3%|0.24%|
|Northbound|2%|0.16%|
|Jet Sleigh|0.1%|0.008%|

[추정] 일반 시도에서 상단 진입을 먼저 판정하고 그 안의 확률이 표와 같다고 두었다. 3.6%의 역수 약 27.78은 [쌍권총 당첨 화면 1 IN 28](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-polar-vault-crates-shot-12-8ba64388-wm-br.jpg)과 맞는다. [미확인] 보장 카운터 초기화, 중복 보상, 보장 회차 안의 조건부 확률. 10회를 사면 특정 직업을 얻는다는 뜻으로 읽을 수 없다.

[관찰] [Snow Drop](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-polar-vault-crates-shot-09-c13a366e-wm-br.jpg)은 100 스탬프와 1·3·10회 19·39·119, 상단 5%, 보장까지 15회다. 상단 84.8·15·0.2·0.05%는 합이 100.05%다. [다른 화면](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-polar-vault-crates-shot-04-0539a947-wm-br.jpg)의 하단 삽은 1%로 앞선 4%와 다르다. [미확인] 반올림·버전·다른 화면 상태 중 원인은 불명이다.

[해석] 2,960 스탬프 잔고에서 600씩만 내면 네 번 뒤 560이 남아 다섯 번째까지 40이 부족하다. [별도 룰렛](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-polar-vault-crates-shot-11-6f8d4774-wm-br.jpg)은 눈송이 500 또는 1·5회 표시가 19·79다. 등록은 [49](https://apis.roblox.com/developer-products/v1/developer-products/3746973506/details)·[199](https://apis.roblox.com/developer-products/v1/developer-products/3746973901/details)다. 구매 전에는 **어떤 재화가 얼마나 남고 무엇을 보장하는지**를 같은 화면에서 이해할 수 있어야 한다.

<!-- page 082 -->

#### 무료로 얻을 수 있어도 출발선은 달라진다

![Q144 · 일반 B에서 20초, 45 Robux.](figures/Q144.jpg) ![Q146 · 10초가 남았어도 가격은 같다.](figures/Q146.jpg) ![Q268 · 북극 C에서도 남은 시간 1초에 같은 숫자가 보인다.](figures/Q268.jpg)

[해석] **전투력·진도·실패 복구를 유료로 앞당길 수 있다.** 협동 PvE에서 Pay to Win을 ‘돈으로 성공 조건을 바꿀 실질적 우위를 얻는가’로 정의하면 해당한다. [미확인] 결말에 유료 상품이 필수인지, 결제로 승리를 보장하는지, 집단별 승률 차이와 실제 무과금 완주자 비율.

[관찰] [73분·51마일 터치 솔로](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=4433s)의 [제작자 답글](https://www.youtube.com/watch?v=nSRi2c6h_PI&lc=UgzQy4abFYzqpro6EyJ4AaABAg.AedRI5KgM60AefB3u-jndT)에 따르면 사용 직업은 기본 Survivor다. [미확인] 패스와 소모품 구매 이력. 기본 직업으로 깬 사례와 무결제 완주를 구별한다.

|조건|무료 경로·지출하지 않은 경험|유료로 달라지는 지점과 비용|
|---|---|---|
|시작 화력|[확인] [$50·배트·권총](data/play_log.csv "P39"), [현장 보급](data/play_log.csv "P80"). [관찰] [현장 무기 교환](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2085s).|[확인] [Pro](https://apis.roblox.com/game-passes/v1/universes/10776816185/game-passes?passView=Full&pageSize=100)의 추가 현금은 $500. [추정] [샷건 $144](https://allthings.how/road-to-area-51-selling-and-buying-items-at-elder-creek/)를 적용하면 세 자루 값과 $68이다. [해석] 첫 거래가 덜 중요해질 수 있다.|
|실수 복구|[확인] [3일 차 무료 부활 안내](data/play_log.csv "Q0"). [관찰] [NPC 접근](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1870s) 뒤 [구조](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1885s).|[확인] [1초에도 45](data/play_log.csv "Q268"). [해석] 시간 압박 속에서 NPC 구조를 기다릴 근거를 놓칠 수 있다.|
|장기 해금|[확인] [세 판 뒤 164](data/play_log.csv "Q273")와 [직업 175](data/play_log.csv "Q4"). 수령하지 않은 과제도 남는다.|[해석] [60개 충전](data/play_log.csv "Q6")은 11개 부족을 당장 채우지만, 당일 출석으로도 넘길 수 있다.|
|소셜|[관찰] [동료의 차 강화](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2745s)와 [구조 합류](https://www.youtube.com/watch?v=NWm38NbYiUw&t=1053s).|[해석] 선물과 강한 사수가 팀을 돕는다. 다른 사람이 첫 표적과 구매 결정을 경험할 시간을 줄이기도 한다.|

[해석] 반복 보급·선물·계절 외형은 서로 다른 시점에 수요를 만든다. 장기 위험은 영구 장비가 수색의 의미를 없애고 확률 보상과 기간 표기가 이해를 넘어서기 쉬운 점이다. **구조 예고 중에는 상태를 가격보다 크게 알리는 실험**을 우선한다. 생존·취소·같은 파티의 재도전과 장기 만족을 함께 본다.

[미확인] 구매 후 만족도·수익성·상품별 매출은 결제 영수증 집계와 구매 전후의 계정 행동 대조가 필요하다. 직접 결제하거나 무료 보상을 수령하지 않았다.

<!-- page 083 -->

<a id="c20"></a>

## 7. 유저 이해

### CHAPTER 17. 유저 심리와 리텐션

#### 끝까지 버틴 장면에서 피로와 재미가 함께 오른다

![K의 열두 장면에서 예상한 여섯 감정의 상대 곡선](figures/emotion.svg)

[해석] [협동 장편](https://www.youtube.com/watch?v=N8t2__5-Cjw)의 열두 장면을 고르고 부담·선택·성과를 근거로 여섯 감정을 1\~5의 순서로 평가했다. 1은 약함, 3은 중간, 5는 강함이다. [숫자와 장면 링크](data/experience_curve.csv)는 분석자의 예측이다. 당사자의 응답이나 생체 신호와 구분한다.

- **[다운](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1875s)**에서 긴장은 크지만 직접 조작을 잃어 재미를 최고로 놓지 않았다. 살아날 수 있다는 징후가 기대를 유지한다.
- **[재정비](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2775s)**에서는 방어를 올린 보람과 또 상점을 돌고 있다는 지루함이 공존한다. **[보라색 단계](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4455s)**에서는 새로운 위험과 누적된 피로가 함께 정점이다.
- [미확인] 실제 감정과 피로는 초행·숙련·솔로·동승자를 따로 모집해 장면 회상과 행동 로그를 대조해야 한다. 빠른 완주를 원하는 사람은 상점에서 반대로 느낄 수 있다.

<!-- page 069 -->

#### 세 번의 짧은 보상과 한 번의 긴 기다림

|심리 [해석]|실제 자극|어떤 선택이 달라지는가 [해석]|
|---|---|---|
|즉각 보상·진척|[확인] [폐품 +20과 20/20](data/play_log.csv "P76"), [배트 2/5와 2/15](data/play_log.csv "Q134").|같은 성공을 재료와 과제의 언어로 보여 줘 다음 한 번을 유도한다.|
|불확실성·탐험|[확인] [탄 +7](data/play_log.csv "P80")과 [+11](data/play_log.csv "Q46"). [관찰] [금고 단서](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=3285s).|무엇이 나올지 몰라 건물을 하나 더 볼 이유가 생긴다. 난수 보상 확률은 미확인이다.|
|수집·성장·해금|[확인] [이름이 가려진 카드](data/play_log.csv "Q12"), [부족한 32](data/play_log.csv "Q4").|보지 못한 적과 다음 직업을 구체적인 과제로 바꾼다.|
|지연 보상·협동|[관찰] [동료 탑승](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=675s) 뒤 [역으로 구조](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1885s)된다.|샛길의 비용을 나중에 회수한다. 누가 나를 살렸는지 이야기할 이유가 남는다.|
|기대·목적지 호기심|[관찰] [차고 지도](https://www.youtube.com/watch?v=TmrG56BQfaY&t=280s), [교량](https://www.youtube.com/watch?v=R1NAc-3X064&t=733s), [달의 보스](https://www.youtube.com/watch?v=PU0n4OEDFIk&t=2350s).|시작부터 방향은 알지만 끝에 무엇이 있을지 다 보이지 않는다.|
|위험 선택·손실 회피|[확인] [$12를 태우는 선택](data/play_log.csv "Q202"). [관찰] [가방이 차도 사체 운반](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2445s).|매각 기회와 이동 기회 중 포기할 것을 고른다. 한 칸의 값과 돌아갈 위험을 함께 가늠한다.|
|아슬아슬함·예상 밖 상황|[관찰] [9초에서 구조 중](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1880s), [동료가 가린 시야](https://www.youtube.com/watch?v=NWm38NbYiUw&t=1879s).|완벽한 계획보다 실수 뒤 역할을 바꿔 수습한 일이 기억에 남을 수 있다.|
|매몰 비용·재시도|[관찰] [해킹 88%](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4245s), [확인] [미구조 명단·XP](data/play_log.csv "Q270").|오래 투자할수록 결말 직전에 그만두기 어렵다. 실패 뒤 남은 수치는 다시 시도할 구실이다.|
|성취·사회적 인정|[관찰] [처치·거리 순위](https://www.youtube.com/watch?v=Yq6BoHsDaVA&t=65s), [LONE WOLF](https://www.youtube.com/watch?v=k5IcI-ZRglQ&t=2229s), [네 명 체크](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4525s).|도착·누구와 도착했나·얼마나 빨랐나가 서로 다른 성취 기준이 된다.|

[미확인] 개별 플레이어가 실제로 손실 회피나 매몰 비용 때문에 계속했는지는 화면만으로 알 수 없다. 같은 잔여 거리라도 이미 들인 시간과 현재 보유물이 다른 표본을 비교해야 한다.

<!-- page 070 -->

#### 무엇을 새 자극으로 세느냐에 따라 2분에서 4분

[추정] K에서 장면 간격은 다음 표지 시각에서 앞 표지 시각을 뺀 값이다. 같은 지역으로 복귀하는 장면도 새롭다고 세면 더 자주 바뀌는 것처럼 보인다. [시각과 분류 기준](data/route_intervals.csv)

|K에서 세는 기준|간격 수|평균|중앙|최단\~최장|
|---|---:|---:|---:|---:|
|편집자가 단 모든 장|31|2:25|2:14|0:32\~5:42|
|새 지역·위협·목표·결말 22개|21|3:15|3:01|0:40\~5:42|
|구조·마을·보스 등 17개|16|4:03|3:30|1:47\~8:16|

[관찰] [열차](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2148s)에서 [Dusty](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2480s)까지 **5분 32초** 사이에도 [재장전](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2205s), [치료](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2385s), [가방 밖 운반](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2445s)이 있다. [해석] 큰 사건 사이의 시간을 곧바로 공백으로 분류하면 이 행동들을 놓친다.

##### 언제 포기하고 언제 돌아올까

|상황|남을 이유|중단 위험과 확인 지표 [해석]|
|---|---|---|
|첫 1분|[확인] [침공의 이유](data/play_log.csv "P29"), 스킵.|창을 닫기 전까지 직접 움직이지 못한다. 첫 조작 전에 끝난 비율과 기다린 시간을 나눈다.|
|첫 정차|[확인] [보이는 목표](data/play_log.csv "Q132"), 목적지가 가까워짐.|**가장 위험한 조작 전환 후보.** 첫 하차 후 30초 내 다운, 남은 동료, 첫 매각을 본다.|
|두 번째 이후 거점|[관찰] [새 무기와 강화](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=1549s).|가격 비교와 왕복이 반복된다. 실제 행동이 없는 동승 시간과 복귀 대기를 잰다.|
|기지·결산|[관찰] [반전](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4425s), [다른 결말 요청](https://www.youtube.com/watch?v=uCx65hUn2KM&lc=UgzpzvznIxRZZl8TqbR4AaABAg).|긴 판의 피로가 크다. 중간 이탈과 완주 후 같은 날 재시작을 분리한다.|

[미확인] 실제 이탈 최빈 시점, D1·D7·D30, 평균 신규 자극 주기. 재생 시간과 편집 장면으로 접속자를 추적할 수 없다.

<!-- page 071 -->

#### 배지 보유자 수와 재방문을 구분하는 법

[확인] 같은 계정으로 B와 C 뒤 로비에서 982\~992초 간격으로 다시 읽었다. 개인 배지 4/71과 미수령 +4는 유지됐다. 인원은 **해당 게임 안에 표시된 값**이다. [시각과 집계 비교](data/badge_tracking.csv) · [플랫폼 배지 목록](https://badges.roblox.com/v1/universes/10776816185/badges?limit=100&sortOrder=Asc)

|배지|표시 비율|첫 기록|둘째 기록|표시 차이|
|---|---:|---:|---:|---:|
|First Mile|77%|29,027,572|29,032,311|+4,739|
|Silent Night|3.4%|1,298,056|1,299,290|+1,234|
|Krampus|4.6%|1,730,969|1,732,348|+1,379|
|Secret Santa|0.77%|292,842|292,982|+140|
|Snowed In|2.7%|1,034,873|1,035,744|+871|
|Christmas Morning|16%|5,877,486|5,877,486|0|

[확인] [전원 무다운으로 Krampus 처치](data/play_log.csv "Q155")와 [처치](data/play_log.csv "Q156")는 각각 +4다. [St. Nick 구출](data/play_log.csv "Q157")도 +4, [눈송이 6,000](data/play_log.csv "Q158")은 +2, [주말 선물 열기](data/play_log.csv "Q159")는 +1이다. 같은 사건으로 여러 배지를 얻을 가능성이 있다.

[추정] 두 시점 차이를 해석해 보자. Silent Night 증가 1,234를 Krampus 증가 1,379로 나누면 **89.5%**다. 두 업적의 첫 보유자가 겹치고 반영 지연이 없을 때만 이 숫자를 해석할 수 있다. 기존에 Krampus를 깨고 지금 무다운에 성공한 사람도 생길 수 있다. 같은 계정의 선행 기록과 보스 도전 분모가 없으므로 무다운 성공률로 사용하지 않는다.

> **핵심 인사이트 · 내일의 출석과 다음 주의 동행은 다른 약속이다.** [해석] [연속 출석](data/play_log.csv "Q0"), 달력의 빈칸, 살 돈이 조금 모자란 직업은 내일의 목표다. 반면 [충돌 없이 하산](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-north-pole-ending-shot-23-763548ea-wm-tr.jpg)처럼 이미 깬 길에 조건이 붙으면 같은 친구에게 다시 도전하자고 할 이유가 생긴다.

[미확인] 표시 분모, 반올림, 조건 충족 지연과 중복, 계정별 복귀. 두 배지의 단순 차이를 신규 유입이나 조건부 성공 확률로 읽지 않았다. [해석] 실제 검증은 첫날 같은 거리까지 간 사람을 기준으로 **남은 해금 비용·돌아올 친구 유무·도감의 다음 목표**가 각각 다음 접속에 어떻게 연결되는지 비교해야 한다.

<!-- page 072 -->

#### 순위판 앞에서 나는 누구와 경쟁하나

[관찰] 로비에서는 동시에 여러 사람이 트럭을 고르고 서로의 기록을 볼 수 있다. [4인 방송 0:45](https://www.youtube.com/watch?v=TmrG56BQfaY&t=45s)에는 차고와 순위판 앞의 군중이 보인다. 한 사람의 기록을 서로 다른 화면에서 읽으면 같은 백분위처럼 보이는 숫자의 뜻이 달라진다.

|화면|실제로 읽은 것|비교와 보상의 한계|
|---|---|---|
|로비 순위판|[1:05 YOU](https://www.youtube.com/watch?v=Yq6BoHsDaVA&t=65s)는 처치 20,123으로 3위, 11,889 MI로 4위다.|처치와 이동량은 별도 순서다. 세계·지역·서버의 범위와 집계 시작 시점, 지급 보상은 [미확인]이다.|
|플레이어 목록|[우상단 People](https://static.allthings.how/wp-content/uploads/2026/12/road-to-area-51-classes-and-vehicles-63353307-6.webp)에는 Escapes와 Level이 있다.|옆 사람의 레벨과 탈출 횟수를 볼 수 있다. 다섯째가 보인다고 전체 5위가 되는 것은 아니다.|
|친구와 출발|[확인] [편성](data/play_log.csv "Q166")과 [관찰] [NEW TRIP](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-north-pole-ending-shot-01-28617333-wm-tr.jpg)에서 Friends Only를 고를 수 있다.|가입 범위를 정한다. 친구끼리의 기록 필터, 초대받은 사람에게 보이는 순위는 [미확인]이다.|
|결산 배지|[LONE WOLF TOP 1.7%](https://www.youtube.com/watch?v=k5IcI-ZRglQ&t=2229s). [확인] [FIRST MILE 77%](data/play_log.csv "Q13").|특정 조건의 표시 비율이다. 판별 속도 백분위나 상위 1.7%에게 주는 상품으로 해석하지 않았다.|

##### 누적 거리와 처치를 나란히 둔 효과

[해석] 둘 다 올릴 수 있으나 1마일을 더 가려는 사람과 도로 옆 적을 잡으려는 사람의 첫 정차 시점은 달라질 수 있다. 상위권 화면만 보면 처치 중 경쟁이 중요해 보이지만, 만난 사람의 직업과 레벨을 보고 차에 같이 타는 효과가 더 클 수도 있다.

[미확인] 같은 빌드에서 다른 로비와 친구 보기의 순위·필터를 확인하고, 초기 노출 여부를 무작위로 달리한 뒤 첫 10분간 처치·주행거리와 친구 동반 출발을 비교해야 한다. 플레이 시간이 긴 사람이 판을 더 자주 본다는 역방향 설명도 남는다. [순위 노출 검증](data/experiments.csv)

<!-- page 073 -->

<a id="c18"></a>

### CHAPTER 18. 바이럴 영상과 숏폼

#### 조회수로 본 YouTube 상위 열 편

[관찰] **2026.12.30 UTC**에 원문 표시를 확인한 YouTube 35편 안에서 정렬했다. 날짜는 한국어 시청 화면 기준 12월 게시일, 제목은 식별용 원문 또는 한국어 요지다. 채널을 누르면 원본이 열린다. [전체 제목·원문·수치·형식](data/video_analysis.csv)

|순위|제작자·영상|제목 또는 주제|게시일|조회수|
|---:|---|---|---:|---:|
|1|[Kazo](https://www.youtube.com/watch?v=5Ryfjf2VcaM)|TV만 보는 친구 · Shorts|14일|4,373,155|
|2|[Foltyn](https://www.youtube.com/watch?v=F1nmRReVmVc)|ROBLOX ROAD TO AREA 51..|16일|2,794,911|
|3|[Bobux](https://www.youtube.com/watch?v=HNcBFaz_v_k)|ROAD TO AREA 51 (ROBLOX LIVE)|9일|2,066,516|
|4|[Julia MineGirl](https://www.youtube.com/watch?v=JFT2N3RZJ9w)|51구역으로 향하는 위험한 길|9일|1,816,804|
|5|[ElAbrahaham](https://www.youtube.com/watch?v=qcsmREpgZSI)|CAMINO AL AREA 51 EN ROBLOX!|26일|1,530,213|
|6|[Bi Huỳnh Gaming](https://www.youtube.com/watch?v=08ODhVdPf-o)|51구역에 가기 위한 도전|7일|1,254,267|
|7|[MoreCaseOh](https://www.youtube.com/watch?v=FxllhpHv7A0)|CaseOh Plays A Wild Roblox Game|19일|1,019,328|
|8|[More Techy](https://www.youtube.com/watch?v=tF_p3acDYK0)|ROBLOX ROAD TO AREA 51...|19일|945,880|
|9|[zbing z.](https://www.youtube.com/watch?v=tYysO0sW5Oc)|세상이 끝나기 전에 51구역까지|17일|912,736|
|10|[WhiteLion2](https://www.youtube.com/watch?v=oyCHvpXDjE0)|This Game Is HEALING Roblox...|17일|885,436|

[관찰] 1위는 59초 숏폼, 3위는 로비와 오프닝 중심의 세로 방송, 10위는 논평이다. 10위의 [타 게임 주행](https://www.youtube.com/watch?v=oyCHvpXDjE0&t=130s)은 분석에서 제외했다. 논평을 빼면 [ERWIN GAMING](https://www.youtube.com/watch?v=2dH4No-Hwtw)의 6일 게시물 **875,551회**가 들어온다. 제목·표지에 보인 1.7M은 공식 동접 자료가 아니다.

[확인·관찰] [다국어 검색 후보](data/video_pool.csv)는 YouTube 112건과 TikTok 2건이다. [인기도순 검색](https://www.youtube.com/results?search_query=Roblox+%22Road+to+Area+51%22&sp=CAM%253D)과 [Shorts](https://www.youtube.com/results?search_query=Roblox+%22Road+to+Area+51%22&sp=CAMSAhAJ)에서도 후보를 보강했다. 원문 35편 중 29편은 장면, 6편은 수치만 읽었다. 검색 색인·시청 화면은 중복되며 세계 전수 순위, 노출 대비 클릭, 신규 접속 전환은 [미확인]이다.

<!-- page 074 -->

#### 표지에서 약속한 장면과 첫 3초의 차이

[관찰] 진입부는 주로 0초와 2초 표본이다. 20편의 제목 중 18편에 숫자 51, 14편에 Roblox가 있었다. 상위 열 편에서는 각각 8편이다. 3초 이후 장면은 추가 판독 지점으로 구별했다.

|순위|목록 카드·썸네일 → 도입|나중에 보인 것과 의미 [해석]|
|---|---|---|
|1|주유소·거절 말풍선 → [발견 채팅에 대답](https://www.youtube.com/watch?v=5Ryfjf2VcaM&t=2s)|[TV 끄기와 수납](https://www.youtube.com/watch?v=5Ryfjf2VcaM&t=44s). 공동 물건을 누가 쓸지 묻는다.|
|2|붉은 트럭·벌레·추격 → [얼굴과 게임 페이지 확대](https://www.youtube.com/watch?v=F1nmRReVmVc&t=2s)|[납치 경고](https://www.youtube.com/watch?v=F1nmRReVmVc&t=903s). 직접 시작하는 버튼을 보여 준 뒤 위기를 만든다.|
|3|손과 노란 아바타 → [군중을 빠져나옴](https://www.youtube.com/watch?v=HNcBFaz_v_k&t=2s)|[추락지와 타이틀](https://www.youtube.com/watch?v=HNcBFaz_v_k&t=145s). 플레이 깊이와 노출량을 구별할 사례다.|
|4|운전실 셋과 모래벌레 → [실종된 소 뉴스](https://www.youtube.com/watch?v=JFT2N3RZJ9w&t=2s)|[밤과 Earl 무전](https://www.youtube.com/watch?v=JFT2N3RZJ9w&t=235s). [가족의 협동을 선호](https://www.youtube.com/watch?v=JFT2N3RZJ9w&lc=UgzQyRyhpTub2crQsfN4AaABAg)한 반응도 있다.|
|5|운전대·추격 괴물 → [댓글과 감사 문구](https://www.youtube.com/watch?v=qcsmREpgZSI&t=2s)|[눈길 감시탑과 적](https://www.youtube.com/watch?v=qcsmREpgZSI&t=1504s). 채널과의 관계를 먼저 제시한다.|
|6|울타리·납치·표지판 → [안경과 눈동자 확대](https://www.youtube.com/watch?v=08ODhVdPf-o&t=2s)|[실험실 단말](https://www.youtube.com/watch?v=08ODhVdPf-o&t=1397s). 목적지 안을 궁금하게 만든다.|
|7|사막 총잡이와 얼굴 → [얼굴 위 X들](https://www.youtube.com/watch?v=FxllhpHv7A0&t=2s)|[날씨 84도](https://www.youtube.com/watch?v=FxllhpHv7A0&t=45s) → [창밖 UFO](https://www.youtube.com/watch?v=FxllhpHv7A0&t=50s). [두 장면의 차이를 기억한 댓글](https://www.youtube.com/watch?v=FxllhpHv7A0&lc=UgwPFmmAF9EZDLV1EVt4AaABAg).|
|8|두 명과 이빨 → [짐칸에서 공포 삽화로](https://www.youtube.com/watch?v=tF_p3acDYK0&t=2s)|[Techy](https://www.youtube.com/watch?v=tF_p3acDYK0&t=132s)와 [Emma 시점](https://www.youtube.com/watch?v=tF_p3acDYK0&t=661s). 같은 차 안의 다른 선택을 담는다.|
|9|사수·소·우주선 → [도시 침공 삽화](https://www.youtube.com/watch?v=tYysO0sW5Oc&t=2s)|[광산](https://www.youtube.com/watch?v=tYysO0sW5Oc&t=1469s)과 [지하](https://www.youtube.com/watch?v=tYysO0sW5Oc&t=2645s). [보스 사격을 칭찬](https://www.youtube.com/watch?v=tYysO0sW5Oc&lc=UgybN89myABVBoxP_YR4AaABAg)한 시청자도 있다.|
|10|게임 카드와 급등선 → [흐린 플랫폼·운전석](https://www.youtube.com/watch?v=oyCHvpXDjE0&t=2s)|[94% 게임 카드](https://www.youtube.com/watch?v=oyCHvpXDjE0&t=458s). [독창성 논쟁](https://www.youtube.com/watch?v=oyCHvpXDjE0&lc=Ugwsv39zKzbmwFL0b7h4AaABAg)을 연다.|

> **핵심 인사이트 · 썸네일에서 괴물을 보고 들어온 사람이 첫 3초에 만나는 것은 진행자의 얼굴일 수 있다.** [해석] 막힌 길과 작은 인물이 클릭을 유도했는지, 이후 대화가 시청을 유지했는지는 따로 측정해야 한다. [미확인] 첫 3초 잔존율과 플랫폼 추천량.

<!-- page 075 -->

#### 숏폼 세 편이 1분 안에 설명하는 것

![59초·56초·46초 영상의 선택 장면](figures/shorts.svg)

[관찰] [Kazo](https://www.youtube.com/watch?v=5Ryfjf2VcaM)의 59초. [TV를 달라는 말](https://www.youtube.com/watch?v=5Ryfjf2VcaM&t=6s) → [주유소에서 거절](https://www.youtube.com/watch?v=5Ryfjf2VcaM&t=29s) → [연료 0%](https://www.youtube.com/watch?v=5Ryfjf2VcaM&t=38s) → [TV에 E·F](https://www.youtube.com/watch?v=5Ryfjf2VcaM&t=44s) → [풀밭의 TV](https://www.youtube.com/watch?v=5Ryfjf2VcaM&t=49s) → [총과 연기](https://www.youtube.com/watch?v=5Ryfjf2VcaM&t=52s) → [항의](https://www.youtube.com/watch?v=5Ryfjf2VcaM&t=56s)다. 마지막에도 윤곽이 남아 실제 파괴나 연료 전환은 [미확인]이다.

[관찰] [일을 안 한 친구의 결말에 공감](https://www.youtube.com/watch?v=5Ryfjf2VcaM&lc=Ugzf6_MO9OlldALqBfN4AaABAg)·[직접 해보고 싶어 게임명을 질문](https://www.youtube.com/watch?v=5Ryfjf2VcaM&lc=UgyZTnctnB8M1W4UZPd4AaABAg)·[A Dusty Trip 회상](https://www.youtube.com/watch?v=5Ryfjf2VcaM&lc=UgxClC6nUiBJqhmANwp4AaABAg)이 함께 있었다. [해석] ‘우리 팀이면 저 물건을 누구한테 맡길까’라는 질문에 답할 수 있으면 스스로 참여할 자리가 생긴다.

|TikTok 원문|주요 장면 [관찰]|12월 30일 원문 표시|
|---|---|---|
|[zetdongyu](https://www.tiktok.com/@zetdongyu/video/7718042241373097237) · 12/11|2초 차 정면, 7초 옆으로 누운 트럭, 18초 릴레이, 34초 집중 사격, 52초 노을.|좋아요 56.3K · 댓글 1,351 · 저장 11.3K · 공유 15.1K|
|[hiskoplays](https://www.tiktok.com/@hiskoplays/video/7718114468806282518) · 12/12|첫 프레임 Lamplighter, 2초 머리를 올려다봄, 13초 밀착 공격, 26초 거점과 42초 탱크.|좋아요 2,403 · 댓글 224 · 저장 504 · 공유 704|

[미확인] TikTok 조회수는 원문에서 읽지 못했다. 색인의 이름 없는 수치도 사용하지 않았다. 위 시각은 근삿값이며 원문 링크는 영상 처음으로 열린다. 화면의 연출·자막과 실제 규칙을 같은 증거로 세지 않았다.

<!-- page 076 -->

#### 다른 사람에게 보여 주고 싶은 시스템 열 가지

[해석] 한 장면으로 이해되는가, 예상이 뒤집히는가, 본인이 친구와 다시 해볼 수 있는가를 기준으로 순서를 정했다. 한 영상에 여러 장치가 공존한다. [순위별 근거와 반례](data/viral.csv)

|순위|시스템과 장면|촬영할 이유와 한계|
|---|---|---|
|1|공용 화물과 역할극 · [TV 거절](https://www.youtube.com/watch?v=5Ryfjf2VcaM&t=29s)|익숙한 물건 하나로 분업 갈등이 보인다. 연출 의존성도 크다.|
|2|트럭을 쫓는 거인 · [시작 0\~2초](https://www.tiktok.com/@hiskoplays/video/7718114468806282518)|올려다보는 각도만으로 체급을 설명한다.|
|3|끊어진 다리 · [도약](https://www.youtube.com/watch?v=F-sbpIup6S4&t=403s) → [폭발](https://www.youtube.com/watch?v=F-sbpIup6S4&t=408s)|성공을 예상하는 환호 자막이 뒤집힌다. 패배 여부는 별도다.|
|4|동승자 납치 · [겹쳐 남은 구조 알림](https://www.youtube.com/watch?v=F1nmRReVmVc&t=903s)|막연한 방어가 한 사람을 살리는 과제로 바뀐다.|
|5|역구조 · [Earl의 접근](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1870s) → [복귀](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1885s)|구한 사람에게 살아 돌아온다. 앞의 농장을 함께 봐야 깊어진다.|
|6|뉴스와 거실 · [날씨](https://www.youtube.com/watch?v=FxllhpHv7A0&t=45s) → [총구 섬광](https://www.youtube.com/watch?v=FxllhpHv7A0&t=55s)|일상의 평온을 단숨에 깨지만 반복 재생의 의외성은 작다.|
|7|화물의 위치 · [앞유리에 붙은 소파](https://www.youtube.com/watch?v=F-sbpIup6S4&t=398s)|차량을 잘못 쓰는 모습 자체가 웃음거리다. 접합 방법은 불명이다.|
|8|비밀 경로 · [로켓](https://www.youtube.com/watch?v=PU0n4OEDFIk&t=2s) → [달](https://www.youtube.com/watch?v=PU0n4OEDFIk&t=2350s)|이미 지상 결말을 본 사람에게 다음 질문을 준다.|
|9|매각 발견 · [두 악기](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=624s) → [잔액](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=635s)|직접 해보며 검산할 수 있는 11초 공략이 된다.|
|10|시즌 탈출 · [기계 산타](https://www.youtube.com/watch?v=m0ImEoWfzhE&t=2074s) → [눈사태](https://www.youtube.com/watch?v=m0ImEoWfzhE&t=2274s)|익숙한 길을 달리던 팀이 각자 썰매에 오르는 변화다.|

[관찰] [14분 도전](https://www.youtube.com/watch?v=Yq6BoHsDaVA&t=1098s), [Scavenger 비교](https://www.youtube.com/watch?v=FULeRGcD3Pg&t=135s), [새 산길 공략](https://www.youtube.com/watch?v=oKReATQrUbs&t=30s)은 각기 기록·직업·패치 정보를 다룬다. [해석] 짧은 관계극은 첫 관심에, 장편 공략은 이미 해본 사람의 막힌 지점을 해결하는 데 쓰인다. 두 목적에 같은 조회수 기준을 씌우기 어렵다.

<!-- page 077 -->

<a id="c19"></a>

### CHAPTER 22. 유저 평가와 개선 우선순위

#### 끝까지 갔어도 다음 판은 갈렸다

> **핵심 인사이트 · “쉬웠다”는 말만으로 다음 판에 올지 알 수 없다.** [관찰] [A05](https://tikwm.com/video/7718114468806282518.html)는 직업 없이 첫 시도에 끝내고도 트럭을 꾸미는 재미와 Vampire로 할 다음 시도를 떠올렸다. [B19](https://www.tikwm.com/video/7718042241373097237.html)는 첫 시도에 끝내 버려서 지루했다고 했다.

![34개 비YouTube 글의 태도와 첫 승리 관련 주제 겹침](figures/praise.svg)

##### 같은 글을 두 번 세지 않는 법

[관찰] [Hisko 영상](https://www.tiktok.com/@hiskoplays/video/7718114468806282518)의 [공개본 A](https://tikwm.com/video/7718114468806282518.html)에서 읽은 25건 중 15건, [결말 영상 B](https://www.tikwm.com/video/7718042241373097237.html)에서 24건 중 16건을 남겼다. [Reddit 추천](https://www.reddit.com/r/roblox/comments/1yeifpl/any_other_20_year_olds_with_good_games_to_suggest/)·[친구와 즐긴 목록](https://www.reddit.com/r/roblox/comments/1ylyqjo/game_recs_to_play_with_friends/)과 [공략 독자 질문](https://nerdschalk.com/road-to-area-51-polar-vault-snow-drop/) 각 1건을 더했다. 아래는 [34건](data/community.csv) 중 해당 주제가 등장한 글 수다.

|주제|해당 발언|어디까지 알 수 있나|
|---|---|---|
|쉬운 첫 판|첫 승리 5, 쉽다는 평가 5, 교집합 4다. [A04](https://tikwm.com/video/7718114468806282518.html)는 첫 시도, [A08](https://tikwm.com/video/7718114468806282518.html)은 난도만 언급했다.|쉬움에 아쉬움까지 표현한 글은 2건. 별도로 [A02](https://tikwm.com/video/7718114468806282518.html)·[A14](https://tikwm.com/video/7718114468806282518.html)·[B12](https://www.tikwm.com/video/7718042241373097237.html)가 난도 선택을 원했다.|
|완주 10|긍정 1·부정 3·혼합 1·중립 5. [B17](https://www.tikwm.com/video/7718042241373097237.html)은 사촌과 완주했어도 길고 지루했다고 했다.|[B21](https://www.tikwm.com/video/7718042241373097237.html)은 59분 플레이를 좋아했다. [B13](https://www.tikwm.com/video/7718042241373097237.html)의 여섯 시간은 여러 판일 수 있어 길이 통계에서 뺐다.|
|가장 잦은 칭찬|여정·재미 전반 6건. A05·B06은 불만도 표현했다. [B08](https://www.tikwm.com/video/7718042241373097237.html)은 동료의 부활·급유 등 구체적 도움을 들었다.|전체 태도는 긍정 6, 부정 4, 혼합 2, 중립 22건이다. 질문과 경험 보고를 만족으로 바꾸지 않았다.|
|함께한 경험 5|[A16](https://tikwm.com/video/7718114468806282518.html)은 함께 가면 쉽다고 했고, [B05](https://www.tikwm.com/video/7718042241373097237.html)는 값나가는 걸 친구와 주워 돈을 벌었다.|[R01](https://www.reddit.com/r/roblox/comments/1yeifpl/any_other_20_year_olds_with_good_games_to_suggest/)은 혼자 해본 뒤 혼자서도 여럿이서도 할 만하다고 추천해 실제 동행 수에서 뺐다.|

[미확인] 12월 7\~29일 공개분이며 A·B 31건, 영어 27건이다. 인사·광고·판독 불가 등을 제외했다. 교차 계정 중복, 추천 뒤 친구의 실제 접속, 전체 유저 선호 순위는 확인할 수 없다.

<!-- page 092 -->

#### 댓글에서 본 $180 매각법을 영상과 대조했다

[관찰] [18장](#c18)의 Y1\~Y20 중 열람 시 댓글이 0인 Y14를 제외한 19편에서 위쪽 댓글 각 12건을 읽었다. 228건 중 장면·게임·시청 행동을 해석할 단서가 있는 74건을 의역했다. K의 별도 4건도 [원문 바로가기](data/youtube_comments.csv)에서 구별했다. 노출 순위는 변하며 답글과 작성자 간 영향도 있을 수 있다.

![Z의 첫 두 악기 매각. 가방과 매장, HUD 잔액이 다른 시각에 바뀐다](figures/sale.svg)

|여러 사람이 되풀이한 말|교차 확인한 화면|판단 [해석]|
|---|---|---|
|**주점에서 팔 물건** · [Y7-3](https://www.youtube.com/watch?v=FULeRGcD3Pg&lc=Ugx4iRPd-DpADGd0B-d4AaABAg)·[Y7-5](https://www.youtube.com/watch?v=FULeRGcD3Pg&lc=Ugx1y-C6cKgGX4pkcJp4AaABAg)·[Y9-1](https://www.youtube.com/watch?v=GFfjNRrybSc&lc=UgzVnATo2m7QlMUKuH94AaABAg)·[Y10-5](https://www.youtube.com/watch?v=TmrG56BQfaY&lc=UgwSlCCPwgTDjDlzROx4AaABAg)·[Y11-11](https://www.youtube.com/watch?v=F-sbpIup6S4&lc=UgxAh60SqWomg1lQqSJ4AaABAg)·[Y13-5](https://www.youtube.com/watch?v=5Ryfjf2VcaM&lc=Ugyu5xFSCyTqqMAUfgt4AaABAg)|[솔로 주점](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=624s)의 주크박스·피아노 [$180 매각](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=629s) 뒤 [$342→522](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=635s). [4인 가방](https://www.youtube.com/watch?v=TmrG56BQfaY&t=2759s)과 [마지막 마을](https://www.youtube.com/watch?v=TmrG56BQfaY&t=4148s)에서 각 $90. [매각 $180](https://www.youtube.com/watch?v=TmrG56BQfaY&t=4153s) 뒤 [$526→706](https://www.youtube.com/watch?v=TmrG56BQfaY&t=4155s).|영상 5편의 댓글 6건이 두 물건을 짚고, 5건은 가격도 언급한다. 두 판에서 잔액까지 맞는다. 장식으로 보이던 물건이 장비값이 된다.|
|**Earl의 보답** · [Y17-3](https://www.youtube.com/watch?v=FxllhpHv7A0&lc=UgzBwp6SRniM-19us2p4AaABAg)과 다른 플랫폼 [B08](https://www.tikwm.com/video/7718042241373097237.html)|[Earl 접근](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1870s) → [소생 중](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1875s) → [이동 재개](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1885s).|이름과 기능을 함께 기억할 이유가 생긴다. B08이 말한 나머지 기능은 이 장면으로 검증할 수 없다.|
|**비밀 길과 다음 편** · [Y5-7](https://www.youtube.com/watch?v=uCx65hUn2KM&lc=UgzpzvznIxRZZl8TqbR4AaABAg)·[Y8-12](https://www.youtube.com/watch?v=NWm38NbYiUw&lc=UgzyTmvijk9wKNj1kZ14AaABAg)·[Y16-12](https://www.youtube.com/watch?v=08ODhVdPf-o&lc=Ugx9FSe64QKSrCQUmfB4AaABAg)·[Y3-9](https://www.youtube.com/watch?v=tF_p3acDYK0&lc=Ugw2a9q5iTdZXM0uHfN4AaABAg)|[모선 보스](https://www.youtube.com/watch?v=oKReATQrUbs&t=880s)와 [산타의 썰매](https://www.youtube.com/watch?v=m0ImEoWfzhE&t=2309s)는 서로 다른 결말을 보여준다.|엔딩을 달리하거나 성탄판으로 촬영해 달라는 요청이다. 시청자가 직접 다음 판을 시작한다는 증거는 없다.|

[관찰] 74건의 주제 중 영상 반응 20건, 공략 제보 18건, 비교 13건이 많다. [독창성 반박](https://www.youtube.com/watch?v=oyCHvpXDjE0&lc=Ugzq5eXYPh0WgW-42up4AaABAg)과 [닮아서 반갑다는 말](https://www.youtube.com/watch?v=oyCHvpXDjE0&lc=Ugx_e4O4uaPHvPijw594AaABAg)은 한 영상에 달렸다. [해석] 한 채널의 화제를 여럿의 독립적 발견으로 해석하지 않는다.

[미확인] [공식 그룹](https://www.roblox.com/communities/51718762/Road-to-Area-51)의 공개 소개는 읽었으나 게시글은 인증이 필요했다. Discord 자동 요약과 원문을 못 읽은 글은 집계에서 뺐다. TikWM·Reddit·기사 34건과 YouTube 78건은 합산해 비율을 내지 않았다.

<!-- page 093 -->

#### 빈도가 낮아도 먼저 점검할 문제

[해석] 빈도는 **비YouTube 표본 34건에서 직접 언급한 수**다. 별도 표시는 실측 또는 영상이다. 상은 진행·결제에 손실 가능성이 있고, 중은 흐름이나 의욕이 꺾일 수 있으며, 하는 선호 문제다. 1은 우선 검증, 2는 표본 확장, 3은 추적이다. 장애 발생률이나 수정 순위로 쓰려면 실제 로그가 필요하다.

|주제|빈도와 단서 [관찰·확인]|위험·순서 [해석]|영향과 다음 확인|
|---|---|---|---|
|과금·확률|보장 질문 1, 피해 호소 0. [N01](https://nerdschalk.com/road-to-area-51-polar-vault-snow-drop/)|상 · 1|상자와 룰렛 보장 오해, 동료 소생 중 결제. 안내를 읽은 뒤 실제로 기대한 결과를 묻는다.|
|조작|불만 0. [한글 키](data/play_log.csv "Q43")와 [권총 슬롯 변화](data/play_log.csv "Q125")|상 · 1|언어별 표시와 버리기·닫기 오입력을 재현한다. 무기 회수 가능 여부를 확인한다.|
|신규 진입|직접 불만 0. [빈 탱크](data/play_log.csv "Q101") 뒤 재출발|상 · 1|멈춘 뒤 포기할 수 있다. 첫 고갈 뒤 입력·거리·뒤집기·종료를 본다.|
|난도|쉽다 5, 별도 상향 요구 3. [보스 불편 1](https://www.tikwm.com/video/7718042241373097237.html)|중 · 1|완주 후 목적이 사라진다. 직업 변경·분기 시도와 보스 직전 소모품을 대조한다.|
|긴 판|언급 3, 불만 1. [B17](https://www.tikwm.com/video/7718042241373097237.html)|중 · 1|혼자 운전하는 시간과 동료를 기다리는 시간을 분리한다.|
|차량 물리|불만 0. [옆으로 누운 차량](https://www.tiktok.com/@zetdongyu/video/7718042241373097237)|상 · 2|경사에서 적재물·탑승자 이탈과 복구 시간을 측정한다. 정적 잔해와 분리한다.|
|버그·오류|호소 0. [거리 표시 변화](data/play_log.csv "Q143")|상 · 2|표적 교체와 마커 오류, 재접속 시 보존 실패를 따로 확인한다.|
|모바일 최적화|불만 0. [터치 판매](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=628s) 가능|상 · 2|기기별 발열·종료, 주행 중 화면 전환과 겹침을 확인한다.|
|멀티플레이|[정원 질문 1](https://www.tikwm.com/video/7718042241373097237.html), 장애 0|중 · 2|초대 실패와 고의 방해를 나눠 본다. [영상 반응](https://www.youtube.com/watch?v=5Ryfjf2VcaM&lc=Ugzf6_MO9OlldALqBfN4AaABAg)은 피해 신고가 아니다.|
|반복 노동|불만 0. [수거로 돈벌이 1](https://www.tikwm.com/video/7718042241373097237.html)|중 · 2|보상이 줄어드는 왕복과 빈손으로 끝난 정차의 수를 센다.|
|콘텐츠 부족|명시 0. [다른 분기 추천](https://tikwm.com/video/7718114468806282518.html)|중 · 2|분기를 몰랐는지, 이미 다 봤는지 구분한다.|
|유사성|Dead Rails 언급 5, [복제 비판 1](https://tikwm.com/video/7718114468806282518.html)|하 · 3|첫 적재·구조 전후에 차이를 설명할 수 있는지 묻는다.|

[미확인] 0건은 제외된 글이나 미접속자의 문제를 부정하지 않는다. [증거 종류와 확인 절차](data/issues.csv) · [검증 설계](data/experiments.csv)

<!-- page 094 -->

<a id="c23"></a>

**이어서 볼 추가 분석** · [A1. 유저 연령대와 커뮤니티 운영](#a1-유저-연령대와-커뮤니티-운영) · [A2. 시간대로 본 지역과 Discord 공지, 새해 코드](#a2-시간대로-본-지역과-discord-공지-새해-코드)

[관찰] 연말 닷새 동안 미국 동부의 낮 1~2시와 밤 10시에 가장 붐볐다. 북미 저녁 이용이 적지 않다는 약한 단서이며 지역 비율은 아니다. [시간별 기록](data/hourly_pattern.csv)

[미확인] 이 게임의 유저 연령 비율과 지역별 분포. Roblox는 나이와 국가 통계를 [제작자와 분석 권한이 있는 그룹 구성원에게만](https://create.roblox.com/docs/production/analytics/demographics) 보여 준다. 제작사가 화면을 공개해야 알 수 있다.

## 8. 소셜과 커뮤니티 운영

### CHAPTER 13. 멀티플레이와 소셜 경험

#### 차 한 대에 몇 명이 알맞을까

[확인] [트럭은 1\~4인](https://www.roblox.com/games/115862955981341/Road-to-Area-51), [입장 Place의 수용 인원은 50명](https://games.roblox.com/v1/games?universeIds=10776816185)이다. [일반 4·Open](data/play_log.csv "P21")에서 1인으로 바꿔 PLAY를 누르면 [출발 초읽기](data/play_log.csv "P24")가 보였다. 북극은 [3/4인 옆 파티](data/play_log.csv "Q161")가 17→11초일 때 따로 [1·Open](data/play_log.csv "Q166")으로 출발했다. [관찰] [Friends Only](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-north-pole-ending-shot-01-28617333-wm-tr.jpg)도 선택지다.

|인원·근거|맡을 일과 이익 [해석]|시간·난도와 실패 위험 [해석]|
|---|---|---|
|혼자 [모바일](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=155s)|운전·회수·엄호를 바꿔 맡는다. 동료 NPC부터 구하면 혼자 비울 때의 위험이 준다.|출발 합의는 빠르다. 하차·재장전이 겹치면 다음 한 번의 실수로 끝난다.|
|둘 [교대](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1725s)|한 명은 운전·앞길, 한 명은 총좌·후방. 정차하면 수색과 엄호를 나눈다.|처음으로 두 행동을 동시에 한다. 한 명이 쓰러지면 구조 중 다른 한 명도 무방비가 된다.|
|셋 [동료 둘](https://www.youtube.com/watch?v=NWm38NbYiUw&t=208s)|운전·급유, 경계·사격, 수색·구조를 나눈다. 초행자를 끼우기 좋다.|차를 지키면서 두 사람이 다녀올 수 있다. 첫 복귀자와 마지막 복귀자 사이의 대기가 늘 수 있다.|
|넷 [참가자 메뉴](https://www.youtube.com/watch?v=TmrG56BQfaY&t=2670s)|운전, 전방 사격, 후방 구조, 현장 수색. 긴 임무를 따로 맡을 여지가 크다.|약속이 맞으면 빠르다. 각자 다른 집에 가면 재집결·남은 탄·누가 파는지 조율해야 한다.|

![한 트럭의 세 가지 일을 인원별로 어떻게 나눌 수 있는가](figures/co-op.svg)

[해석] **처음 배우는 친구와는 셋을 권한다.** 경계와 구조를 분리하면서 네 번째 수색원을 기다릴 가능성을 줄인다. 둘만이라도 주행 중 역할의 변화는 크다. 측정된 최적 인원은 아니다.

[미확인] [사설 8인설](https://cixgaming.com/articles/road-to-area-51-north-pole/)과 단일 차량 한도, 친구 초대 수락, 자동 충원·호스트 교체. [진행 중 팀으로 재접속](https://9to5gaming.com/road-to-area-51-beginners-guide/)은 공략 설명이다. 신규 합류와 기존 일행의 복귀를 나눠 시험해야 한다.

<!-- page 055 -->

#### 먼저 살려 준 사람이 나를 살리는 순간

![다운 29초부터 Earl 구조와 조작 복귀까지](figures/earl.svg)

[관찰] [농장 무전](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=405s) 뒤 [Earl 동승](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=675s)이 확인된다. **20분 뒤**, [구조자로 표시된 이름](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1875s)은 Earl이었다. 운전하던 사람 Soto는 관전 대상이다.

|K 관측|표시된 정보와 실제 결과|
|---|---|
|[30:55](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1855s)\~[31:05](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1865s)|0:29·0:24·0:19와 초록 45 Robux. 쓰러졌을 때 폐품 104, $399다.|
|[31:10](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1870s)|0:14에 EARL COMING이 보인다. 초록 버튼이 함께 있다.|
|[31:15](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1875s)\~[31:20](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1880s)|BEING REVIVED BY EARL. 두 시점 모두 0:09다. 의료 표식과 진행 막대, 회색 45가 있다.|
|[31:25](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1885s)\~[31:30](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1890s)|REVIVED. 노란 막대 약 43%, 이어 슬롯 여덟 개와 광선총 6/28, 같은 폐품·현금이 보인다.|

> **핵심 인사이트 · 구하러 가느라 쓴 시간이 나중에 내 목숨을 살린다.** [해석] 쓰러졌을 때 달려오는 사람의 이름을 보여 주면 두 사건을 연결할 수 있다. [미확인] 시간이 멈춘 정확한 조건과 지속, 구조 중 결제 가능 여부, 복귀 체력 공식. FREE FILL-UP은 주유소 교전 뒤 함께 떠서 부활 보상에 넣지 않았다.

[관찰] [WALT DOWN](https://www.youtube.com/watch?v=envX6I81sRc&t=376s) 뒤 [WALT HEAL](https://www.youtube.com/watch?v=envX6I81sRc&t=466s)과 [동행 체크](https://www.youtube.com/watch?v=envX6I81sRc&t=1197s)도 있다. [VANCE 치료](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2385s)는 의료 가방을 든 상호작용이다. [추정] [사람끼리의 구조](https://roadtoarea51.wiki/guides/road-to-area-51-how-to-revive)는 별도다. [J03·09·10](data/events.csv)

<!-- page 056 -->

#### 서로 다른 화면을 맞춰 보면 보이는 협동

[관찰] 세 사람의 편집 영상 Y8에서 카니발을 지나는 **25초**다. 시점 사이에 컷이 있어 같은 초의 동시 입력이나 실제 임무 지속 시간으로 해석할 수 없다.

![Y8의 관람차 구조 전후. 시점의 교체와 함께 보이는 상태](figures/ferris.svg)

|시각|보이는 행동|팀의 과제 [해석]|
|---|---|---|
|[17:23](https://www.youtube.com/watch?v=NWm38NbYiUw&t=1043s)|빨간 팔 시점에서 관람차 상부, Lulu와 브레이크를 언급한다.|조작 지점을 찾는 사람은 등 뒤를 보기 어렵다.|
|[17:28](https://www.youtube.com/watch?v=NWm38NbYiUw&t=1048s)\~[17:33](https://www.youtube.com/watch?v=NWm38NbYiUw&t=1053s)|노란 팔 시점의 울타리 밖 권총 6→3/146. 피격 효과 뒤 Lulu 합류와 3/4.|울타리 밖에서 대응하던 사수에게도 합류가 표시됐다. 3/4는 사람 수의 증거로 쓰지 않았다.|
|[17:38](https://www.youtube.com/watch?v=NWm38NbYiUw&t=1058s)\~[17:48](https://www.youtube.com/watch?v=NWm38NbYiUw&t=1068s)|회전목마 근처 10/10. 다른 화면은 트럭 61%와 가방 2/5, 이후 DMR 6/60.|가방이 빈 사람에게 회수를 맡기거나 누가 먼저 차로 갈지 정할 수 있다.|

[확인] [상단 초대·채팅·마이크 아이콘](data/play_log.csv "Q9"), [PING](data/play_log.csv "Q141")이 있다. [관찰] [총을 고를 때 다른 사람의 Boost Tanks +6 MPH 알림](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2745s)이 나왔다. [기지 통로에서 동료의 투구](https://www.youtube.com/watch?v=NWm38NbYiUw&t=1879s)가 왼쪽 시야를 크게 가린다. 협동은 개인의 시야를 빌리기도 하고 가리기도 한다.

[추정] [탄종을 묻고 나누는 설명](https://roadtoarea51.wiki/guides/road-to-area-51-multiplayer)이 있다. [미확인] 팀 전용 음성, 탄약·현금·폐품 소유권, PvP와 직접 거래. 물건을 바닥에 놓는 것과 소유권을 넘기는 것은 별개다.

[해석] 먼저 출발해 동료를 남기거나 매각용 사체를 태워 갈등이 생길 수 있다. **악의적 방해와 의사소통 실패를 구분**하려면 떠날 때 탑승 누락 인원, 핑 이후 복귀 지연, 재접속과 다음 파티 유지까지 기록해야 한다. 활동량·속도·돌발 상황의 실제 인원별 차이는 미확인이다.

<!-- page 057 -->

<a id="c14"></a>

**이어서 볼 추가 분석** · [A1. 유저 연령대와 커뮤니티 운영](#a1-유저-연령대와-커뮤니티-운영) · [A2. 시간대로 본 지역과 Discord 공지, 새해 코드](#a2-시간대로-본-지역과-discord-공지-새해-코드)

[확인] 새해 업데이트 내용은 Roblox 공식 이벤트 글에도 공개돼 있어 Discord 밖에서 읽을 수 있다. 글 끝에서는 버그와 의견을 커뮤니티로 안내한다.

[미확인] Discord 공지의 원문과 새해 코드 다섯 개의 보상. 중계 사이트의 요약과 코드 목록 일곱 곳을 찾아봤지만 보상이 없었다. 상점의 코드 입력칸에 직접 넣으면 확인할 수 있다.

[미확인] 스크립트 부정행위에 대한 대응. 게임 설명, 공식 이벤트 글과 공지 요약 8건에 차단 기준이 없었다. 제작사에 묻거나 Discord의 규칙 채널을 봐야 한다.

## 9. 라이브 운영

### CHAPTER 23. 업데이트와 라이브 서비스

#### 도감에서 출발해 목적지까지 바꾸는 18일

[확인] 게임 안 [공지 목록](data/play_log.csv "P8")의 주요 날짜는 12월 6·12·19·24일이다. [관찰] [보존된 행사 시각](https://pluvarion.com/games/10776816185/events/)에서 시작 간격은 약 6일 1시간, 7일, 5일이다. 실제 서버의 배포 완료 시각은 공개되지 않았다. 아래 시각은 UTC이며 종료된 행사 세부 내용은 보존본과 대조했다. [제작부터 예고까지 44행](data/updates.csv)

|2026년 일정|추가하거나 바꾼 내용|현재도 대조할 수 있는 단서|
|---|---|---|
|11/15\~12/5|[확인] 경험 생성, 부활과 패스 등록, 11/30 첫 구간과 본선 배지, 12/5 VIP·Cosmic Racer.|[경험](https://games.roblox.com/v1/games?universeIds=10776816185) · [배지](https://badges.roblox.com/v1/universes/10776816185/badges?limit=100&sortOrder=Asc) · [패스](https://apis.roblox.com/game-passes/v1/universes/10776816185/game-passes?passView=Full&pageSize=100). 등록만으로 일반 공개일이나 첫 판매일을 정할 수 없다.|
|12/6 21시 Release Patch 1|[추정] [보존 공지](https://pluvarion.com/games/10776816185/events/area51-release-patch-1--1YxhoRuzFvw/)에 도감과 보상, 숨은 포탑과 가속 기능이 있는 한정차, 콘솔 지원·모바일 개선, 그룹 코드.|[확인] [도감](data/play_log.csv "Q9")에서 만남과 처치 기록을 구별한다. 해당 차량과 Cosmic Racer의 일치 여부는 [미확인]이다.|
|12/12 22시 Update 1|[추정] [주차장·꾸미기·부양정](https://pluvarion.com/games/10776816185/events/), 신규 직업 둘과 상자·Mythical 전리품, 추가 엔딩. [로켓 과학자](https://roadtoarea-51.wiki/guides/rocket-scientist-class/)·[Speedster](https://roadtoarea-51.wiki/guides/speedster-class/)가 후보.|[확인] 도시와 달 배지·Hovercraft 상품은 당일 먼저 등록됐다. 선물용 가방 등록은 11월이라 선물 기능의 첫날은 별개다.|
|12/19 22시 Christmas Pt.1|[추정] [달력·휠·일일 목표](https://roadtoarea-51.wiki/guides/christmas-part-1/), Foreman·Hotshot·Astronaut와 [한정 차 두 종](https://nerdschalk.com/road-to-area-51-toy-truck-and-frostline-51/), 성탄 적·동료와 새 결말.|[확인] [계절 과제](data/play_log.csv "Q155")에 Krampus와 St. Nick 관련 목표가 있다. 산 배지 등록은 24일이라 산길의 실제 첫날은 미확인이다.|
|12/24 22시 North Pole|[확인] [설원과 엘프, 산타 구출](https://www.roblox.com/events/261949649728963346), Yeti·Swordsman·Cowboy·Santa, Night Runner·High Command·Candy Cruiser와 눈송이 차, 번들 넷.|[모드 선택](data/play_log.csv "Q165")과 [별도 뉴스](data/play_log.csv "Q174"). 공지의 Artic Crawler와 [차고의 Snow Crawler](https://nerdschalk.com/road-to-area-51-snow-crawler/)는 두 차로 세지 않았다.|

> **핵심 인사이트 · 첫 주는 같은 판에 기록을 남긴다. 다음 주는 안 가 본 길을 열고 성탄에는 출발 전부터 지도 선택을 바꾼다.** [해석] 본선을 유지한 채 다시 와야 할 이유의 크기와 적용 시점을 바꾼다.

<!-- page 095 -->

#### 무엇이 언제 끝나는가

![Q8 · 동료 도감에 성탄 11일과 북극 3일이 동시에 남아 있다.](figures/Q8.jpg) ![Q181 · 북극 출발지는 1월 2일 종료를 안내한다.](figures/Q181.jpg)

|운영 시간|공개 근거와 해석|
|---|---|
|무료 상자·2배|[확인] [안내](https://www.roblox.com/events/261949649728963346)에 성탄 당일 매시간 상자와 주말 스탬프 배수가 있다. [관찰] [별도 행사](https://pluvarion.com/games/10776816185/events/christmas-day--6WYt37G1oOF/)는 12/25 14시\~28일 14시다. 72시간 내내 매시간 지급한 근거는 없다.|
|북극 공지와 모드|[확인] [플랫폼 행사](https://apis.roblox.com/virtual-events/v1/universes/10776816185/virtual-events?limit=50)는 12/31 22시 종료 예정. [로비](data/play_log.csv "P21")에서 12/30 07시대에 2D 14H가 남았다. [추정] 약 62시간 뒤는 한국 시각 1/2 오전이라 출발지 문구와 맞는다. [미확인] 파티 생성·진행 판·보상 수령의 실제 마감.|
|다음 일정|[확인] 12/27 Final Ten Tank, 12/29 Cube Root Tank 등록. [새해 행사](https://www.roblox.com/events/8899582766444839580)는 12/31 22시\~1/7 22시 예정. 조사일 현재 후속 보상과 1/1 별도 행사 여부는 [미확인]이다.|

##### 버그와 수치 조정에 남은 빈칸

[추정] [패치 요약](https://kodegg.com/en/roblox/road-to-area-51/updates/)에 로비 경량화·차량 확인 화면, 신규 서버의 솔로 재접속 및 Cosmic Racer 부품 배치 수정이 있다. 12/6의 50건 이상은 오류와 편의 개선 합계다. [확인] [12/24 공지](https://www.roblox.com/events/261949649728963346)도 두 범주를 언급한다.

[미확인] 재접속과 전멸 후 복귀는 다른 상태다. 동일 계정의 전후 빌드로 시험해야 수정 범위를 알 수 있다. 일시적 배수와 [달력 복구 가격](data/play_log.csv "Q147")만으로 기본 획득률·피해량·연료 소모율의 조정을 입증할 수 없다.

<!-- page 096 -->

#### 하루 증가율은 Update 1, 동접 수준은 성탄 1부

![시간창을 바꾸면 보상 행사의 전후 부호가 달라진다](figures/event-windows.svg)

[관찰] [공개 차트](https://www.rolimons.com/game/115862955981341)에서 각 행사 시작 직전의 정각을 기준으로 양쪽 24개 정각 평균을 비교했다. 경계 정각 자체는 평균에서 뺐다. 순증은 각각 경계에 이르는 24시간과 이후 24시간의 누적값 차이다. 12/6의 직전 자료는 없다. [6\~72시간 검산표](data/market_windows.csv)

|행사|이전 → 이후 평균 동접|방문 순증 변화|즐겨찾기 순증 변화|
|---|---:|---:|---:|
|12/12|104,957 → 120,426 · **+14.7%**|+9.5%|−10.0%|
|12/19|115,569 → **123,302** · +6.7%|+9.5%|−13.6%|
|12/24|79,420 → 72,787 · −8.4%|−5.2%|−25.3%|
|12/25|72,911 → 78,191 · +7.2%|+3.1%|+12.3%|

[해석] 둘째와 셋째 토요일은 직후 6시간 기준으로 모두 하락했다. 12/19의 직후 하루는 직전 주 같은 시간대보다 2.4% 높다. 출시 전후 하루를 비교할 때보다 같은 요일끼리 비교한 상승 폭이 작다.

[관찰] 12/25 보상 시작 후 48시간은 −6.1%, 전주 같은 48시간과 비교하면 −35.4%다. 직후 하루의 방문 천 회당 즐겨찾기 순증은 1.26→1.38로 개선됐다. [미확인] 공휴일·추천 노출·기존 추세와 북극 모드가 겹친다. 보상으로 새로 복귀한 인원은 분리할 수 없다.

<!-- page 097 -->

#### 돌아와서 상자만 열었는가, 트럭도 탔는가

[해석] 12월의 운영이 누구의 다음 행동을 바꿀지 구별하려면 활동을 계정 단위로 이어야 한다. 보상 수령 직후 나간 플레이어도 방문 수는 올릴 수 있다. 다음은 [측정 제안](data/experiments.csv)이다.

|대상과 장치|기대하는 다음 행동|반대 신호와 필요한 비교|
|---|---|---|
|처음 접속 · 로비 전시와 도감|[동행자 빈칸](data/play_log.csv "Q8")을 보거나 친구의 트럭에 탑승한다. 첫 구조까지 시간이 얼마나 걸리는지 본다.|쇼핑·달력에서 멈추고 PLAY에 이르지 않는다. 파티 초대 유무와 입력 기기별로 나눈다.|
|실패 후 돌아온 사람 · 과제|초반 성과를 직업으로 바꿔 같은 장애물을 다시 통과한다. [잔액](data/play_log.csv "Q148")과 일일 과제가 함께 보인다.|과제를 받고 나간다. 보상 수령 뒤 10분 안에 실제 출발했는지, 첫 위험 구간을 넘었는지 묶어 본다.|
|기존 완주자 · 분기와 직업|기존 경로의 실패 원인을 알고 갈림길을 준비한다. [직업 조건 질문](https://www.youtube.com/watch?v=N8t2__5-Cjw&lc=UgzGTkTZM-Kh9tJX1LJ4AaABAg)은 단서다.|입구까지 갔지만 조건이 맞지 않는다. 포기와 본선 복귀를 구분하고 다음 판의 선택을 본다.|
|시즌 복귀자 · 북극 지도|[눈사태](https://www.youtube.com/watch?v=m0ImEoWfzhE&t=2274s) 같은 새 목표를 보고 한정 수집품을 남긴다.|시즌 종료 뒤 활동이 사라진다. 마지막 시즌 접속 후 7일 이내 일반 모드 출발 계정을 센다.|

##### 반응의 크기와 지속성을 따로 판정한다

[관찰] [무료 보상 종료](data/market_windows.csv) 직후 6시간 평균 동접은 31.7% 올랐지만, 하루는 11.8% 낮았다. 종료 직후 급증을 보상 철회의 성공으로 읽으면 시작 때 같은 실수를 하게 된다.

> **핵심 인사이트 · 복귀의 최소 성공 단위는 다음 판에서 달라진 행동이다.** [해석] 판매·수령, 재출발, 다른 정차를 각각 센다. 세 행동이 같이 늘 때만 보상이 여정에 기여했다고 볼 여지가 커진다. 비교 집단과 재방문 로그는 [미확인]이다.

<!-- page 098 -->

<a id="c24"></a>

## 10. 경쟁작과 포지션

### CHAPTER 24. 경쟁작과 장르 비교

#### 이 주의 활동과 누적 성과는 어떤 차이가 있나

![네 작품의 최근 7일과 24시간 최고 동접, 조사 시점 동접](figures/competitors.svg)

[확인] 2026년 12월 30일 **07:32:03 UTC**에 Roblox 여섯 작품을 한 묶음으로 [동접·방문](https://games.roblox.com/v1/games?universeIds=10776816185,5650396773,7018190066,10767732058,5221411178,10777975337)과 [투표](https://games.roblox.com/v1/games/votes?universeIds=10776816185,5650396773,7018190066,10767732058,5221411178,10777975337) 각각 조회했다. [관찰] 위 그래프의 두 최고값과 아래 체류 분은 07:34경 각 Rolimon’s 표시다. 그래프는 동접 상위 네 작품이다. [수치별 조회 시점과 정의](data/competition_metrics.csv)

|작품|동접|누적 방문|찬성|체류(분)|
|---|---:|---:|---:|---:|
|[Road to Area 51](https://www.roblox.com/games/115862955981341/Road-to-Area-51)|**40,992**|214,958,152|94.05%|[12.47](https://www.rolimons.com/game/115862955981341)|
|[Dead Rails](https://www.roblox.com/games/116495829188952/Dead-Rails)|22,909|6,755,447,831|92.52%|[17.28](https://www.rolimons.com/game/116495829188952)|
|[Cross Country](https://www.roblox.com/games/89144409092527/Cross-Country)|14,472|51,122,482|82.05%|[12.17](https://www.rolimons.com/game/89144409092527)|
|[a dusty trip](https://www.roblox.com/games/16389395869/a-dusty-trip)|8,950|2,700,204,388|90.00%|[10.99](https://www.rolimons.com/game/16389395869)|
|[The Long Drive · Roblox](https://www.roblox.com/games/15148247111/The-Long-Drive)|46|104,910,640|80.80%|[10.67](https://www.rolimons.com/game/15148247111)|
|[Road Trip · Malt Studio](https://www.roblox.com/games/130630543543658/Road-Trip)|7|87,730|91.39%|미확인|

[해석] 본작은 Dead Rails 대비 동접이 1.79배, 누적 방문은 3.18%다. 최근 7일 최고 동접은 112,324 대 44,864였고, 각 작품 추적 기간의 최고는 145,523 대 1,476,198이다. 최근 활동의 강세와 장기 누적의 격차가 공존한다.

[미확인] 추천 노출·서비스 기간·업데이트·휴일을 통제하지 못했다. Malt Studio의 209표와 본작의 136,395표는 작은 의견 변화에 대한 민감도가 다르다. 앞선 1장의 07:00 동접 42,017과 이 표는 시점이 다른 스냅샷이다.

<!-- page 099 -->

#### 서로 다른 일곱 목적지와 첫 조작

[해석] 같은 이름이라도 차량 생존과의 관련성을 먼저 확인했다. [재난·티켓 중심 Road Trip](https://www.roblox.com/games/12637865770/Road-Trip)과 [erjihs의 The Long Drive](https://www.roblox.com/games/7159513581/The-Long-Drive)는 제외했다. 식별 숫자는 Roblox의 Place 또는 Steam의 App ID다.

|게임과 ID|핵심 재미와 목표 [확인·해석]|플레이 초반과 판 길이|
|---|---|---|
|[본작](https://www.roblox.com/games/115862955981341/Road-to-Area-51) 115862955981341|51마일 뒤 기지를 향한다. 목표가 정해져 있어 트럭을 세울 만한 곳을 고르는 판단이 커진다.|[확인] A는 총좌 제작, B는 생략. 1인 실패 10·13분. [관찰] [일반 경로 성공](data/run_results.csv) 여섯 건 36\~105분.|
|[a dusty trip](https://www.roblox.com/games/16389395869/a-dusty-trip) 16389395869|사막을 더 멀리 달린다. [25,000m](https://badges.roblox.com/v1/universes/5650396773/badges?limit=100&sortOrder=Asc) 유령 마을과 [30,000m](https://apis.roblox.com/virtual-events/v1/universes/5650396773/virtual-events?limit=50) 위성 지점이 있다.|[추정] [2024년 공략](https://progameguides.com/roblox/how-to-fix-your-car-in-a-dusty-trip-roblox/)은 바퀴·엔진·라디에이터를 먼저 조립한다. 현행 필수 순서 미확인.|
|[Dead Rails](https://www.roblox.com/games/116495829188952/Dead-Rails) 116495829188952|치료제가 있는 멕시코로 향한다. [80km와 다리](https://badges.roblox.com/v1/universes/7018190066/badges?limit=100&sortOrder=Asc)를 목표로 열차의 방어를 맡는다.|[추정] [2025년 공략](https://progameguides.com/roblox/ultimate-dead-rails-beginners-guide/)은 초반에 석탄을 사고 도중 대체 연료를 확보한다.|
|[Road Trip](https://www.roblox.com/games/130630543543658/Road-Trip) 130630543543658|Malt Studio. 보스를 넘어 Happy Town으로 탈출한다. [페리 탑승](https://badges.roblox.com/v1/universes/10767732058/badges?limit=100&sortOrder=Asc)도 목표다.|[확인] 동료와 차를 준비한다. [미확인] 조립 절차와 필수 안내, 완주 기록.|
|[The Long Drive](https://www.roblox.com/games/15148247111/The-Long-Drive) 15148247111|korazinas. Svintus를 피하며 상자를 갖고 Almaty로 간다.|[확인] [첫 상자와 틀린 방향](https://badges.roblox.com/v1/universes/5221411178/badges?limit=100&sortOrder=Asc)에 배지가 있다. [미확인] 첫 조작 순서와 완주 기록.|
|[Cross Country](https://www.roblox.com/games/89144409092527/Cross-Country) 89144409092527|Albie’s Arcade. 서부 해안의 어머니 집으로 귀가한다. 부제에 Road Trip이 있다.|[확인] Bellhaven에서 빠져나온다. [미확인] [11장](https://badges.roblox.com/v1/universes/10777975337/badges?limit=100&sortOrder=Asc)을 연이어 끝내는 시간.|
|[The Long Drive](https://store.steampowered.com/app/1017180/The_Long_Drive/) 1017180|Genesz의 Steam판. 사막을 자유롭게 달리고 차 안의 물체를 다룬다.|[확인] 거울과 차창 등 직접 조작 강조. [미확인] 같은 의미의 단판과 최종 조건.|

[미확인] 동등한 판별 시간 자료가 없다. [Dusty 영상 설명](https://www.youtube.com/watch?v=Uy-1Vul5ahc)의 7:08 재시도와 [Dead Rails 설명](https://www.youtube.com/watch?v=f8cpt9MYmD4)의 48:37 마지막 구간은 편집 시각뿐이다. 비교작을 직접 플레이한 기록으로 쓰지 않았다.

<!-- page 100 -->

#### 정차한 뒤에 무엇을 고치고 무엇을 찾나

[해석] 상·중·하는 **조작이 얼마나 까다로운지, 진행에 그 행동이 얼마나 필요한지**를 나타낸다. 실제 시간 비율은 본작의 [행동 표본](#c05)에만 있다. 세부 규칙의 등급과 자료 연도는 [20개 항목 × 7작품 원표](data/competition.csv)에서 셀 단위로 구분했다.

|작품|조작 · 차량 관리|파밍·전투·탐험|멀티 의존과 반복의 이유|
|---|---|---|---|
|본작|중상 · 중상. 조향·사격·하차가 경합. 폐품은 장갑·총좌·용량 중 선택한다.|상·상·중상|중. [혼자 성공](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=4433s) 가능. 정차와 엄호를 나누며 못 구한 동료와 다른 결말을 찾는다.|
|Dusty|상 · 상. 초기 공략의 부품 배치·오일·냉각수·과열. [차량 복원과 판매](https://badges.roblox.com/v1/universes/5650396773/badges?limit=100&sortOrder=Asc)도 있다.|상·중상·상|중. 부품 찾기와 장착을 나눌 수 있다. 거리 기록과 복원, 시즌 차를 얻으러 간다.|
|Rails|중 · 중상. 방향 선택은 제한되고 열차의 용접·기관 관리가 중요하다.|상·상·중상|중상. 방어 중 치료와 기관 운전을 나누고 [직업 숙련과 무한 모드](https://apis.roblox.com/virtual-events/v1/universes/7018190066/virtual-events?limit=50)에 도전한다.|
|Trip|중상 · 중상. 주유와 차체 수리, 충돌·사격·판매가 겹친다.|상·상·중상|중. 동행 중심 소개이며 솔로 가능 범위는 [미확인]이다. 다이아몬드로 다음 직업과 차를 고른다.|
|Drive R|중상 · 중 추정. 조명·경적·버리기 등 9종 명령 안내와 연료 고갈 배지.|중상·중·상|[미확인] 서버 100명으로 동승을 판단하기 어렵다. 비밀 상자와 편지, 밤의 변화가 목표다.|
|Cross|중상 · 상. 스테이션왜건의 타이어·엔진·연료와 식량을 챙긴다.|상·중상·상|중상. [운전·치료·정비 직업](https://apis.roblox.com/game-passes/v1/universes/10777975337/game-passes?passView=Full&pageSize=100). 귀가 후에도 기념품 30개와 거리 도전이 남는다.|
|Drive S|상 · 낮음. 실내 자유 조작이 많고 [소개](https://store.steampowered.com/app/1017180/The_Long_Drive/)는 완충 약 500km를 예로 든다.|중하·하·상|낮음. 상점은 싱글플레이 명시. 달라지는 길과 사물을 갖고 다른 여정을 만든다.|

[해석] 이 표에서 **Drive R은 Roblox, S는 Steam**이다. 본작과 Rails 모두 움직이는 거점에서 방어를 준비한다. 본작은 놓칠 수 있는 도로 출구 때문에 운전 중 경로 자체가 팀의 협의 대상이다. [직접 본 갈림길](data/play_log.csv "Q257") · [우측 출구](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2955s)

<!-- page 101 -->

#### 같은 도로도 반복하는 이유와 제작 부담이 다르다

[해석] 아래는 공개된 성장·무작위 요소를 바탕으로 조작성과 촬영 적합성, 개발 부담을 비교한 것이다. 압력과 목표가 한 화면에 보이는 장면을 숏폼에 유리하다고 봤다. 버튼 충돌·프레임과 실제 영상 전환율은 비교작에서 측정하지 않았다.

|작품|성장과 변화 요소|모바일 · 숏폼|구현 난도와 주요 비용|
|---|---|---|---|
|본작|스탬프·직업·구조 기록. [시즌 상자](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-polar-vault-crates-shot-09-c13a366e-wm-br.jpg) 확률과 본선 배치 변화는 별개다.|중 · 상. 터치 가능. 조작이 몰리는 출구와 거대 적은 화면으로 읽기 쉽다.|상. 움직이는 짐칸의 총좌·승객·아이템과 동료 상태.|
|Dusty|[클래스와 계절 차](https://apis.roblox.com/virtual-events/v1/universes/5650396773/virtual-events?limit=50). 배회 동물과 추첨이 있다.|중하 · 상. 정밀 조립은 작을수록 어렵다. 시동 전후의 변화가 크다.|상. 차종별 조립 위치·부품 고장과 장거리 환경.|
|Rails|숙련도와 Bonds. [무한 모드의 지형과 거점 재생성](https://apis.roblox.com/virtual-events/v1/universes/7018190066/virtual-events?limit=50).|중 · 상. 조향은 줄고 용접과 사격은 남는다. 열차 방벽이 두드러진다.|상. 설치물·열차 이동과 적의 접근 경로.|
|Trip|다이아몬드·직업·차 교체. [재입고·추첨](https://apis.roblox.com/developer-products/v2/universes/10767732058/developerproducts?limit=100).|[지원 명시](https://www.roblox.com/games/130630543543658/Road-Trip) · 중상. 터치 배치는 미확인이다. 좀비 돌파와 페리 탈출.|상. 차체 상태·무리 충돌·동승자 동기화와 저장.|
|Drive R|[임의 환경 변화](https://www.roblox.com/games/15148247111/The-Long-Drive)를 명시한다. 계정 성장 범위는 미확인이다.|미확인 · 중상. 잘못 든 길과 야간 적이 장면을 바꾼다.|중상. 변하는 지형과 차량·캐릭터 상태.|
|Cross|[직업과 장비 XP](https://apis.roblox.com/developer-products/v2/universes/10777975337/developerproducts?limit=100). 무한 모드의 난도 상승과 난수 규칙을 구분한다.|중 · 상. 직접 정비는 터치 부담, 귀가와 고장 대비는 강점이다.|상. 고장·수리·직업에 따른 상태와 장별 진행.|
|Drive S|[임의 생성 사막](https://store.steampowered.com/app/1017180/The_Long_Drive/). 계정 수집의 영속성은 미확인이다.|Windows · 중상. 물체를 떼는 장면은 짧고 긴 정속 주행은 맥락이 필요하다.|상. 지형·시점과 자유 물체의 물리 상호작용.|

[미확인] 전리품과 적·지형의 분포, 시드가 만드는 차이는 본작을 포함해 모두 확인되지 않았다. [Steam 테스트 브랜치](https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=1017180&count=20&maxlength=850&feeds=steam_community_announcements)의 12/25\~27 엔진 이전과 변속·조향 공지는 일반판과 구별했다.

<!-- page 102 -->

#### 두 작품에서 같은 가격을 받은 부활

[확인] 12/30 07:32\~37 UTC의 Roblox 등록 수와 표시 가격이다. 통화는 Robux다. 상품은 개발자 상품과 패스를 구분했다. 한정 외형, 선물, 지난 시즌과 판매 중지 건을 포함한다.

|작품|플랫폼 배지|상품 + 패스|등록 사례와 규모의 기준|
|---|---:|---:|---|
|본작|[6](https://badges.roblox.com/v1/universes/10776816185/badges?limit=100&sortOrder=Asc)|[443](https://apis.roblox.com/developer-products/v2/universes/10776816185/developerproducts?limit=100) + [8](https://apis.roblox.com/game-passes/v1/universes/10776816185/game-passes?passView=Full&pageSize=100)|가방 79, 자가 부활 45, 팀 부활 200. 게임 안에는 별도로 [배지 71개](data/play_log.csv "Q13").|
|Dusty|[109](https://badges.roblox.com/v1/universes/5650396773/badges?limit=100&sortOrder=Asc)|[289](https://apis.roblox.com/developer-products/v2/universes/5650396773/developerproducts?limit=100) + [39](https://apis.roblox.com/game-passes/v1/universes/5650396773/game-passes?passView=Full&pageSize=100)|추가 가방 499, 미니건·SUV 각 599. 거리와 복원·보스·시즌이 섞인다.|
|Rails|[22](https://badges.roblox.com/v1/universes/7018190066/badges?limit=100&sortOrder=Asc)|[25](https://apis.roblox.com/developer-products/v2/universes/7018190066/developerproducts?limit=100) + [4](https://apis.roblox.com/game-passes/v1/universes/7018190066/game-passes?passView=Full&pageSize=100)|보관 +5는 95, 자가 부활 45, 팀 부활 200. 10\~80km와 특수 적이 있다.|
|Trip|[5](https://badges.roblox.com/v1/universes/10767732058/badges?limit=100&sortOrder=Asc)|[24](https://apis.roblox.com/developer-products/v2/universes/10767732058/developerproducts?limit=100) + [4](https://apis.roblox.com/game-passes/v1/universes/10767732058/game-passes?passView=Full&pageSize=100)|무한 가방 599, 부활과 차체·연료 회복 29. 마을과 페리 목표가 있다.|
|Drive R|[15](https://badges.roblox.com/v1/universes/5221411178/badges?limit=100&sortOrder=Asc)|[1](https://apis.roblox.com/developer-products/v2/universes/5221411178/developerproducts?limit=100) + [0](https://apis.roblox.com/game-passes/v1/universes/5221411178/game-passes?passView=Full&pageSize=100)|Reset 50. 상자와 연료, 편지 발견이 기록된다.|
|Cross|[26](https://badges.roblox.com/v1/universes/10777975337/badges?limit=100&sortOrder=Asc)|[91](https://apis.roblox.com/developer-products/v2/universes/10777975337/developerproducts?limit=100) + [12](https://apis.roblox.com/game-passes/v1/universes/10777975337/game-passes?passView=Full&pageSize=100)|가방 59, 정비사 119, 부활 11, 팀 부활 41. 장 진행과 30개 기념품.|

[확인] [Steam의 The Long Drive](https://store.steampowered.com/app/1017180/The_Long_Drive/)는 2019년 얼리 액세스, 미국 정가 $15.99·당일 $3.99다. [07:32:04 UTC 동접 989명](https://api.steampowered.com/ISteamUserStats/GetNumberOfCurrentPlayers/v1/?appid=1017180)이다. 차량·장소 총수, Roblox 방문과 호환되는 수치는 [미확인]이다.

[해석] **부활 두 가격이 Rails와 정확히 같다.** 상품 가짓수 차이는 더 크다. 본작의 443개에서 선물용 191개를 빼면 252개이고, 이 가운데 전차 74개가 있다. 가격·카탈로그만으로 핵심 가치나 지불 의향을 구분하기 어렵다.

[해석] 부활을 다른 단위로 봐도 차이가 난다. 네 명이 모두 개인 부활을 한 번씩 사면 본작과 Rails는 45×4 = 180으로 팀용 200보다 20이 낮다. Cross는 11×4 = 44로 팀용 41보다 3이 높다. [미확인] 팀 상품이 살리는 대상·각자의 조작 가능 시간과 구매자가 다른 만큼 가격만으로 어느 쪽이 유리한지 단정할 수 없다.

[미확인] 가격 책정의 선후 관계, 전환율, 지출 상위층과 순매출. 배지 수와 활동·맵의 개수도 일대일로 대응하지 않는다. [개별 수집 경로](data/competition_metrics.csv)에서 페이지를 넘겨 합산한 수와 판매 가능 수를 구분했다.

<!-- page 103 -->

#### 누구와 어디까지 왔는지가 남는다

> **핵심 인사이트 · 연료가 될 것과 동료가 될 것을 같은 길에 둔 점이 강하다.** [해석] 사체로 당장 거리를 벌지, 차에서 내려 산 사람을 태울지에 따라 수십 분 뒤 같은 차 안의 일이 달라진다.

|장르에서 이미 보이는 것|본작에서 달라지는 결정|경쟁 우위의 한계|
|---|---|---|
|[사막의 자동차 조립](https://progameguides.com/roblox/how-to-fix-your-car-in-a-dusty-trip-roblox/)|[확인] [A의 총좌](data/play_log.csv "P105")와 [B의 생략](data/play_log.csv "Q78") 모두 출발했다. [해석] 달릴 수 있는 차를 만든 다음에 화력·방호·용량 중 먼저 살 것을 정한다.|차를 조립하고 물리적으로 시험하는 재미를 찾는 사람에게는 출발 절차가 단순할 수 있다.|
|[움직이는 열차 거점](https://progameguides.com/roblox/ultimate-dead-rails-beginners-guide/)|[관찰] [구조 대상](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=675s)이 [쓰러진 플레이어를 살리는 동료](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1875s)로 돌아온다. [해석] 이동 방어에 특정 인물과의 관계가 남는다.|[유사성 비판](https://www.youtube.com/watch?v=oyCHvpXDjE0&lc=Ugz72vWiBh1srHUR3Xt4AaABAg)처럼 익숙한 진행 구도는 첫 정차 전에 차이로 읽히지 않을 수 있다.|
|[탈출·급유·판매](https://www.roblox.com/games/130630543543658/Road-Trip)와 [귀가·직업](https://www.roblox.com/games/89144409092527/Cross-Country)|[관찰] [기지](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4525s)와 [산타](https://www.youtube.com/watch?v=m0ImEoWfzhE&t=2336s)에서 도착한 장소와 동행자가 결산에 놓인다. 같은 장비 준비도 끝에서 다르게 쓰인다.|[해석] 경로마다 새 적과 보상 검증이 따른다. 기능의 개수나 독점 보유를 입증한 비교는 아니다.|

##### 목적지를 빼 본 두 사례

[확인] [Cross Country](https://apis.roblox.com/virtual-events/v1/universes/10777975337/virtual-events?limit=50)의 12/12\~15 무한 모드는 어머니 집을 빼고 거리별 위협을 내세웠다. [Dead Rails](https://apis.roblox.com/virtual-events/v1/universes/7018190066/virtual-events?limit=50)의 5/9\~23 공지는 종점 전초기지를 강해지는 요새로 바꾸고 탐색 지점을 재생성한다. 행사 ID는 각각 397207446808035946과 6397082057301951107이다.

[해석] 두 작품 모두 결승선을 지우면서 새 기준을 제시했다. 본작은 도착 직전 재고를 모두 써 버리는 판단과 누구와 함께 돌아왔는지가 약해질 수 있다. 두 대조 모드의 잔존 효과와 본작의 실제 무한 모드 수요는 [미확인]이다.

<!-- page 104 -->

<a id="crank"></a>

## 11. 제작 시사점

### 시스템 중요도와 의존 관계

#### 한 가지씩 뺄 때 여정이 어떻게 달라지는가

[해석] 평가 단위는 팀이 같은 목표로 묶어 변경할 수 있는 기능 35개다. 등급은 **그 기능만 뺀 뒤 이용자의 핵심 판단이 남는지**를 기준으로 정했다. 지원하는 다른 기능이 없어지면 최소한의 대체 조작을 허용했다. 플랫폼 접속과 기본 입력·계정 안전은 모든 조합에 필요한 공통 기반이다.

|등급|제거할 때의 판단|경계에 있는 사례|
|---|---|---|
|S · 7개|목적지로 가는 과정에서 ‘정차해서 챙기고 다시 달릴지’라는 핵심 결정이 무너진다.|연료가 0이어도 차는 간다. 연료 규칙을 없애면 저속 탈출과 물건을 태울 선택까지 사라진다.|
|A · 14개|핵심 반복은 남아도 기억할 장면, 함께할 이유 또는 주요 이용자의 접근성이 크게 줄어든다.|[혼자도 성공](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=4433s)한다. [방어와 구출의 분업](https://www.youtube.com/watch?v=NWm38NbYiUw&t=1053s)은 크게 줄어든다.|
|B · 10개|특정 길·직업 외 보상, 편의나 반복 동기의 폭이 좁아진다.|북극이 사라져도 일반 경로가 남는다. 시즌 복귀를 목표로 하면 중요도가 달라진다.|
|C · 4개|한 판의 핵심 판단에 직접 미치는 영향이 작다.|[TV](https://www.youtube.com/watch?v=5Ryfjf2VcaM&t=44s)는 짧은 영상의 강한 소재다. TV를 끄는 기능을 빼도 수거와 매각은 남길 수 있다.|

##### 평가표의 열을 읽는 법

- **재미·유입·시간·반복·수익·소셜·확산**은 클수록 해당 경험이나 접점에 기여할 여지가 크다. 1\~3은 간접 또는 일부 상황, 4\~6은 조건부, 7\~8은 자주 개입, 9\~10은 핵심 장면 또는 직접적인 경로다.
- **개발·유지**는 높을수록 부담이 크다. 한 조건·화면은 낮게, 여러 이용자·공간·장비를 동시에 다룰수록 높게 줬다. 20장의 기술 별점은 구현 과제별이고 여기는 기능별 비교다.
- **의존**은 ‘1 + 연동 입력 종류 수 × 2’, 최대 10이다. [35개 × 10축 근거](data/systems.csv) · [116개 연결](data/dependencies.csv). [미확인] 실제 제작비·매출·유입 기여율은 공개되지 않았다.

<!-- page 105 -->

#### S 등급 · 7개만 남겨도 완주와 전멸이 성립한다

[해석] 35개 중 7개가 정확히 20%다. 기본 차 한 대·공격 수단 하나·단일 목적지로 제한한다. 06은 최소한의 교환과 보급을 포함한다. 직접 판매가 사라져도 물건마다 다른 가치를 얻는 대안이 있다면 06의 판단을 일부 보존할 수 있다.

|ID · 시스템|등급|재미|유입|시간|반복|수익|소셜|확산|개발|유지|의존|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|01 목적지와 거리|S|10|10|9|7|3|8|9|3|2|3|
|02 트럭 운전·차체|S|10|10|10|7|8|9|10|10|9|3|
|03 정차·승하차·도보|S|10|5|9|7|3|9|8|7|6|3|
|04 수색·가방·적재|S|10|7|10|8|8|9|9|8|8|3|
|05 연료와 대체 투입|S|10|7|9|7|4|8|8|4|4|5|
|06 거점 매각·재보급|S|9|5|9|8|5|8|6|6|7|5|
|07 적·피해·전멸|S|10|8|9|8|8|9|9|8|8|5|

|기능|관찰 근거 또는 확인한 표시|제거했을 때의 변화 [해석]|
|---|---|---|
|01|[51마일](https://www.roblox.com/games/115862955981341/Road-to-Area-51)·[51.0 MI](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4525s)|도착의 공통 약속이 사라진다. 주유의 목적은 오래 버티기로 바뀐다.|
|02|[77 MPH](data/play_log.csv "Q78")·[터치 주행](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=155s)|걸음과 물자 운반만 남는다. 속도에 따라 정차 기회가 닫히는 감각을 잃는다.|
|03|[짐칸 위협](data/play_log.csv "Q262") → [하차](data/play_log.csv "Q263")|창밖의 구조물에 들어갈 수 없다. 정차 시 운전석을 누가 비울지 고민할 이유가 사라진다.|
|04|[가방](data/play_log.csv "Q43")·[사체 12구](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=3135s)|가방의 마지막 한 칸을 누가 무엇에 쓸지 정할 필요가 없어진다.|
|05|[사체 $12](data/play_log.csv "Q202") → [33%](data/play_log.csv "Q204")|기름이 귀해야 매각할 물건을 태우는 선택과 저속 탈출이 의미가 있다.|
|06|[$180 판매](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=629s)·[200 FULL](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=1571s)|값비싼 짐의 종착점이 사라진다. 물건이 다음 마을에서 전투력이 되는 고리가 끊긴다.|
|07|[모텔 피격](data/play_log.csv "Q142") → [다운](data/play_log.csv "Q143")|정차가 공짜 수익에 가까워진다. 차로 돌아올 시점과 실패할 위험이 약해진다.|

10점 기준의 [해석]이다. 점수가 높으면 앞 일곱 열은 기여, 뒤 세 열은 부담이 크다. [축별 이유](data/systems.csv) · [계산값](data/system_scores.csv)

<!-- page 106 -->

#### A 등급 · 운전자의 빈손을 채우는 사람과 장비

[해석] 08\~14는 네 사람이 동시에 할 일을 늘린다. 09와 14는 따로 볼 때와 묶을 때의 효과가 다르다. NPC 구조만 남기면 첫 만남의 목표가 되고 소생까지 연결하면 손해를 감수했던 이유가 뒤늦게 돌아온다.

|ID · 시스템|등급|재미|유입|시간|반복|수익|소셜|확산|개발|유지|의존|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|08 파티·사람 분업|A|9|9|9|9|7|10|10|9|8|9|
|09 구조와 NPC 동행|A|9|8|9|9|4|9|9|9|9|9|
|10 폐품·작업대|A|9|7|8|9|5|9|8|7|8|7|
|11 총좌·차량 사격|A|9|9|7|7|6|10|10|9|8|9|
|12 개인 화기·탄종|A|9|7|8|8|8|8|8|8|8|7|
|13 거인·기지 결전|A|9|10|8|8|7|9|10|10|10|10|
|14 다운·현장 소생|A|8|5|9|7|9|10|9|7|8|7|

|기능|관찰 근거 또는 확인한 표시|제거했을 때의 변화 [해석]|
|---|---|---|
|08|[동료 제작](https://www.youtube.com/watch?v=TmrG56BQfaY&t=185s)·[울타리 사수](https://www.youtube.com/watch?v=NWm38NbYiUw&t=1048s)|혼자도 완주한다. 운전과 사격을 동시에 처리하고 웃고 싸울 사람이 줄어든다.|
|09|[Earl 합류](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=675s) → [구조](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1875s)|옆길의 한 사람이 나중에 나를 살리는 관계가 사라진다. 구하러 갈 이유가 줄어든다.|
|10|[폐품 20 사용](data/play_log.csv "P105")·[제작 목록](data/play_log.csv "Q108")|공용 재료로 방호와 공격을 맞바꾸는 회의가 없어진다. 차의 전후 차이도 약해진다.|
|11|[빈 총좌](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2145s)·[무한대 표시](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4005s)|달리는 전투의 전담 사수 자리가 사라진다. 솔로에서는 변경 폭이 작을 수 있다.|
|12|[SMG](https://www.youtube.com/watch?v=envX6I81sRc&t=946s) → [배트](https://www.youtube.com/watch?v=envX6I81sRc&t=1036s)|기본 근접 공격이 남아도 재장전과 보급 순서, 마지막 탄을 아끼는 선택이 사라진다.|
|13|[Overseer](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4305s) → [침수](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4455s)|돌파 보상은 남아도 모은 장비를 쏟아부을 뚜렷한 순간과 촬영의 절정이 사라진다.|
|14|[0:29](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1855s) → [복귀](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1885s)|전멸이 빨라지고 다른 사람이 내 목숨을 책임지는 시간이 사라진다.|

[미확인] 협동이 솔로보다 몇 분 빠른지 확인하려면 경로·숙련·차체·중도 이탈을 맞춰야 한다.

<!-- page 107 -->

#### A 등급 · 다른 길을 고르고 다음 판을 준비한다

[해석] 18은 어디서 무엇을 할지 알려 주는 안내, 21은 같은 동작을 기기별로 수행하게 하는 수단이다. 플랫폼 하나에서의 기능 제거 사고 실험이다. 터치로만 플레이하는 사람에게 필수 입력을 제거하면 더 이상 출발할 수 없다.

|ID · 시스템|등급|재미|유입|시간|반복|수익|소셜|확산|개발|유지|의존|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|15 분기와 별도 결말|A|9|9|8|10|6|8|10|9|9|10|
|16 철로·둥지·사건|A|9|8|8|8|4|9|10|9|9|9|
|17 무전·출구 예고|A|9|6|8|8|3|9|8|5|5|9|
|18 안내선·조작 안내|A|8|6|8|5|4|6|5|7|8|9|
|19 직업·시작 특성|A|8|8|7|10|9|9|8|7|9|7|
|20 결산·XP·스탬프|A|8|6|8|10|9|7|8|6|8|7|
|21 입력 기기별 HUD|A|8|7|8|6|6|7|6|8|9|10|

|기능|관찰 근거 또는 확인한 표시|제거했을 때의 변화 [해석]|
|---|---|---|
|15|[90 MPH](https://www.youtube.com/watch?v=R1NAc-3X064&t=753s)·[모선](https://www.youtube.com/watch?v=oKReATQrUbs&t=880s)|첫 성공 이후 서로 다른 목적지를 공략할 다음 판과 후속편의 구실이 사라진다.|
|16|[열차](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2175s)·[탈출](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2235s)|수색과 판매 사이의 속도 변화가 줄어든다. 준비가 부족한 상태에서 이동하며 맞서는 사건을 잃는다.|
|17|[Ruth 무전](data/play_log.csv "Q243")·[457 FT](data/play_log.csv "Q245")|샛길의 존재와 남은 거리를 늦게 안다. 도로 위에서 팀 의견을 모을 시간이 줄어든다.|
|18|[초록 선](data/play_log.csv "Q28")·[F 투입](data/play_log.csv "Q61")|첫 사체를 찾았어도 넣는 법과 시점을 놓친다. 숙련자는 기존 경로로 움직일 수 있다.|
|19|[Medic](data/play_log.csv "Q3")·[Scavenger](data/play_log.csv "Q4")|같은 길을 다른 출발 장비와 보조 역할로 다시 시험할 목적이 줄어든다.|
|20|[+5](data/play_log.csv "P129")·[+223](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4525s)|짧은 실패 뒤 남는 진척과 다음 선택까지 부족한 금액이 안 보인다.|
|21|[터치](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=155s)·[패드](https://www.youtube.com/watch?v=k5IcI-ZRglQ&t=146s)|키보드로 남는 게임과 달리 다른 기기에서는 주행·거래 자체를 못 할 수 있다.|

[미확인] 안내 표시를 읽었는지와 남은 이동 거리. 시선·터치·실제 진출로 진입을 구별할 기록이 필요하다.

<!-- page 108 -->

#### B 등급 · 같은 길을 다시 볼 때 달라지는 것

[해석] 23은 실제 여정 간 차이를 대상으로 한다. 맵 난수 생성기나 특정 서버 코드를 가정하지 않았다. 27은 계절별 활동 묶음이다. 시즌 복귀가 목표라면 22\~28의 기여를 재방문 지표로 따로 판정해야 한다.

|ID · 시스템|등급|재미|유입|시간|반복|수익|소셜|확산|개발|유지|의존|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|22 경관·시야 변화|B|7|8|7|6|3|5|8|7|7|7|
|23 배치·순서 변주|B|7|5|7|9|4|7|7|6|8|9|
|24 뉴스·컷신·음향|B|7|9|5|5|2|6|10|7|6|7|
|25 도감·업적·순위|B|7|5|7|9|6|6|7|5|7|9|
|26 차고·기능 차종|B|8|9|7|9|10|7|9|9|9|9|
|27 북극 모드·한정 임무|B|8|9|8|9|9|8|9|10|9|10|
|28 출석·달력·과제|B|5|6|5|8|8|4|5|5|7|9|

|기능|관찰 근거 또는 확인한 표시|제거했을 때의 변화 [해석]|
|---|---|---|
|22|[터널](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=975s)·[안개](data/play_log.csv "Q260")|시야가 달라질 때 같은 위험을 다르게 읽는 재미와 장소의 기억 단서가 줄어든다.|
|23|[광산 표지](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2475s)·[Dusty](https://www.youtube.com/watch?v=TmrG56BQfaY&t=3930s)|매번 같은 길에서 같은 물건과 인물을 만난다고 가정하면 사전 암기 비중이 높아진다.|
|24|[뉴스](data/play_log.csv "P30")·[예보](https://www.youtube.com/watch?v=FxllhpHv7A0&t=45s)·[거인 소리](data/play_log.csv "Q261")|목표는 남지만 맑은 날씨와 침공의 낙차, 화면 밖 위협의 소리 단서가 약해진다.|
|25|[Earl](data/play_log.csv "Q8")·[첫 마일](data/play_log.csv "Q13")·[처치 순위](https://www.youtube.com/watch?v=Yq6BoHsDaVA&t=65s)|실패 직후에도 남는 소목표가 줄고 특정 동료와 엔딩을 보려는 이유를 덜 발견한다.|
|26|[Night Runner](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-snow-crawler-vehicles-shot-03-c52dc183-wm-tr.jpg)·[설명](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-snow-crawler-vehicles-shot-10-a9871ce7-wm-tr.jpg)|기본 트럭과 판 중 개조는 남는다. 출발 전에 고르는 연비·방호·기동 차이가 줄어든다.|
|27|[별도 마당](data/play_log.csv "Q181")·[썰매](https://www.youtube.com/watch?v=m0ImEoWfzhE&t=2309s)|기본 여정은 남지만 이미 본 사람에게 알려 줄 새 목적지와 시즌 전용 수집 기회가 줄어든다.|
|28|[출석](data/play_log.csv "Q0")·[달력 복구](data/play_log.csv "Q147")|짧은 접속으로 보탤 기회가 줄어든다. 실제 출발 수가 얼마나 줄지는 별도 검증이다.|

[미확인] 지역을 바꾼 비용과 시즌 공지의 실제 복귀 기여도. 기존 지도 사용률과 기간별 노출을 대조해야 한다.

<!-- page 109 -->

#### B·C 등급 · 결제 기회와 길 위의 가치를 구분한다

[해석] 32는 기존 차체를 공유하고 능력 차이가 없는 추가 외형 묶음이라는 가정이다. 74건이 전부 별도 모델이라는 뜻이 아니다. 하나의 색만 바꾸는 한계 비용과 여러 시즌 목록의 전체 유지비를 구분한다.

|ID · 시스템|등급|재미|유입|시간|반복|수익|소셜|확산|개발|유지|의존|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|29 유료 장비·권한|B|5|6|6|6|10|6|7|6|8|9|
|30 유료 부활|B|5|3|8|5|10|7|5|6|8|7|
|31 상자·휠·추첨|B|4|6|4|7|9|5|7|6|8|9|
|32 동형 차체 외형 확장|C|3|5|3|5|8|6|5|7|9|9|
|33 동료 선물 결제|C|3|4|3|4|8|9|5|7|9|9|
|34 장식물 놀이·선곡|C|4|6|4|4|2|8|9|4|5|7|
|35 한정 재고·시간 간판|C|3|5|3|5|8|4|5|5|6|7|

|기능|관찰 근거 또는 확인한 표시|제거했을 때의 변화 [해석]|
|---|---|---|
|29|[마당 무기](data/play_log.csv "Q220")·[VIP](https://apis.roblox.com/game-passes/v1/universes/10776816185/game-passes?passView=Full&pageSize=100)|평범한 출발은 유지된다. 준비를 앞당길 방법과 계정 혜택의 격차가 줄어든다.|
|30|[45 Robux](data/play_log.csv "Q264")·[구조 예고](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1870s)|현장 구조는 유지된다. 늦게 쓰러진 팀에게 이번 판을 이어 갈 유료 선택이 사라진다.|
|31|[상자](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-polar-vault-crates-shot-09-c13a366e-wm-br.jpg)·[휠](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-polar-vault-crates-shot-11-6f8d4774-wm-br.jpg)|추격할 희귀 보상이 줄어든다. 이미 가진 차의 조작과 성공 조건은 유지된다.|
|32|[비선물 전차 74건](data/monetization.csv)·[등록](https://apis.roblox.com/game-passes/v1/universes/10776816185/game-passes?passView=Full&pageSize=100)|기본 전차와 성능이 다른 모델은 남긴다. 유사 외형 추가분을 줄이면 주행 선택의 손실이 작다.|
|33|[선물 버튼](data/play_log.csv "Q221")·[191건 등록](data/monetization.csv)|함께 수거하고 살리는 행동은 남는다. 다른 계정에 비용을 대신 지불하는 경로만 줄어든다.|
|34|[선곡](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=345s)·[TV 조작](https://www.youtube.com/watch?v=5Ryfjf2VcaM&t=44s)|가방과 매각가는 남긴다. 쉬는 동안 장난을 걸 수단과 짧은 갈등 장면의 소재가 줄어든다.|
|35|[재고 표시](data/play_log.csv "Q0")·[숫자 변화](data/play_log.csv "Q273")|금액과 소유 기능은 남긴다. 로비에서 남은 수량을 보고 서두를 이유가 줄어든다.|

[미확인] 선물의 순매출 기여, 외형별 실제 착용과 무기 구매 후 지급. 등록 수만으로 추산하지 않는다.

<!-- page 110 -->

#### 주행에서 결산까지 무엇을 넘겨주는가

![정차 판단과 결산을 연결하는 대표 의존 관계](figures/dependencies.svg)

[해석] 진한 칸은 S 등급이다. 화살표는 해당 기능이 읽거나 바꿀 필요가 있는 상태를 가리킨다. 한 판의 모든 행동을 순서로 배치한 그림은 [4장](#c04)에 있다. 예를 들어 02→01은 트럭의 누적 거리를 도착 판정에 쓴다는 뜻이다.

|고칠 때|먼저 재확인할 경로와 이유|
|---|---|
|연료 효율|05 → 02 → 03 → 04 → 05. 연료가 넉넉해지면 첫 정차를 생략하고 수거 없이 더 멀리 갈 수 있다. 이후 거점의 현금 부족이 커지는지 함께 본다. [최소 준비 출발](data/play_log.csv "Q78")|
|차량 총좌|04 → 06 → 10 → 11. 제작만 앞당겨도 쓸 사수가 없거나 탄이 비면 이득이 줄어든다. [좌석 안내](data/play_log.csv "Q108") · [빈 총좌](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2145s)|
|동료 소생|03 → 09 → 14. 임무를 건너뛴 사람과 동료가 도착하기 전에 유료 복귀를 선택한 사람을 분리한다. [소생 상태](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1875s)|
|마지막 보상|01·07·09 → 20 → 19. 도착 거리·패배·동행자를 먼저 맞추고 스탬프 잔액이 다음 직업 선택을 열었는지 본다. [결산](data/run_results.csv)|

[미확인] 서버가 실제로 부르는 함수나 내부 의존 순서는 공개되지 않았다. 같은 기능을 다른 구조로 구현할 수 있다.

<!-- page 111 -->

#### 전체 연결표에서 함께 검증할 범위 찾기

![35개 시스템과 116개 입력 관계의 전체 행렬](figures/system-matrix.svg)

[해석] 트럭 주행 02에서 **18개**, 위협·피해 07에서 **16개**, 도보 03과 수색 04에서 **각 12개**로 정보가 나간다. 02를 바꿀 경우 그 열에 점이 있는 행이 첫 검수 대상이다. 반대로 13행의 점 다섯 개는 결전에 들어오는 입력 다섯 개다. [한 점마다 적은 확인 항목](data/dependencies.csv)

[해석] 연결 수는 분석 단위에 민감하다. 예를 들어 14 현장 소생과 30 유료 부활의 입력을 구별했다. 두 기능을 합치면 구조 도중 결제라는 문제를 별도로 추적하기 어렵다. [미확인] 아직 화면에 나타나지 않은 예외 조건은 실제 설계 명세가 필요하다.

<!-- page 112 -->

#### 어떤 기능이 적은 비용으로 큰 선택을 만드나

![경험 효율 상위 세 개와 하위 세 개, 한 항목씩 1점 변동 범위](figures/efficiency.svg)

[해석] **경험 기여 E**는 재미 45%, 시간 20%, 반복 20%, 소셜 15%의 가중평균이다. **구현 부담 C**는 개발 60%, 유지 30%, 의존 10%다. 기본 효율은 E÷C다. 유입·수익·확산의 대체 불가능한 사업 가치는 다음 쪽에서 따로 반영했다. 순위는 반올림 전 값으로 계산했다.

|선정|근거와 수치|반드시 성립해야 하는 전제|
|---|---|---|
|최고 · 01|**8.90÷2.70 = 3.296**. [51.0 MI](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4525s)로 합의한 목표가 남은 물자와 비교할 기준을 준다.|주행·경로·보스가 이미 있다. 종점 정의와 거리 표시만의 추가 부담이다. 맵 전체를 만드는 비용은 포함하지 않았다.|
|다음 · 05|**8.90÷4.10 = 2.171**. [$12 사체](data/play_log.csv "Q202") 한 구가 태울 것과 팔 것 사이에서 매번 선택을 만든다.|트럭과 물건 시스템이 있다. 연료 소비와 전환·저속 상태만 더한다.|
|최저 · 32|**3.85÷7.80 = 0.494**. [외형 후보 묶음](data/monetization.csv)이 늘어도 같은 장소에서 같은 정차를 할 수 있다.|성능이 같은 외형을 여러 차에 확대하고 차고·부품·보상 목록을 함께 검수한다는 가정이다.|

[미확인] 사람·일 단위 원가와 성과 변화가 없어 등간격이라는 가정을 둔 비교다. 3.296이라는 지수가 비용 한 단위마다 실제 재미가 3.296배 증가한다는 뜻은 아니다.

<!-- page 113 -->

#### 순위가 바뀌는 조건도 함께 제시한다

[해석] 한 가지 가중치만으로 투자 판단을 정하지 않도록 여섯 가지 기준을 계산했다. 수익과 유입을 포함하면 사업상 우선순위를 점검할 수 있다. 동점에는 같은 순위를 준다. [전체 결과](data/system_scores.csv)

|기준|상위 세 기능 순서|하위 두 기능 · 최저부터|
|---|---|---|
|경험 ÷ 구현 부담|01 목적지 → 05 연료 → 17 무전·출구|32 외형 0.494, 33 선물 0.526|
|경험 ÷ 개발만|01 → 05 → 17|32 외형 0.550, 33 선물 0.586|
|핵심 재미 ÷ 개발만|01 → 05 → 17|32와 33 공동 0.429|
|일곱 기여 축 동일 비중|01 → 05 → 17|32 외형 0.641, 33 선물 0.659|
|소셜을 50%로|01 → 05 → 17|32 외형 0.603, 35 간판 0.673|
|반복을 50%로|01 → 05 → 17|33 선물 0.526, 32 외형 0.551|

[해석] 마지막 두 줄은 재미 30%, 나머지 두 경험 축 각 10%다. 뒤 세 줄의 분모는 기본 구현 부담이다. 의존은 관찰한 기능 연결에서 계산하고 나머지 9개 점수는 하나씩 ±1점 움직여 1\~10으로 제한했다. 01의 최저 2.697은 05의 최고 2.543보다 높다. 하위 두 항목은 구간이 겹친다. 동시 다축 변동과 통계적 신뢰구간은 별개다.

##### 원가표가 오면 가장 먼저 바꿀 판단

[추정] 외형에 공통 재질과 부착 규격을 재사용해 개발이 7→3, 유지가 9→4가 되면 32의 부담은 3.9, 효율은 **0.987**이 된다. 나머지를 그대로 두면 최저는 33이 된다.

> **핵심 인사이트 · 거리 목표가 강하다는 결론보다 외형이 비효율적이라는 결론이 더 쉽게 뒤집힌다.** [해석] 다음 판단에 필요한 값은 외형별 제작·검수 시간, 고유 착용 계정, 선물의 대체 구매와 수령 후 같이 달린 판 수다. 이 값 없이 외형을 일괄 축소할 근거는 약하다.

<!-- page 114 -->

#### 검증 1 · 누가 어디까지 갔는지부터 다시 센다

[해석] **첫 성공 여부보다 먼저 세어야 할 것은 한 차례 보급이 다음 주행으로 이어졌는가다.** 첫 정차를 건너뛰고 간 사람을 무조건 실패로 분류하지 않는다. 전체 신규 계정의 진척과 해당 행동을 시도한 사람의 성공을 함께 본다. [EX01\~16](data/experiments.csv)은 실행 제안이다.

|측정 시점|같은 여정에서 이어 볼 자료|판정을 바꾸는 대조|
|---|---|---|
|1. 첫 로비|초대·기기·첫 모드, 파티 생성과 PLAY, 로딩 종료.|방송이 길었는지 아직 차에 못 탔는지 나눈다. [PLAY](data/play_log.csv "P23")와 [뉴스](data/play_log.csv "P30")의 시계가 다르다.|
|2. 실주행|운전 입력 외에 맵 위치가 실제로 바뀐 최초 시각. 동승자는 공유한 차의 이동으로 센다.|[첫 연료 0](data/play_log.csv "Q194")에서도 움직일 수 있다. 주유가 없다고 주행도 없었다고 보지 않는다.|
|3. 첫 정차|출발 마당을 떠난 뒤 정차, 사람별 하차·수거·구조, 적 접촉, 차와의 거리, 타고 남은 역할.|차에 남은 사수와 운전자에게 수색 실패를 매기지 않는다. [외곽의 사수](https://www.youtube.com/watch?v=NWm38NbYiUw&t=1048s)|
|4. 다시 움직임|수거물 사용·매각·보관과 다음 도로 이동을 연결한다. 멈췄던 차의 위치와 방향을 확인한다.|정차지 안의 주차 조정이나 저속 잔행은 통과와 구분한다. 다음 도로 경계를 지난 시점을 본다.|
|5. 첫 실패와 다음 판|전멸·취소·끊김·정상 결말을 구별한다. 다음 24시간의 출발과 같은 지점의 대응을 비교한다.|단순 로비 복귀와 새 판 시작은 다르다. 재접속이 진행 중인 트럭으로 이어지면 기존 판에 귀속한다.|

[해석] **주지표**는 첫 로비 진입 계정 중 24시간 안에 현장에서 수거한 뒤 차로 복귀해 다음 도로로 이동한 비율이다. 파티의 같은 성공을 네 번 세지 않도록 트럭 비율도 병기한다. 첫 마을 무정차 도착·동승 지원·구조 후 재출발은 별도 성공 경로로 남긴다.

[미확인] 계정별 로그가 없다. 익명 처리한 계정과 파티·회차 식별자, 서버 시각, 조건 노출만으로 시작할 수 있다. 채팅 원문과 실명은 필요하지 않다.

<!-- page 115 -->

#### 검증 2 · 첫 정차와 첫 패배 뒤의 안내를 분리한다

![Q264 · C의 다운. 27초와 45 Robux, 보스 이름과 체력 막대가 보인다.](figures/Q264.jpg) ![Q270 · C의 결과. 네 명을 놓쳤고 13분·3.1마일과 두 보상을 표시한다.](figures/Q270.jpg)

[해석] 오른쪽에서 지난 행동과 다음 선택의 연결이 끊긴다. “기름 때문에 죽었다”는 원인 추정을 피하려면 마지막으로 확인된 상태와 가능한 다음 행동만 말하면 된다. 예시 문구는 **“보스를 만났을 때 연료가 비어 있었어요. 다음에는 갈림길 전에 급유해 보세요.”** 실제 게임에 있는 안내 문구와 구분한다.

|실험|달리할 내용과 단위|통과 판단과 중단 조건|
|---|---|---|
|EX02 출발 전|첫 일반 모드의 트럭 단위 배정. 기존 총좌 안내와 ‘사수가 앉아야 발사할 수 있음’을 인원에 맞춰 알려 주는 안을 비교한다.|배정된 트럭 중 첫 마을 생존 도착을 비교한다. 출발 전 종료, 사수 없는 제작, 유료 소비와 그룹 차이를 함께 본다.|
|EX03 첫 전멸 뒤|배정 계정별 기존 결과와 마지막 연료·장비에 맞는 한 줄을 비교한다. 다시 접속하지 않은 사람도 분모에 남긴다.|24시간 안에 해당 행동을 바꾼 계정 비율을 본다. 재도전과 생존이 줄거나 맞지 않는 조언이 나오면 멈춘다.|
|EX05·12 결제 이해|모의 화면에서 구조자의 접근과 유료 부활, 상자와 휠의 보장 조건을 구별해 설명하도록 한다.|실결제 없이 한다. 중복 지급·누락·취소 불능은 수정과 재검증이 먼저다.|

[미확인] 기초 전환율, 트럭 내 행동 상관과 수용할 최소 개선폭이 없다. **먼저 관찰 기간으로 분산과 이탈을 확인하고**, 주요 지표 하나와 허용할 악화 폭·필요 표본을 정한 뒤 조건을 고정한다. 실험끼리 같은 계정의 메시지를 동시에 바꾸지 않는다.

<!-- page 116 -->

<a id="cjudge"></a>

### 최종 핵심 질문 20

#### 01~03 · 정차가 오래 기억에 남는 이유

##### 01　가장 강력한 재미는 무엇인가

**[해석] 지난 정차가 지금의 나를 살리는 순간이다.** 중간에 세운 트럭 한 번이 버린 시간인지 살아갈 기회를 사 둔 것인지, 한참 뒤에 답이 돌아온다.

[관찰] [11:15에 트럭에 탄 Earl](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=675s)이 [31:15에 플레이어를 살린다](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1875s). 같은 농장에 들르지 않았다면 달라졌을 결과를 한 사람의 이름으로 기억할 수 있다. [다른 영상의 댓글](https://www.youtube.com/watch?v=FxllhpHv7A0&lc=UgzBwp6SRniM-19us2p4AaABAg)도 그 인물의 소생 기능을 짚었다. [미확인] 실제 이용자에게 가장 즐거웠던 장면의 순위는 따로 물어야 한다.

##### 02　운전·생존·탐험·파밍·전투·협동 중 본질은

**[해석] 하나를 고르면 생존이다. 정해진 목적지까지 이동하며 다음 위기를 감당할 여력을 배분하는 생존이다.** 멈추면 선두의 거인에게 맞고, 계속 가면 연료와 지원자를 놓치며, 모두 내리면 운전자가 없다.

|역할|판단의 기준이 되는 장면|
|---|---|
|운전과 탐험|[확인] [왼쪽 457 FT](data/play_log.csv "Q245")에서 다른 차선에 있었다. 지금 보는 곳을 가 볼 시간이 곧 닫힌다.|
|파밍과 전투|[관찰] [소총탄을 채운 뒤](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=1576s) 저격탄을 살 현금이 부족하다. 한 전투 수단의 안전이 다른 선택을 줄인다.|
|협동|[관찰] [관람차](https://www.youtube.com/watch?v=NWm38NbYiUw&t=1043s)와 [울타리 밖](https://www.youtube.com/watch?v=NWm38NbYiUw&t=1048s)을 서로 다른 사람이 맡는다. 혼자 가능한 일을 여러 곳에서 겹쳐 할 수 있다.|

##### 03　시작하는 이유와 계속하는 이유는

**[해석] 처음에는 예상 못 한 일이 벌어질 것 같아서, 중간부터는 내가 꾸린 트럭이 어디까지 갈지 궁금해서다.** [확인] [앞유리 안으로 파고드는 적](https://tr.rbxcdn.com/180DAY-c5a3412ae39aaf7afc26a2bbd3dbbbf5/768/432/Image/Png/noFilter)이 짧은 약속을 만든다. [관찰] [플레이 의향](https://www.youtube.com/watch?v=5Ryfjf2VcaM&lc=UgyZTnctnB8M1W4UZPd4AaABAg)도 있다. 뒤로 가면 [네 이름표](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=3555s)가 쌓인다. [A05](https://tikwm.com/video/7718114468806282518.html)처럼 쉬웠어도 다른 차림과 직업이 다음 판을 부를 수 있다. 클릭과 재방문 각각의 기여율은 [미확인]이다.

<!-- page 117 -->

#### 04~06 · 결승선이 없는 길도 같은 놀이인가

##### 04　목적지의 존재는 얼마나 중요한가

**[해석] 제거하면 다른 방식의 게임이 되는 S 등급이다.** 같은 사체 한 구도 갈 거리가 짧으면 팔고, 당장 저속 추격을 버텨야 하면 태울 이유가 생긴다. 51마일은 서로 다른 사람의 시간을 하나의 약속으로 묶는다.

[관찰] [Last Chance](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=3645s)의 구매 뒤 [차량 추격](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4005s), [내려서 해킹](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4245s), [동료·거리 결산](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4525s)으로 바뀐다. 끝이 있으므로 남은 걸 다 써도 좋은 때가 생긴다.

##### 05　그 목적지를 없애면 재미는 어떻게 달라지는가

|남는 재미 [해석]|약해지는 재미 [해석]|
|---|---|
|연료가 바닥난 차의 탈출, 이상한 짐을 싣는 장난, 더 먼 거리와 더 많은 생존자를 기록하는 경쟁.|남은 거리와 재고를 맞추기, 마지막 싸움에서 아껴 둔 자원을 쓰기, 동료들과 한 차례 모험을 끝냈다는 합의.|

[확인] [Cross Country](https://apis.roblox.com/virtual-events/v1/universes/10777975337/virtual-events?limit=50)와 [Dead Rails](https://apis.roblox.com/virtual-events/v1/universes/7018190066/virtual-events?limit=50)의 무한 모드는 종점의 자리에 거리별 위험과 더 강한 방어 목표를 뒀다. [해석] 본작에서도 **끝을 뺀 자리에 새 기준이 없으면 물자를 왜 아껴야 하는지부터 흐려진다.** [미확인] 장거리 기록 경쟁이 완결감보다 오래가는지는 동일 이용자·모드의 재도전 자료가 필요하다.

##### 06　운전 자체만으로 재미가 성립하는가

**[해석] 짧은 조작의 재미는 성립한다. 현재 한 판 전체를 유지하는 설명으로는 부족하다.** [확인] [77 MPH](data/play_log.csv "Q78")에서는 도로를 읽고, [13 MPH](data/play_log.csv "Q102")에서는 같은 길을 탈출로처럼 쓰게 된다. [관찰] [도약](https://www.youtube.com/watch?v=F-sbpIup6S4&t=403s)은 속도의 짜릿함을 보여 준다.

[추정] 터치 솔로의 주행은 22/74였다. [해석] 나머지 시간이 무엇을 위한 준비인지가 운전의 가치도 바꾼다. 속도를 실험하는 사람과 친구에게 이야기를 만들어 주려는 사람의 운전 선호는 다를 수 있다. [관찰 비중](data/time_shares.csv) · [자유 주행과 비교](#c24)

<!-- page 118 -->

#### 07~10 · 내리지 않을 때, 싸우지 않을 때, 혼자일 때

![Q259 · 도로에 안개가 끼고 갈림길 안내가 사라졌다.](figures/Q259.jpg) ![Q261 · 다시 움직인 차 앞에 거인과 붉은 경고 원이 보인다.](figures/Q261.jpg) ![Q265 · 차 위에 흰 효과가 퍼지고 다운 시간이 줄어든다.](figures/Q265.jpg)

##### 07　차량에서 내리는 행동은 얼마나 중요한가

**[해석] 주행의 의미를 바꾸는 가장 중요한 전환이다.** [확인] [보스 이름](data/play_log.csv "Q260")이 보인 뒤 [짐칸에 적](data/play_log.csv "Q262")이 있었고, 7.6초 후 [하차해 권총](data/play_log.csv "Q263")을 들었다. 그로부터 11초 뒤 [다운](data/play_log.csv "Q264")을 확인했다. 이 수치는 한 사람의 기록이다. 차에 남겨 둔 보호와 직접 겨눌 수 있는 공격을 교환하는 순간을 보여 준다.

##### 08　파밍은 핵심인가, 진행을 위한 수단인가

**[해석] 무엇을 가져갈지 비교하는 파밍은 핵심이고, 결정이 끝난 뒤의 반복 운반은 비용이다.** [확인] [$12·$80](data/play_log.csv "Q43") 중 저가 사체만 [탱크에 넣었다](data/play_log.csv "Q62"). [관찰] [사체 12구](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=3135s) 뒤 [빈 가방](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=3195s)과 [다시 가득 찬 가방](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=3225s)이 보인다. 수거 횟수보다 칸을 비우거나 용도를 바꾸는 횟수가 선택의 깊이를 더 잘 설명할 수 있다.

##### 09　전투가 사라지면 무엇이 바뀌는가

**[해석] 물류와 탐험의 재미는 남고, 손해를 감수할 이유가 크게 줄어든다.** [관찰] [총좌 탄 고갈](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2145s) 30초 뒤 [열차와 겹치는 위협](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2175s)이 온다. 공격받지 않으면 탄약 부족이나 누가 운전하는지가 덜 절박하다. 최종전에서는 [배트만 든 채 거리를 벌리는 판단](https://www.youtube.com/watch?v=envX6I81sRc&t=1036s)도 사라진다. 보스 연출과 모든 위험의 제거는 효과가 다르다.

##### 10　멀티플레이 없이도 같은 재미를 제공하는가

**[해석] 완주는 가능하다. 역할 분담과 서로에게 책임지는 감정은 달라진다.** [관찰] [혼자 하는 73분 성공](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=4433s)과 [여럿의 80분 성공](https://www.youtube.com/watch?v=TmrG56BQfaY&t=4955s)이 있다. 여러 명이면 [집 안을 보는 동안 동료가 총좌를 완성](https://www.youtube.com/watch?v=TmrG56BQfaY&t=185s)할 수 있다. [일을 거부하는 동료](https://www.youtube.com/watch?v=5Ryfjf2VcaM&t=29s)마저 이야기가 된다. 두 완주 시간 차이는 협동 효과의 추정치가 아니다.

<!-- page 119 -->

#### 11~14 · 다음 시도와 이탈이 갈리는 때

##### 11　랜덤성은 무엇을 맡는가

**[해석] 다음 큰 목표는 예측할 수 있게 두고, 거기에 도착할 때 무엇을 갖고 있을지를 바꾼다.** [관찰] K·T의 야외 거인 순서는 비슷한데 [Dusty 요청](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2475s)과 [다른 시점의 요청](https://www.youtube.com/watch?v=TmrG56BQfaY&t=3930s)은 마을과의 상대 순서가 다르다. [미확인] 실제 원인이 난수·선택·버전 중 무엇인지는 분리하지 못했다. 상자 안의 [표시 확률](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-polar-vault-crates-shot-09-c13a366e-wm-br.jpg)은 별도 규칙이다.

##### 12　가장 강한 성취감은 언제인가

**[해석] 마지막 위기를 통과해 동료 명단이 찍힌 결과표를 볼 때다.** [관찰] [침수 뒤 발판](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4455s)을 지나 [75분·51마일·네 이름](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4525s)이 남는다. 위험을 넘긴 안도와 내가 살린 사람에 대한 자부심, 다음 직업을 향한 +223이 겹친다. 첫 완주가 지루했다는 [B19](https://www.tikwm.com/video/7718042241373097237.html)도 있어 모든 사람에게 최고점이라고 단정할 수 없다.

##### 13　가장 위험한 이탈 구간은

**[해석] 첫 정차에서 하차한 뒤 다음 보급이나 구조의 효용을 보기 전에 쓰러지는 구간을 가장 먼저 점검한다.** [확인] [A는 1.1 MI](data/play_log.csv "P129"), [C는 3.1 MI](data/play_log.csv "Q270")에서 끝났고 B는 [모텔](data/play_log.csv "Q143")에서 쓰러졌다. [미확인] 실제 최빈 이탈 구간은 출발 전일 수도 있다. 플레이 버튼을 못 찾은 계정과 주행 뒤 전멸한 계정을 분리하고, 첫 정차 대상 자체를 보지 못한 사람도 분모에 남겨야 한다.

##### 14　가장 많은 시간을 쓰는 행동은

![탐색·파밍을 묶은 표본 비중과 각 장편의 단일 행동 1위](figures/retest.svg)

**[추정] 장편 세 편의 공통점은 탐색과 파밍을 묶은 활동의 비중이 크다는 것이다.** 정시 표본으로 K 67/151, Z 27/74, Y10 27/80이다. [관찰] 단일 행동 1위는 각각 파밍 36, 운전 22, 동승 16이다. T에서는 전투 16/40이다. 영상 시간을 전 이용자의 실제 초 단위 로그로 환산하지 않았다. [표본별 비교](#c05) · [원시 시점](data/video_timeline.csv)

<!-- page 120 -->

#### 15~17 · 비용을 줄일 때 어디를 지킬 것인가

##### 15　적은 개발 비용으로 큰 재미를 만드는 시스템은

**[해석] 주행이 이미 있다면 목적지·거리·남은 길의 표시다.** 35개 기능의 기본 효율 3.296으로 가장 높았다. 도로 건설과 최종전은 별도 비용으로 뒀다. [457 FT 경고](data/play_log.csv "Q245")는 빠르게 닫히는 선택을 알리고, [51마일 완료](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4525s)는 그 선택들의 끝을 보여 준다.

[해석] 직접 상호작용으로 범위를 좁히면 두 번째인 연료 전환이다. [33%](data/play_log.csv "Q204")는 한 물건의 쓰임을 판매와 주행 두 갈래로 만든다. 어떤 물건을 살릴지, 언제 다시 내릴지, 누가 가져올지가 같이 변한다.

##### 16　개발비 대비 효과가 가장 낮은 시스템은

**[해석] 현행 차종의 성능을 그대로 둔 채 유사 외형을 대량으로 늘리는 일이다.** 추가 외형 전체에 부품 호환과 상품 노출 검수가 따른다는 전제에서 0.494다. [확인] 비선물 전차 관련 일반 상품은 74건이다. 등록 한 건의 제작비와 착용률은 [미확인]이다.

[해석] 반복을 우선하거나 외형에 공통 규격을 많이 쓰면 타인 선물 결제가 더 낮아진다. 비용이나 지출 효과를 확인할 때는 외형을 입어 본 **고유 구매자**와 그 차에 **실제로 함께 탄 사람**을 함께 본다. [가정별 순위](data/system_scores.csv)

##### 17　80%를 제거하면 남길 20%는

|어디서 끊기면 안 되는가|남길 일곱 기능 [해석]|
|---|---|
|왜 멀리 가는가|**01 목적지·거리**와 **02 트럭 주행**. 목적지 하나, 기본 차 한 대면 된다.|
|어떻게 경로를 바꾸는가|**03 정차·도보**, **04 수색·제한 적재**. 한 칸을 놓고 서로 다른 가치가 경쟁한다.|
|지금과 나중을 어떻게 바꾸는가|**05 연료·대체 투입**, **06 매각·재보급**. 태워서 가거나 다음 거점에서 장비로 바꾼다.|
|무엇을 잃을 수 있는가|**07 적·피해·전멸**. 최소 공격과 회피, 실패 위험을 남긴다.|

[해석] 기능 수 기준이다. 이 일곱 개만으로 현재의 영상 확산과 장기 수익을 재현하거나 개발비의 80%를 절약할 수 있다는 뜻은 아니다.

<!-- page 121 -->

#### 18 · 인기에 기여했을 가능성이 큰 열 가지

[해석] **첫 접속을 설명하는 힘, 실제 플레이에서 거듭 쓰이는 정도, 다른 사람에게 전달되는 장면**을 함께 봤다. 세 조건 중 둘 이상에서 근거가 또렷할수록 위에 뒀다. 영상의 재미만 평가한 [18장](#c18)과 달리 계속 플레이할 가치도 포함한다. 인과 추정치와 실제 유입 기여율은 [미확인]이다.

|순위와 요인|근거와 사례|인기로 이어질 경로와 반대 설명|
|---|---|---|
|1　51마일과 기지|[소개 한 문장](https://www.roblox.com/games/115862955981341/Road-to-Area-51) → [마지막 결과](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4525s)가 맞물린다.|친구를 부르기 쉽고 끝을 확인한다. 이미 장르에 익숙해 진입했을 수도 있다.|
|2　한 트럭의 분업|[동시 제작](https://www.youtube.com/watch?v=TmrG56BQfaY&t=185s)과 [TV를 보는 동료](https://www.youtube.com/watch?v=5Ryfjf2VcaM&t=29s).|효율과 갈등 모두 공유할 사건이 된다. 유명 진행자의 영향도 크다.|
|3　정차의 손익|[사체 급유](data/play_log.csv "Q62")와 [두 물건 매각](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=629s). [가격 팁](https://www.youtube.com/watch?v=F-sbpIup6S4&lc=UgxAh60SqWomg1lQqSJ4AaABAg)이 공유된다.|단계를 배우자마자 다음 판에서 활용한다. 동선이 굳으면 노동으로 바뀐다.|
|4　거인과 주행 위기|[공식 그림](https://tr.rbxcdn.com/180DAY-46695de61ceec918ffbf39aa262b8ae1/768/432/Image/Png/noFilter)과 [실제 거인](data/play_log.csv "Q262").|작은 화면에도 위협이 읽힌다. 최고 장면과 일상의 빈도는 다르다.|
|5　구한 사람의 보답|[Earl의 소생](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1875s)과 [인물 칭찬](https://www.youtube.com/watch?v=FxllhpHv7A0&lc=UgzBwp6SRniM-19us2p4AaABAg).|선택을 인물로 기억한다. 해당 구간에 도달해야 보인다.|
|6　직접 바뀌는 차|[총좌](data/play_log.csv "P105")와 [방어 40%](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2775s), [꾸미기 호평](https://tikwm.com/video/7718114468806282518.html).|팀이 만든 결과가 외형과 역할로 남는다. 단순 강함과 구분할 필요가 있다.|
|7　결말과 후속편|[달](https://www.youtube.com/watch?v=PU0n4OEDFIk&t=2350s)·[모선](https://www.youtube.com/watch?v=oKReATQrUbs&t=880s) 및 [후속 요청](https://www.youtube.com/watch?v=NWm38NbYiUw&lc=UgzyTmvijk9wKNj1kZ14AaABAg).|한 차례 성공 후에도 볼 이유가 있다. 시청자가 직접 복귀했는지는 모른다.|
|8　익숙한 장르|[추천 글](https://www.reddit.com/r/roblox/comments/1yeifpl/any_other_20_year_olds_with_good_games_to_suggest/)과 [기존 팬](https://www.youtube.com/watch?v=oyCHvpXDjE0&lc=Ugx_e4O4uaPHvPijw594AaABAg)이 앞선 작품을 언급한다.|한 문장으로 설명하기 쉽다. [복제 비판](https://tikwm.com/video/7718114468806282518.html)도 따른다.|
|9　실패의 계정 진척|[+5](data/play_log.csv "P129")와 [부족분 32](data/play_log.csv "Q4")가 다음 출발을 구체화한다.|짧은 판에도 목표가 남는다. 비싼 직업은 반대 효과를 낼 수 있다.|
|10　시즌과 업데이트|[12/12 하루 +14.7%](data/market_windows.csv)와 [성탄판 요청](https://www.youtube.com/watch?v=tF_p3acDYK0&lc=Ugw2a9q5iTdZXM0uHfN4AaABAg).|다시 찾아볼 시점이 생긴다. 북극 공지 이후에는 하루 평균 동접이 하락했다.|

[미확인] 추천 지면, 광고, 제작자 제휴와 외부 노출의 독립 효과는 공개 자료로 분리할 수 없다. 외부 유통 효과가 표의 설계 요인보다 컸을 가능성을 열어 둔다.

<!-- page 122 -->

#### 19~20 · 게임 디렉터의 최종 판단

##### 19　구조적인 한계와 장기 위험은

**[해석] 훌륭한 후반 경험에 도착하는 데 오래 걸리고, 도착한 사람에게는 익숙한 초반을 다시 건너게 해야 한다.** 두 집단의 문제가 서로 반대여서 전 구간의 난도와 보상을 한꺼번에 바꾸면 한쪽이 손해를 볼 수 있다.

|위험|신호|먼저 관찰할 값|
|---|---|---|
|초반 접근|[확인] 세 차례 짧은 실패. [관찰] 본선 성공 중앙 74분. [결산](data/run_results.csv)|출발 이전의 종료와 첫 하차 뒤의 종료, 첫 판매를 마치고 재탑승한 비율.|
|숙련 후 소진|[관찰] [첫 승리에 지루함](https://www.tikwm.com/video/7718042241373097237.html)과 [다음 직업 기대](https://tikwm.com/video/7718114468806282518.html)가 동시에 있다.|첫 완주 후 7일 동안 새 경로·직업으로 출발했는지. 같은 판의 단순 반복과 분리한다.|
|업데이트 부담|[관찰] 7일 평균 동접 −29.5%와 [5\~7일 공지 간격](data/updates.csv).|복귀자가 시즌을 한 번 보고 나가는지, 일반 여정에도 다시 타는지. 휴일·추천 노출을 맞춘다.|
|성장과 신뢰|[확인] [선물 안내 겹침](data/play_log.csv "Q221"). [관찰] [구조자가 오는데 45도 보임](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1870s).|무엇을 샀다고 이해하는지, 도움을 기다릴 수 있음을 알았는지. 실제 중복 청구는 [미확인]이다.|

##### 20　가장 잘한 설계와 가장 아쉬운 설계는

**[해석] 가장 잘한 일은 지나온 선택을 트럭 안에 남긴 것이다.** 한쪽에는 팔지 못한 짐, 다른 쪽에는 내 목숨을 살려 줄 사람이 있다. [장식이 실린 차](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=435s)가 [구조 장소](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1875s)이기도 하다. 단순한 이동 수단으로는 만들기 어려운 기억이다.

**[해석] 가장 아쉬운 일은 첫 실패 뒤에 다음 판에서 바꿀 선택을 충분히 설명하지 못한 점이다.** [거리와 보상](data/play_log.csv "Q270")은 남지만 [놓친 진출로](data/play_log.csv "Q245")와 빈 탱크, 하차 시점 중 무엇이 문제였는지 가르기 어렵다. 첫 실패 뒤 마지막으로 확인된 사건과 다음 시도에서 바꿀 행동 하나를 보여 주고, 재도전한 사람이 실제로 행동을 바꿨는지 측정하는 일을 우선하겠다.

<!-- page 123 -->

<a id="cref"></a>

### CHAPTER 20. Roblox 기술 구현 가설

#### 로딩을 봤다고 서버 경계를 알 수는 없다

![여행과 영구 진척을 나누는 기술 가설](figures/topology.svg)

[확인] [공개 Place 목록](https://develop.roblox.com/v1/universes/10776816185/places?limit=100&sortOrder=Asc)을 **12/30 07:32:32 UTC**에 조회했다. 한도 100 요청에 1행, 앞뒤 커서는 모두 비어 있었다. 해당 Place는 **115862955981341**, Universe는 **10776816185**다. [메타데이터](https://games.roblox.com/v1/games?universeIds=10776816185)의 수용값은 50, createVipServersAllowed는 false다. [관찰] [5\~8 PRIVATE SERVER 문구](https://www.youtube.com/watch?v=m0ImEoWfzhE&t=0s)도 있다.

[추정] 파티마다 같은 Place의 다른 인스턴스로 들어가면 한 파티의 분기와 초기화를 독립시킬 수 있다. 한 서버 안에서 멀리 떨어진 구역을 빌려 줘도 [출발 연출](data/play_log.csv "P25")과 로딩은 비슷해 보일 수 있다. [미확인] 목록에 보이지 않는 구조와 실제 세션 구성. VIP 설정과 개발자 예약 서버는 같은 항목이 아니다. [목록 문서](https://create.roblox.com/docs/cloud/reference/domains/develop) · [예약 서버](https://create.roblox.com/docs/projects/teleport-private-servers)

[해석] 구현 난도는 ★☆☆☆☆ 단일 표시, ★★☆☆☆ 국소 변화, ★★★☆☆ 여러 조건의 연동, ★★★★☆ 복수 사용자와 상태 동기화, ★★★★★ 고속 물리·실시간 판정·복구처럼 검증 비용이 큰 영역이다. **31개 중 7개를 5점**으로 봤다. [근거·대안·검사법과 공식 문서](data/implementation.csv)

[미확인] 내부 프로젝트와 소스, 통신 기록은 열람하지 않았다. 다음 표에서 기술명 링크는 플랫폼의 제공 기능이다. 특정 게임이 그 기능을 채택했다는 뜻은 아니다.

<!-- page 084 -->

#### 파티와 지도를 나누는 최소 조건

|조사 영역·난도 [해석]|가설과 플랫폼 수단 [추정]|대안·판별할 관찰|
|---|---|---|
|01 로비·서버 ★★★★☆|[출발 카운트](data/play_log.csv "P24")가 끝나면 파티를 [다른 서버](https://create.roblox.com/docs/projects/teleport)로 보낼 수 있다.|다른 구역으로 옮기는 방식도 가능하다. 두 파티가 출발한 뒤 플레이어 목록·전환 실패를 비교한다.|
|02 편성 ★★★★☆|[3/4와 타이머](data/play_log.csv "Q161")에 차선별 공개·친구 조건, 참가와 출발 상태가 있다. [매칭 지원](https://create.roblox.com/docs/matchmaking).|해당 서버의 주차 칸만 써도 된다. 마지막 1초 입장·취소 직후의 인원수를 비교한다.|
|03 Place ★★★☆☆|한 곳의 [Place](https://create.roblox.com/docs/production/publishing/publish-games-and-places)를 모드별로 다르게 초기화할 수 있다.|배경이 다르다는 단서만으로 북극 전용 Place를 지목할 수 없다. 공식 상호 이동 설명이 필요하다.|
|04 복귀 ★★★★☆|[재접속 제보](https://9to5gaming.com/road-to-area-51-beginners-guide/)에는 [임시 상태](https://create.roblox.com/docs/cloud-services/memory-stores)로 남은 팀을 찾는 방식이 맞는다.|새 여행 복원도 가능하다. 남은 일행 유무별 안내·짐·보상을 비교한다.|
|05 도로·거점 ★★★☆☆|[첫 마을](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=695s)처럼 순서가 안정된 구간을 [재사용 모듈](https://create.roblox.com/docs/projects/assets/packages)로 배치할 수 있다.|고정 지형 전체를 한 장으로 만들어도 된다. 출구 양옆의 거리 차와 건물 방향을 비교한다.|
|06 변동 ★★★☆☆|[구조 시점 차이](https://www.youtube.com/watch?v=TmrG56BQfaY&t=3930s)는 고정 지점의 인물·목표를 [선택](https://create.roblox.com/docs/reference/engine/datatypes/Random)해도 난다.|준비된 노선 중 하나를 불러왔을 수도 있다. 도로 형태와 실내 내용의 변동을 나눈다.|
|07 고속 로딩 ★★★★★|[129 MPH](https://www.youtube.com/watch?v=m0ImEoWfzhE&t=1641s)에서는 전방 바닥과 충돌면·표지를 먼저 준비해야 한다. [스트리밍](https://create.roblox.com/docs/workspace/streaming).|전부 올리고 거리만 제한해도 비슷하다. 같은 길에서 속도별 건물·바닥·프롬프트 출현을 본다.|

[해석] 5점의 이유는 앞쪽뿐 아니라 뒤처진 탐색자와 물건까지 살아 있어야 하기 때문이다. 안개나 장면 전환은 스트리밍 채택의 증거로 약하다.

<!-- page 085 -->

#### 움직이는 트럭 안팎을 맞추는 비용

|조사 영역·난도 [해석]|가설과 플랫폼 수단 [추정]|실패가 드러나는 조건|
|---|---|---|
|08 구동 ★★★★☆|[고갈 후 재출발](data/play_log.csv "Q102")은 연료별 구동 제어로 설명된다. [좌석](https://create.roblox.com/docs/reference/engine/classes/VehicleSeat)·[강체](https://create.roblox.com/docs/physics/assemblies).|차체 직접 이동·기계식 힘·경사 효과를 가르려면 공차의 평지·경사 재출발을 나눠 잰다.|
|09 물리 소유권 ★★★★★|운전자에게 반응을 빠르게 보이도록 [계산 주체](https://create.roblox.com/docs/physics/network-ownership)를 배정할 수 있다.|자동 배정·서버 중심 처리도 가능하다. 먼저 앉은 승객이 바뀔 때 양쪽 시점의 차체 보정을 본다.|
|10 승객 ★★★★☆|[걸어서 올라감](data/play_log.csv "P53")과 [착석](data/play_log.csv "P108")에 차체 기준 움직임과 [좌석 결합](https://create.roblox.com/docs/reference/engine/classes/VehicleSeat)을 구분할 수 있다.|좌석·짐칸 위 걷기·점프 중 급회전해 상대 변위를 비교한다. 마찰만으로도 잠시 따라간다.|
|11 화물 ★★★★☆|[Z WELD](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2448s)는 조작명이다. [화물 더미](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1965s)를 차에 [물리 결합](https://create.roblox.com/docs/reference/engine/classes/WeldConstraint)하거나 상대 좌표로 표시할 수 있다.|Z 입력 전후의 급정지에서 승객과 운전자가 보는 짐 순서와 다시 집을 수 있는지를 비교한다.|
|12 소유 전환 ★★★★☆|[가방](data/play_log.csv "Q43")과 [화로](data/play_log.csv "Q62") 사이에서 [상호작용](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt) 결과로 보관·장착·소비 상태를 바꾼다.|현장 물체를 숨기는 방법과 목록 복원을 구분하려면 드롭 후 원위치·중복 표식을 본다.|
|13 생성·제거 ★★★★☆|구역 밖 물건을 회수하거나 [수명](https://create.roblox.com/docs/reference/engine/classes/Debris)을 둘 수 있다.|화면에서 사라진 뒤 되돌아왔을 때 갖고 있던 상태로 남는지 확인한다.|
|14 부품 ★★★☆☆|[NEXT TOWN](data/play_log.csv "Q124")은 [분류](https://create.roblox.com/docs/reference/engine/classes/CollectionService)와 선행 조건·방문 거점을 함께 본다.|잠금된 모델을 교체해도 된다. 도착 직전과 직후의 목록·잔액을 비교한다.|
|15 차량 충돌 ★★★★★|[충돌 보상 안내](data/play_log.csv "P96")에 [접촉](https://create.roblox.com/docs/workspace/collisions) 또는 [형상 검사](https://create.roblox.com/docs/reference/engine/classes/WorldRoot)를 쓸 수 있다.|고속에선 화면상 겹침과 실제 판정이 다를 수 있다. 차종과 속도별 적·승객·보상을 나눈다.|

<!-- page 086 -->

#### 누가 피해를 받고 언제 돌아오는가

|조사 영역·난도 [해석]|가설과 플랫폼 수단 [추정]|대안·판별할 관찰|
|---|---|---|
|16 구조 NPC ★★★★☆|[Earl 접근](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1870s)에는 동행·탑승·구조 상태와 [이동 경로](https://create.roblox.com/docs/characters/pathfinding)가 필요할 수 있다.|정해진 자리 이동이나 순간 합류도 가능하다. 울타리와 사다리에서 뒤처지는 시간을 잰다.|
|17 적 AI ★★★★☆|[사무실 왼쪽 적](data/play_log.csv "Q141")은 근처 표적을 고른 뒤 직선 접근과 [우회](https://create.roblox.com/docs/characters/pathfinding)를 섞어도 된다.|경유 지점만 정해도 된다. 두 사람의 거리·시야·선공 순서를 한 번에 하나씩 바꾼다.|
|18 출현 ★★★★☆|[방 목표 22/22](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-north-pole-ending-shot-06-bdcdba40-wm-tl.jpg)처럼 구역별 출현과 [대상 집계](https://create.roblox.com/docs/reference/engine/classes/CollectionService)를 분리할 수 있다.|정해진 방을 통째로 불러올 수도 있다. 목표 마릿수와 동시에 보이는 수를 따로 센다.|
|19 공격 판정 ★★★★★|총은 [사선 검사](https://create.roblox.com/docs/workspace/raycasting)나 투사체, 근접은 [범위 검사](https://create.roblox.com/docs/reference/engine/classes/WorldRoot)로 후보를 구할 수 있다.|[타격음](data/play_log.csv "Q133")·탄 차감·표적 반응·진척을 서로 다른 화면에서 맞춰야 한다.|
|20 보스 단계 ★★★★☆|[바닥 예고](https://www.youtube.com/watch?v=m0ImEoWfzhE&t=2144s)를 [보간 효과](https://create.roblox.com/docs/reference/engine/classes/TweenService)로 먼저 그리고 공유 시각에 맞춰 판정할 수 있다.|애니메이션의 특정 시점에 공격하는 방식도 있다. 진입과 이탈 순간의 양쪽 화면을 본다.|
|21 다운 ★★★★☆|[0:09](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1875s)에서 구조 진행과 별도 남은 시간 상태를 둔다. [인물 상태](https://create.roblox.com/docs/reference/engine/classes/Humanoid).|구조 중 숫자 표시만 고정할 수도 있다. 구조가 끊길 때와 전원 다운 때의 전환을 나눈다.|
|22 역할 분리 ★★★★☆|[기기](https://create.roblox.com/docs/projects/client-server)가 조작과 효과를, 서버가 보상·공동 상태를 확정하는 모델이다. [통신](https://create.roblox.com/docs/scripting/events/remote).|즉시 예측 뒤 수정하거나 응답 후 그릴 수 있다. [두 잔액](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=630s)만으로 통신 원인은 모른다.|

> **핵심 인사이트 · 움직이는 차에서 쏠 때는 사수와 표적 양쪽의 시각을 맞춰야 한다.** [해석] 두 사람이 같은 사격을 다르게 기억한다면, 각각 본 총구와 적의 위치, 입력 시각, 피해 표시 순서부터 비교한다.

<!-- page 087 -->

#### 계정 진척과 저사양 기기의 실패를 분리한다

|조사 영역·난도 [해석]|가설과 플랫폼 수단 [추정]|실제 검증에 필요한 것 [미확인]|
|---|---|---|
|23 저장 ★★★★★|[장기 저장](https://create.roblox.com/docs/cloud-services/data-stores)과 [임시 여행 상태](https://create.roblox.com/docs/cloud-services/memory-stores) 분리. [A +5](data/play_log.csv "P129")와 다음 143은 맞는다.|수시 저장·결과 일괄 저장 구분. 정상 종료 뒤 재접속한 잔액과 직업을 대조한다.|
|24 배지 ★★★☆☆|[플랫폼 6개](https://badges.roblox.com/v1/universes/10776816185/badges?limit=100&sortOrder=Asc)와 [인게임 71개](data/play_log.csv "Q13")에 [공식 배지](https://create.roblox.com/docs/production/publishing/badges)와 별도 계정 진척을 쓸 수 있다.|승인 알림·내부 청구·재접속 반영을 따로 잰다.|
|25 시계 ★★★☆☆|[서로 다른 종료일](data/play_log.csv "Q8")을 [절대 시각](https://create.roblox.com/docs/reference/engine/datatypes/DateTime)과 남은 시간으로 각각 표시할 수 있다.|행사·보상 청구·진입 마감과 각 지역 표시의 일치 여부.|
|26 상품 지급 ★★★★☆|[복귀](https://apis.roblox.com/developer-products/v1/developer-products/3731747547/details)는 [구매 처리](https://create.roblox.com/docs/production/monetization/developer-products)와 부활 가능한 상태를 함께 확인해야 한다.|다운 종료와 지급 순서가 겹칠 때 영수증과 혜택 기록이 필요하다. 결제하지 않았다.|
|27 기상 ★★☆☆☆|[야경](data/play_log.csv "Q232")은 [조명](https://create.roblox.com/docs/environment/lighting)과 [대기 효과](https://create.roblox.com/docs/environment/atmosphere) 전환으로도 된다.|구간과 무관한 공통 시계인지, 지점 진입 연출인지 대조한다.|
|28 프레임 ★★★★★|[공방 교전](https://www.youtube.com/watch?v=m0ImEoWfzhE&t=2074s)에서 물리·AI·효과가 겹친다. 갱신을 나누는 방법이 있다.|[프로파일러](https://create.roblox.com/docs/performance-optimization/microprofiler)로 단계별 프레임 시간과 동시 활성 개체를 함께 잰다.|
|29 메모리 ★★★★☆|원거리 모델을 내리거나 [공유 자원](https://create.roblox.com/docs/performance-optimization/design)으로 중복을 줄인다.|왕복·거점 이탈 후 메모리가 기준선으로 내려오는지 본다.|
|30 모바일 ★★★★★|같은 행동에 [입력별](https://create.roblox.com/docs/input) 조작과 [다른 레이아웃](https://create.roblox.com/docs/projects/cross-platform).|[실기](https://create.roblox.com/docs/performance-optimization/test-on-hardware)에서 연속 주행의 발열·프레임·동시 터치 오류를 본다.|
|31 안내 ★★★☆☆|[무급유 착석](data/play_log.csv "Q194")은 [안내](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt)와 출발 허용 조건의 분리로 설명된다.|건너뛰기 전후 같은 목표를 다시 수행해 진행 표시가 정상으로 돌아오는지 본다.|

<!-- page 088 -->

<a id="c21"></a>

### CHAPTER 21. 콘텐츠와 에셋 규모

#### 콘텐츠 수와 제작 파일 수 사이의 간격

[관찰] [18개 분류·59개 묶음](data/assets.csv)의 하한은 각 행에서 확인한 이름·형태·용도의 최소 개수다. 공개 기사 사진 185장, [현장 기록](data/play_log.csv), [재생 표본](data/video_timeline.csv)을 대조했다. **다른 단위를 합산하지 않는다.** 난·재·중은 각 예시의 제작 난도·재사용 가능성·경험 중요도 [해석]이다.

|대상·행|직접 판독한 최소 단위와 대조 범위|반복과 변형 · 난·재·중|
|---|---|---|
|캐릭터 01\~02|직업 표현 5, 시야 상태 4. 별도 [직업 목록 22개](data/classes.csv).|블록형 인체에 모자·무기·손 위치. 여러 시점에서 같은 역할을 알아봐야 한다. 상·상·상|
|NPC 03\~05|동행자 이름·초상 8, 거점 인물 배치 2곳, 성탄 외양 3. [도감 8+1+8칸](data/play_log.csv "Q8").|같은 인물에 이름·장비·시즌 복장과 다른 구조 과제. 동료 상·상·상|
|적 06\~08|상시 카드 3개 이름과 전체 33칸, 근접 외양 4, 비행 형태 1.|장구·색·눈·거리로 위협을 나눈다. 근접 중·상·상|
|보스 09\~10|이름 15, 경고·취약 상태 5. [All Hands](https://www.youtube.com/watch?v=oKReATQrUbs&t=880s), [Mecha Santa](https://www.youtube.com/watch?v=m0ImEoWfzhE&t=2074s).|개별 동작은 범위가 좁다. 바닥 경고·게이지 표현은 다른 경로에도 쓴다. 상·중·상|
|차량 11\~16|일반 실루엣 5, 전차 3, 경주차·부양정 각 2개 전시·카드. [차량별 출처](data/vehicles_parts.csv).|같은 계열의 윤곽과 다른 도장·장식. 차종에 따라 좌석·무장도 다르다. 일반 상·상·상|
|부품 17\~19|작업대 17항목, 공간 장치 8종, 시즌 부속 카드 5종.|부착 위치가 강화 미리보기와 실제 주행에서 일치해야 한다. 작업대 상·상·상|

![Q112 · 견인 공간을 뒤로 늘린 미리보기.](figures/Q112.jpg) ![Q118 · 같은 차체에 자동 사격 장치를 얹는다.](figures/Q118.jpg) ![Q120 · 옆면에는 인물 보호용 부품이 붙는다.](figures/Q120.jpg)

[확인·해석] 비선물 전차 계열의 등록은 개발자 상품 74개에 판매 비활성 패스 1개를 더한 75개다. 같은 차량명으로 등록된 묶음과 별도 권한을 분리했다. 같은 메시나 충돌체를 공유하는지는 [미확인]이다.

<!-- page 089 -->

#### 한 자산을 여러 목표에 사용하는 방식

|대상·행|관찰한 하한과 예시|변형·쓰임 · 난·재·중 [해석]|
|---|---|---|
|무기 20\~22|근접 형태 4, 화기 표시명 20, 시즌 화기 이름 5.|같은 총의 색과 장식, 조준·장전 자세를 분리한다. 화기 상·상·상|
|소모품 23\~24|회복·휴대 연료 아이콘 5, 탄 구분 6.|묶음 수·한도만 달라도 소비 선택이 바뀐다. 탄 중·상·상|
|상호작용 25\~28|수거물 형태 18, 잔해 대상 3, 급유·거래 설비 3, 기지 장치 5.|홍학은 장식이자 매각품이다. [폐차](https://static.allthings.how/wp-content/uploads/2026/12/road-to-area-51-classes-guide-2122441512-3.webp)는 연료·회수의 선택을 준다. 수거물 중·상·상|
|건축 29\~33|허브 기능 4, 초기 야외 4, 거점 용도 6, 산 시설 4, 북극 구역 6.|같은 상점을 간판·포치와 날씨로 구분한다. 거점 중·상·상|
|건축 모듈 34\~36|외벽 단위 6, 경계 요소 5, 공방 실내 단위 5.|기둥·계단·차양·처마·간판을 반복한다. 외벽 중·상·중|
|도로 37\~39|일반 구간 형태 5, 노변 반복물 6, 겨울 경로 5.|전신주·반사등·철로를 일정 방향으로 반복한다. 노변 하·상·상|
|자연 40\~41|야외 6, 겨울 지형·식생 5.|눈과 침엽수·빙주, 사막의 윤곽. 겨울 중·상·중|
|장식 42\~44|생활 소품 5, 차량·도로 표지 4, 시즌 모티프 7.|한정 장식이 길과 상점을 묶는다. 생활 하·상·중|
|UI 45\~52|행동 문구 16, 거래·제작 화면 5, 다운·결말 등 7상태.|대상과 언어가 달라도 같은 행동은 한 번 센다. 상호작용 중·상·상|
|동작 53\~54|승하차·도구·주행과 연출의 두 묶음.|차 위에 서서 쏠 때도 조준이 맞아야 한다. 차량 상·상·상|
|VFX 55\~57|이동·날씨 5, 전투 8, 유도·보상 5종.|방향 호·경고 원·섬광이 다른 적에도 쓰인다. 전투 상·상·상|
|사운드 58\~59|상황음·전투 등 두 묶음. [청취 구간](#c15).|짧은 신호와 배경 리듬을 재사용할 수 있다. 중·상·상|

[미확인] 고유 AnimationId·SoundId를 식별한 수는 0이다. 동작과 소리가 존재해도 독립 파일 수를 알 수 없다. 전체 규모에는 제작사 인벤토리와 중복 제거된 모델·재질·리그·클립 ID가 필요하다.

<!-- page 090 -->

#### 넓은 도로를 만드는 반복과 비용이 큰 예외

![Q208 · 출발 주택과 나무 울타리, 추락지 연기, 초록 안내선을 한눈에 볼 수 있다.](figures/Q208.jpg) ![Q238 · 주행 중에는 큰 지역명과 도로의 작은 반복 요소가 속도감을 나눠 맡는다.](figures/Q238.jpg)

[해석] 59개 묶음에 등급을 붙이면 재사용 가능성이 높은 묶음은 **47개**다. 그중 3개는 제작 난도 하, 27개 중, 17개 상이다. 이 비중은 연구자가 분류한 기회다. 제작자 원본의 실제 공유율은 알 수 없다.

|반복 범위|제작상 이점 [해석]|반복이 비용이 되는 조건 [해석]|
|---|---|---|
|길과 노변|가드레일·전선·철로로 길의 폭과 속도를 읽는다. [북극 철로](data/play_log.csv "Q241")와 [평행 철도](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=2115s)가 있다.|전조등·안개 속에서 모두 같아 보이면 다음 분기를 놓친다.|
|마을의 외벽|[시장 표식](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-north-pole-towns-shops-shot-06-358e2126-wm-tr.jpg)과 [같은 네 기능](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=1441s)을 배경이 바뀌어도 찾을 수 있다.|상점과 전리품 위치까지 쉽게 외우면 새로운 수색은 줄고 수거 이동만 남는다.|
|전투실과 보스|[공방 별 문](https://cdn.nerdschalk.com/wp-content/uploads/2026/12/road-to-area-51-north-pole-ending-shot-07-ef4a5fc2-wm-br.jpg)과 [기지 바닥](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4275s)은 접근 방향·대기선을 구분한다.|서로 다른 보스·카메라·조명·음향·탈출 연출이 맞아야 한다. 한 결말에서만 쓰면 노출 기회가 적다.|

> **핵심 인사이트 · 한 대의 폐차에서도 세 가지 쓸모를 찾는다.** [해석] 폐차에 도달한 사람은 연료, 폐품과 실내 수색 중 원하는 것을 고른다. 차량 보정값이 같은 도색 하나를 추가하는 일과 비교할 때 새로 생기는 결정을 셀 수 있다. 실제 공수·판매·재사용 횟수는 [미확인]이다.

<!-- page 091 -->

<a id="c22"></a>

---

## 추가 분석

---

### A1. 유저 연령대와 커뮤니티 운영

*요청일 2027-01-02 · 질문: 미조사로 남은 유저 연령대, 커뮤니티 운영 부분도 분석해*

> **핵심 인사이트 · 이 질문의 결론** [해석] 이 게임은 Discord에 들어오지 않은 사람에게도 **로비에서 공동 목표를 보여 준다.** 좋아요 5,000개를 채우면 표지판에 코드를 공개하고, 곧바로 다음 목표 7,500개를 걸었다. 반면 새해 코드는 Discord에서 먼저 퍼져 보상 내용조차 밖에서 확인하기 어려웠다.

#### 유저 연령대는 어디까지 알 수 있나

[확인] Roblox가 공개하는 나이 비율은 **플랫폼 전체** 값뿐이다. 게임별 비율은 제작자만 볼 수 있다.

| 연령대 | 비율 | 세대로 보면 |
|---|---:|---|
| 13세 미만 | 34% | 모두 알파세대 |
| 13~17세 | 37% | 13세는 알파세대, 14세부터 Z세대 |
| 18세 이상 | 29% | 30세까지 Z세대 |

[확인] 2026년 9월 30일까지 7일 동안 나이를 확인한 일일 이용자를 나눈 [회사 추정치](https://s27.q4cdn.com/984876518/files/content_files/Q3-2026-Earnings-Shareholder-Letter.pdf)다. 나이를 확인한 사람은 전체의 64%다. 세대는 2027년 1월의 나이로 나눴다. 이 비율을 이 게임의 비율로 옮겨 쓰면 안 된다.

[확인] 콘텐츠 등급은 Mild라 등급만 보면 5세부터 이용할 수 있다. 이 게임의 유저 나이를 직접 밝힌 자료는 찾지 못했다. [해석] 음성 채팅으로 역할을 나누는 영상이 많지만, 어린 유저에게는 대화가 막혀 있을 수 있다. 연료와 수리 같은 핵심 요청은 버튼이나 표시로도 전할 수 있어야 한다.

#### 소식이 닿는 곳

| 채널 | 규모 | 맡은 역할 |
|---|---:|---|
| [Roblox 그룹](https://www.roblox.com/communities/51718762) | 1,817,429명 | 코드를 쓰려면 가입해야 한다. 공지는 조회되지 않았다. |
| 공식 이벤트 | 조회된 2건 | 업데이트 내용과 다음 일정을 알리고 의견을 커뮤니티로 안내한다. |
| [공식으로 안내되는 Discord](https://discord.gg/area51roblox) | 19,327명 | 공지와 코드를 먼저 올리는 곳으로 전해진다. |

[확인] 2026년 6월 30일부터 [외부 소셜 링크는 나이를 확인한 16세 이상에게만 보인다](https://devforum.roblox.com/t/roblox-kids-and-select-global-launch-upcoming-updates-to-eligibility-ads-manager-and-expedited-review/4685717). [해석] 그룹 가입을 요구하면서 그룹에는 공지를 올리지 않는다. 회원 180만 명에게 직접 말할 기회를 쓰지 않는 셈이다.

#### 업데이트를 알리는 리듬

| 시작(한국 시각) | 행사 | 등록 시점 | 알림 신청 |
|---|---|---:|---:|
| 1월 1일(금) 07:00 | New Years Eve Update! | 7일 전 | 278,743 |
| 1월 10일(일) 07:00 예정 | SEASON 1: HARDCORE | 9일 전 | 80,493 |

[확인] 2026년 7월 이후 시작하는 [공식 이벤트 2건](https://apis.roblox.com/virtual-events/v1/universes/10776816185/virtual-events)을 조회했다. 알림 신청은 1월 2일 오후 2시 무렵의 누적 값이며 실제 참여 인원이 아니다. [전체 기록](explorer.html#community_ops)

[확인] 새해 업데이트 안내 안에서 1월 10일 하드코어 모드를 미리 알리고, 별도 이벤트로 알림을 받았다. 하드코어 행사는 조회한 시각에 아직 시작 전이라 신청이 더 늘 수 있다.

#### 코드와 좋아요 목표

[관찰] 12월 8일에는 좋아요 5,000개를 채운 코드를 [로비 표지판에 공개했다](https://kodegg.com/en/roblox/road-to-area-51/updates/). 보상은 대체로 스탬프 25~50개와 깃발, 배기 효과다. 게임의 승패를 바꾸지 않는 꾸미기 중심이다. [관찰] 눈 배기 효과 코드는 XMASSMOKE와 XMASSNOW 두 이름으로 돌았고, UPD51의 보상도 [자료마다 다르다](https://robloxden.com/game-codes/road-to-area-51). 코드 이름과 보상, 종료 시각을 게임 안 목록 하나로 보여 주면 이런 혼동이 줄어든다.

#### 문제가 생겼을 때

[관찰] 첫 패치를 알린 12월 6일에는 [오류와 편의 개선 50건 이상, 콘솔 지원](https://pluvarion.com/games/10776816185/events/)을 함께 적었다. 사흘 뒤에는 저사양 모드를 더하고 혼자 하던 방에 다시 들어가지 못하던 문제를 고쳤다. [해석] 출시 첫 주의 수정 기록을 모아 보여 준 점은 따라 할 만하다.

#### 우리 게임에 적용한다면

| 결정 | 만들 것과 판단 기준 |
|---|---|
| 먼저 만들 것 | 로비의 공동 목표 표지판과 게임 안 코드 목록. 표지판을 본 유저의 코드 사용률을 본다. |
| 비교 실험할 것 | 다음 일정을 업데이트 공지 안에서 알릴 때와 별도 글로 알릴 때. 알림 신청 수를 비교한다. |
| 보류할 것 | 그룹 가입을 코드의 조건으로 거는 방식. 가입한 회원에게 보낼 정기 공지가 생긴 뒤에 쓴다. |

---

### A2. 시간대로 본 지역과 Discord 공지, 새해 코드

*요청일 2027-01-02 · 질문: 지금 미조사 있음으로 나오는 것들 모두 전수조사 별도 세션으로 시작해*

> **핵심 인사이트 · 이 질문의 결론** [해석] 이 게임의 업데이트 내용은 Discord에 들어가지 않아도 **Roblox 공식 이벤트에서 읽을 수 있다.** 빈틈은 다른 곳에 있다. 새해 코드 다섯 개는 이름만 전해졌고 보상이 빠졌다. 스크립트 부정행위를 어떻게 처리하는지도 밖에서는 보이지 않는다.

#### 어느 시간에 사람이 많은가

| 게임 | 가장 붐빈 시각(UTC) | 미국 동부 시각 | 가장 한산한 시각(UTC) |
|---|---|---|---|
| **Road to Area 51** | 18~19시와 03시, 평균의 113% | 13~14시와 22시 | 11시, 79% |
| Snipe For Animals | 16~17시, 114% | 11~12시 | 23시, 87% |
| One Armed Drivers | 18시, 168% | 13시 | 05시, 44% |

[관찰] 12월 28일부터 1월 1일까지 닷새의 정각 동접을 그날 평균과 비교했다. 세 게임 중 Road to Area 51만 미국의 늦은 저녁에 한 번 더 붐볐다. [시간별 기록](data/hourly_pattern.csv)

[추정] 북미 저녁에 친구와 모여 하는 사람이 적지 않다는 약한 단서다. 연휴 기간이고 행사도 섞여 있어 **국가별 비율로 바꿀 수 없다.** 밤 시간 공지나 이벤트를 시험할 시각을 고르는 데만 쓴다.

#### 공지에는 무엇이 적혔나

[확인] 새해 업데이트의 [공식 이벤트 글](https://apis.roblox.com/virtual-events/v1/universes/10776816185/virtual-events)은 여섯 가지를 차례로 알린다. 방문 2억 회 감사, 매시간 무료 상자, 스탬프 2배 기간, 직업과 날씨와 차량 추가, 오류 수정, 1월 9일(UTC) 하드코어 모드다. 마지막 줄에서는 버그와 의견을 커뮤니티로 보내 달라고 한다. 같은 안내는 [12월 6일 이후의 행사 글](https://pluvarion.com/games/10776816185/events/)에 되풀이된다.

[관찰] Discord 공지는 [중계 사이트의 요약 8건](https://kodegg.com/en/roblox/road-to-area-51/updates/)으로 읽었다. 12월 7일 첫 패치부터 1월 1일 새해 업데이트까지다. [해석] 업데이트 소식은 두 곳에서 겹치지만 새해 코드는 Discord에만 있었다.

#### 새해 코드 다섯 개

[관찰] HAPPY2027, COUNTDOWN, NYEPLATE, NYEGLOW, 200M은 1월 1일 공식 Discord에서 나왔다. [중계 사이트](https://kodegg.com/en/roblox/road-to-area-51/)는 원래 공지에 보상 설명이 없다고 적었다. 다른 코드 목록 일곱 곳에는 1월 2일까지 이 코드가 없었다.

[추정] NYEPLATE와 NYEGLOW는 이름으로 보아 번호판과 불빛 꾸미기일 수 있다. 실제 보상은 입력해 봐야 안다. [해석] 보상을 적지 않으면 급히 들어올 이유가 약해진다. 코드와 보상, 끝나는 시각을 한 줄로 묶어 공지한다.

#### 스크립트 부정행위

[관찰] 게임 설명, 공식 이벤트 글과 Discord 공지 요약 8건에서 차단 기준이나 신고 방법을 찾지 못했다. 처리하지 않는다는 뜻은 아니다. 다른 게임은 기준을 공개한다. Snipe For Animals는 12월 16일 [24시간에서 1주까지 차단한다고 알리면서](https://kodegg.com/en/roblox/snipe-for-animals/updates/) 매크로는 허용했다. Drag a Zombie Home은 [게임 설명](https://www.roblox.com/games/110301899020581)에 부정 프로그램을 쓰면 차단한다고 적었다.

[확인] Roblox는 제작자가 기간을 정해 이용자를 막는 [차단 기능](https://create.roblox.com/docs/reference/engine/classes/Players)을 제공한다. 이 게임이 쓰는지는 [미확인]이다. [해석] 협동 게임에서는 한 사람의 부정행위가 파티 전체의 긴장을 없앤다. 차단 기준과 함께 파티를 안전하게 떠나는 방법도 필요하다.

#### 우리 게임에 적용한다면

| 결정 | 만들 것과 판단 기준 |
|---|---|
| 먼저 만들 것 | 코드, 보상, 종료 시각을 한 줄에 적는 공지 틀. 게임 안에도 같은 내용을 띄우고 입력 실패 횟수를 본다. |
| 비교 실험할 것 | 행사를 미국 오후에 열 때와 저녁에 열 때. 친구와 함께 들어온 비율과 한 판을 끝낸 비율을 비교한다. |
| 보류할 것 | 부정행위 자동 차단. 정상 유저를 잘못 막는 비율을 확인하기 전에는 기록만 하고 사람이 판정한다. |

---

## Reference

**추가 분석 A1**의 조사일은 2027년 1월 2일이다. 그룹 회원과 행사는 오후 2시 무렵 Roblox 공개 API에서, Discord 인원은 초대 정보에서 읽었다. 서버에 들어가거나 코드를 입력하지는 않았다. X 게시물과 로그인이 필요한 공식 링크는 확인하지 못했다. 항목별 출처와 한계는 [연령대와 커뮤니티 운영 자료](explorer.html#community_ops)에 있다.

**추가 분석 A2**의 조사일은 2027년 1월 2일이다. 시간대 비교는 Maven과 RoCensus의 정각 표본으로 계산했다. 세 게임 모두 12월 28일부터 닷새이며 평소 학기 중의 모습과 다를 수 있다. 공지는 공식 이벤트 글과 중계 사이트의 요약을 읽었고 Discord에는 들어가지 않았다. 새해 코드를 다룬 쇼츠 두 편은 재생할 수 없어 내용을 확인하지 못했다. 코드를 직접 입력하지 않았다.

### 출처를 다시 찾는 순서

**자료 기준일은 2026년 12월 30일 UTC다.** 공지 제목과 가격·잔량·동접은 이후 바뀔 수 있다. 본문에서 특정 장면이나 가격을 누르면 외부 자료 또는 해당 기록이 담긴 표로 연결된다. PDF에서 외부 링크는 원문으로, CSV 표시는 이 안내로 이동한다.

**PDF의 첨부 파일 패널**에서 CSV 45개를 열 수 있다. 자료 이름은 evidence_map.csv에서 찾는다. 첨부를 지원하지 않는 뷰어에서는 함께 제공한 data 폴더를 이용한다. [HTML 보고서](report.html)에서는 [데이터 탐색기](explorer.html)가 해당 표를 연다.

|질문|우선 확인할 출처|확인 범위|
|---|---|---|
|어떤 게임인가|[게임 페이지](https://www.roblox.com/games/115862955981341/Road-to-Area-51) · [게임 정보](https://games.roblox.com/v1/games?universeIds=10776816185) · [게시 그룹](https://groups.roblox.com/v1/groups/51718762) · [공개 작품](https://games.roblox.com/v2/groups/51718762/gamesV2?accessFilter=Public&limit=100&sortOrder=Asc) · [Place 목록](https://develop.roblox.com/v1/universes/10776816185/places?limit=100&sortOrder=Asc)|다른 Area 51 생존 게임과 구별한다. 소유자가 같아도 동일 제작팀으로 가정하지 않는다.|
|언제 무엇이 바뀌었나|[Roblox 행사](https://apis.roblox.com/virtual-events/v1/universes/10776816185/virtual-events?limit=50) · [북극 원문](https://www.roblox.com/events/261949649728963346) · [과거 행사 보존](https://pluvarion.com/games/10776816185/events/) · [로비 공지](data/play_log.csv "P8") · [변경 내역](data/updates.csv)|공식 일정·게임 내 남은 시간·실제 종료를 구분한다. 종료된 서버의 패치 원문이 없으면 2차 자료로 표시했다.|
|언제 사람이 몰렸나|[평가](https://games.roblox.com/v1/games/votes?universeIds=10776816185) · [Rolimon’s](https://www.rolimons.com/game/115862955981341) · [RoVitals](https://rovitals.com/game/115862955981341) · [Pluvarion](https://pluvarion.com/games/10776816185/) · [GameData.live](https://gamedata.live/game/road-to-area-51) · [Trendoday](https://trendoday.com/roblox/game/10776816185-road-to-area-51)|집계 시각과 서비스별 추적 시작일을 비교한다. 표본 밖 최고 동접은 미확인이다.|
|상품과 업적은 몇 개인가|[패스](https://apis.roblox.com/game-passes/v1/universes/10776816185/game-passes?passView=Full&pageSize=100) · [개발자 상품](https://apis.roblox.com/developer-products/v2/universes/10776816185/developerproducts?limit=100) · [플랫폼 배지](https://badges.roblox.com/v1/universes/10776816185/badges?limit=100&sortOrder=Asc) · [개별 상품 주소](data/monetization.csv)|상품 목록은 다음 페이지까지 조회했다. 등록·직접 노출·구매·지급은 모두 다르다.|
|구현 근거는 무엇인가|[Roblox Creator Hub](https://create.roblox.com/docs) · [31개 가설과 공식 문서 연결](data/implementation.csv)|공식 엔진 기능의 존재와 해당 게임의 실제 사용 여부를 분리한다. 외부에서 볼 수 있는 동작만 썼다.|

#### 링크와 보존 방법

[본문 외부 주소](data/references.csv)는 같은 URL을 한 행으로 묶고 링크 표기와 관련 장·쪽을 적었다. CSV 안에서만 쓴 공략·개별 상품 근거는 해당 행에 있다. 후속 조사 때는 게시일·화면 상태·열람일을 대조해야 한다. 계정별 추천·지역·로그인 요건이나 삭제로 원문을 못 볼 수 있다.

<!-- page 124 -->

### 직접 플레이와 영상 표본의 경계

|자료|판독 방법과 범위|행동 비율 계산 여부|
|---|---|---|
|[직접 플레이 A·B·C](data/play_log.csv)|기존 LV3, 일반·일반·북극의 1인 세 판. A는 시간 노트, B와 C는 노트와 직접 화면이다. 결제·보상 청구는 하지 않았다.|정지·재시도와 조사 시간을 포함한다. 입력에서 화면까지 사례별 시간만 제시했다.|
|[K · KeeTee](https://www.youtube.com/watch?v=N8t2__5-Cjw)|협동 장편. 로비·첫 집에서 [75:25 결산](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=4525s)까지 정시 151개. 2인 사수와 운전 교대, NPC 소생.|30초. 무편집 여부는 미확인이다.|
|[Z · Zisyun20](https://www.youtube.com/watch?v=nSRi2c6h_PI)|터치 솔로 74개. 매각·단가·보급·[73:53 결과](https://www.youtube.com/watch?v=nSRi2c6h_PI&t=4433s). 기종과 [사용 직업](https://www.youtube.com/watch?v=nSRi2c6h_PI&lc=UgzQy4abFYzqpro6EyJ4AaABAg.AedRI5KgM60AefB3u-jndT)은 제작자 설명이다.|약 60초. 제작자 답글은 시청자 표본 78건과 별도다.|
|[Y10 · Daptoper](https://www.youtube.com/watch?v=TmrG56BQfaY)|4인 실황 본편 80개. 첫 레벨·편성 뒤 [82:35 결산](https://www.youtube.com/watch?v=TmrG56BQfaY&t=4955s)과 로비 복귀까지 일부 보강.|60초. 내부 관측 별칭 D와 같은 영상이다.|
|[T · TagBoom](https://www.youtube.com/watch?v=envX6I81sRc)|약 20분에 [105분 결산](https://www.youtube.com/watch?v=envX6I81sRc&t=1197s)을 담았다. 정시 40개와 보스 변화.|약 30초. 편집 영향의 대조용이다.|
|[첫 플레이 표방](https://www.youtube.com/watch?v=k5IcI-ZRglQ) · [기록 도전](https://www.youtube.com/watch?v=Yq6BoHsDaVA) · [속도 도전](https://www.youtube.com/watch?v=-plOgOd7hcw)|패드, 달성 조건, 14분 도심과 36분 본선을 대조한다. 최초 가입 여부와 공인 기록은 미확인이다.|선택 장면만. [분기 모음](https://www.youtube.com/watch?v=R1NAc-3X064)·[산악](https://www.youtube.com/watch?v=oKReATQrUbs)·[북극](https://www.youtube.com/watch?v=m0ImEoWfzhE)도 경로를 보는 데 썼다.|
|[YouTube Shorts](https://www.youtube.com/watch?v=5Ryfjf2VcaM) · [TikTok 1](https://www.tiktok.com/@zetdongyu/video/7718042241373097237) · [TikTok 2](https://www.tiktok.com/@hiskoplays/video/7718114468806282518)|대사·위협·전환 시점과 참여 표시를 읽었다. TikTok 링크는 시작점으로 이동한다.|전체 판의 시간 비중에서 제외했다.|

[관찰] [37편](data/video_analysis.csv) 중 수치만 본 YouTube 6편을 제외해 31편에서 장면을 읽었다. [784행](data/video_timeline.csv)은 정시 345, 추가 판독 375, 장 구분 64다. 같은 시각의 다른 메모는 남겨 두었다. **한 행이 새 사건 또는 독립 실험 한 건이라는 뜻은 아니다.**

[미확인] 화면 밖 입력과 잘려 나간 시간. 한국어 화면에서 K는 12/14, T는 12/9 게시로 보였고 검색 색인은 각각 하루 이르다. 표본 분류에는 시청 화면을 쓰고 검색 자료에는 원래 날짜를 남겼다.

<!-- page 125 -->

### 조사 자료를 설계 판단에 사용하는 법

|열람 목적|파일과 바로가기|읽을 때 주의할 점|
|---|---|---|
|직접 본 화면|[촬영본](data/images.csv) · [공식 그림](data/thumbnails.csv) · [기사 사진](data/screen_sources.csv)|촬영본 Q는 기사 그림과 다르다. Q108\~124는 작업대 17개 화면이다. 기기별 표시와 실제 숫자가 바뀔 수 있다.|
|도로와 물자|[차종·부품](data/vehicles_parts.csv) · [수색품](data/items.csv) · [장부](data/shop_ledger.csv) · [직업](data/classes.csv)|표시 이름·모양·단위·발견 조건이 다르면 분리했다. 등록명과 같은 사물일 수 있는 후보는 합산하지 않는다.|
|사건과 인물|[인물과 적](data/enemies_npcs.csv) · [사건](data/events.csv) · [결산](data/run_results.csv)|한 사건 안의 단계를 따로 기록했다. 비어 있는 체력이나 빈도는 0을 뜻하지 않는다.|
|외부 의견|[YouTube](data/youtube_comments.csv) · [다른 공개 반응](data/community.csv) · [우선순위](data/issues.csv)|댓글은 한국어 의역과 판독 URL을 남겼다. 시간과 위치가 변할 수 있다. 표본 밖 빈도는 미확인이다.|
|제품 판단|[중요도](data/systems.csv) · [기준 변경](data/system_scores.csv) · [연동](data/dependencies.csv) · [검증안](data/experiments.csv)|수치는 분석자의 우선순위와 비교 가정이다. 실제 원가와 로그가 생기면 바꿔야 한다.|
|전체 대조|[자료 사전](data/evidence_map.csv) · [지표 원장](data/metrics.csv) · [요청 항목 대조](data/coverage.csv)|요청서의 세부 항목 534개를 126개 묶음으로 정리했다. 탐색기에서 ‘회전 반경’처럼 검색하면 관련 쪽과 확인 한계가 나온다.|

#### 조사하지 못한 범위

[미확인] 신규 계정의 실제 이탈·잔존, 출시일을 증명하는 공개 전환 이력, 지역별 구매와 매출, 난수·적 스탯 원표, 모든 제작 파일·내부 코드, 마감 뒤의 정책. 각각 익명화한 여정 기록, 제작진 공지, 정산·상품 지급 내역, 같은 버전의 반복 관찰과 제작자 자료가 필요하다.

[해석] 공략의 설명보다 실제로 입력한 결과를 우선했다. 단, 한 판에서 일어났다는 사실은 다음 판에서도 반드시 일어난다는 보장이 없다. **같은 이름과 숫자가 어느 모드, 누구의 시점, 어느 날짜에 나왔는지를 먼저 맞춘다.**

### 읽는 법과 조사 설계

#### 같은 장면을 서로 다른 자료로 확인한 방법

|표시|이 문서에서 허용한 범위|
|---|---|
|[확인]|Roblox 공식 페이지·API·인게임 공지, 정상 플레이에서 읽은 값과 행위. 상품 문구를 읽은 경우 지급 효과 실험과 구분한다.|
|[관찰]|직접 재생한 공개 영상·기사에 있는 실제 화면, 통계 서비스와 공개 발언. 댓글은 그 의견이 존재한다는 증거다.|
|[추정]|수치의 외삽, 제3자 공략만으로 알려진 규칙, 하나의 현상을 설명할 수 있는 구현 후보.|
|[해석]|재미·위험·투자 순위와 가정한 대조 실험. 이용자 전수의 실제 동기·비용을 뜻하지 않는다.|
|[미확인]|자료가 없거나 상충한 항목. 각 장과 DB에 판정에 필요한 다음 자료를 썼다. 빈 수치 칸을 0으로 읽지 않는다.|

##### 역할과 검증

[확인] 기존 역기획의 역할 분담을 적용했다. 게임 기획은 경로·전투·구조, 공간 디자인은 위치·차량·화면, BM과 밸런스는 품목·가격·보상을 추적했다. PM이 직접 플레이와 영상 연출·행동 표본을 맡아 각 역할에 같은 장면을 전달했다. 검수에서 기사와 실측이 다르면 조건과 시점을 보존했다.

[확인] **A**는 일반 출발 절차와 제작, **B**는 사체만 주유하고 기름통·폐품·총좌 제작을 생략한 뒤 모텔에 진입했고, **C**는 북극에서 빈 탱크와 분기를 시험했다. 기존 LV3의 Mac 계정이며 플레이 도중 기록을 위해 멈춘 시간을 포함한다. A는 시각 노트, B·C는 시각 노트와 선별한 직접 화면이다. [251개 실측 기록](data/play_log.csv)

[관찰] **K**는 협동 장편, **Z**는 터치 솔로, **Y10**은 4인 방송, **T**는 솔로 편집본이다. 다른 영상은 공략·첫 플레이 표방·시즌·챌린지와 인기 화면을 대조하는 데 썼다. [영상 원문](data/video_analysis.csv) · [판독 기록](data/video_timeline.csv)

[미확인] 신규 계정 실험과 한 기기에서 역할·직업·난수만 바꾼 대조 실험은 하지 못했다. 정확한 계정별 지출·잔존·원가와 서버 코드는 공개되지 않았다. 날짜는 2026년, 기본 시각은 UTC다. YouTube 게시일은 한국어 시청 화면 표기, 시각은 **분:초**다. 운영일과 업로드일이 같은 빌드를 보장하지 않는다.

<!-- page 005 -->

<a id="c01"></a>

### 전체 목차

#### 어디부터 읽을까

[해석] 핵심 경험은 02·05·13장, 비용과 효과의 관계는 11·16·19장 및 시스템 평가표, 시장 변화와 장기 위험은 01·22\~24장에 모았다.

| 구분 | 장 | 쪽 | 구분 | 장 | 쪽 |
|---|---|---:|---|---|---:|
| 요약 | [Executive Summary](#c00) | 01 | 14 | [화면과 조작 체계](#c14) | 57 |
| 기준 | [읽는 법과 조사 설계](#cscope) | 04 | 15 | [아트와 사운드 디자인](#c15) | 61 |
| 01 | [게임 기본 정보와 시장 성과](#c01) | 05 | 16 | [밸런스와 난이도](#c16) | 64 |
| 02 | [핵심 정체성과 재미](#c02) | 09 | 17 | [유저 심리와 리텐션](#c17) | 68 |
| 03 | [첫 플레이 경험과 이탈 지점](#c03) | 11 | 18 | [바이럴 영상과 숏폼](#c18) | 73 |
| 04 | [전체 게임 진행과 다섯 결말](#c04) | 15 | 19 | [수익화와 사업 모델](#c19) | 77 |
| 05 | [네 가지 게임 루프와 행동 시간](#c05) | 19 | 20 | [Roblox 기술 구현 가설](#c20) | 83 |
| 06 | [차량과 운전](#c06) | 23 | 21 | [콘텐츠와 에셋 규모](#c21) | 88 |
| 07 | [맵과 레벨 디자인](#c07) | 29 | 22 | [유저 평가와 개선 우선순위](#c22) | 91 |
| 08 | [아이템과 파밍](#c08) | 34 | 23 | [업데이트와 라이브 서비스](#c23) | 94 |
| 09 | [적과 전투](#c09) | 38 | 24 | [경쟁작과 장르 비교](#c24) | 98 |
| 10 | [생존과 자원 우선순위](#c10) | 42 | 평가 | [시스템 중요도와 의존 관계](#crank) | 104 |
| 11 | [성장과 경제](#c11) | 45 | 결론 | [최종 핵심 질문 20](#cjudge) | 116 |
| 12 | [예정된 사건과 돌발 상황](#c12) | 51 | 출처 | [Reference](#cref) | 123 |
| 13 | [멀티플레이와 소셜 경험](#c13) | 54 |  |  |  |

##### 근거를 다시 찾을 때

- **직접 플레이**는 [P·Q 실측표](data/play_log.csv), **영상**은 [시각별 화면](data/video_timeline.csv), **기사 사진**은 [캡션과 원문](data/screen_sources.csv)에서 찾는다. 본문의 영상 시각을 누르면 해당 시점으로 이동한다.
- **원자료를 비교**하려면 [데이터 탐색기](explorer.html)에서 표를 고른 뒤 물건 이름, 기록 번호, 길 이름이나 상품 ID를 검색한다. [세부 항목 색인](data/coverage.csv)에서 요청서의 표현으로 관련 쪽과 미확인 사유를 찾을 수 있다.
- [편집용 보고서](report.md)와 PDF의 장 순서는 같다. 사진은 직접 촬영본, 색이 제한된 벡터 도식은 분석용 재구성이다. 실측 뒤 공개한 자료의 수치와 현재 사이트의 값은 달라질 수 있다.

<!-- page 004 -->

<a id="cscope"></a>
