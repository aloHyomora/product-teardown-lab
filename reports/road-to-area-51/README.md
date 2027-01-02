# Road to Area 51 역기획 분석

[Roblox 게임 원문](https://www.roblox.com/games/115862955981341/Road-to-Area-51) · Place `115862955981341` · Universe `10776816185` · 2026년 12월 30일 UTC 조사

**[해석] 이 게임은 51마일 안에 몇 번, 누구를 위해, 어떤 위험을 감수하고 트럭을 세울지 묻는다.** 정차하면서 얻은 물건은 연료나 현금이 되고, 구한 사람은 나중에 쓰러진 나를 일으킨다. [Earl 탑승 11분 15초](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=675s)와 [구조 장면 31분 15초](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1875s)를 이어 보면 이 판단을 검토할 수 있다.

## 보고서 열기

[웹 보고서](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/road-to-area-51/report.html)와 [데이터 탐색기](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/road-to-area-51/explorer.html)는 브라우저에서 바로 열립니다. [전체 목록](https://xreal-mafia-tbd.github.io/product-teardown-lab/)에서 다른 게임도 볼 수 있습니다.

**GitHub에서 바로 읽으려면** [요약과 전체 본문](report.md), [시스템 평가](report.md#시스템-중요도와-의존-관계), [최종 질문 20개](report.md#최종-핵심-질문-20)로 이동한다. 아래의 탐색기 링크는 [저장소 ZIP](https://github.com/XREAL-Mafia-TBD/product-teardown-lab/archive/refs/heads/main.zip)을 풀고 `reports/road-to-area-51` 폴더에서도 사용할 수 있다.

- [웹 보고서](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/road-to-area-51/report.html)에서 목차로 이동하고 그림을 누르면 확대할 수 있다. 표 이름과 실측 번호를 누르면 [데이터 탐색기](explorer.html)가 열린다. 영상과 외부 출처는 인터넷 연결이 필요하다.
- [인쇄용 PDF](output/pdf/Road-to-Area-51.pdf)는 A4 125쪽이다. 장 번호 순서로 인쇄한 판이며, 웹 보고서와 Markdown은 같은 장을 [공통 목차](../../prompts/03-report-template.md)에 맞춰 다시 배열했다. 책갈피로 장과 질문에 이동할 수 있다. 첨부 파일 패널을 지원하는 뷰어에서는 45개 CSV를 추출할 수 있다. [data 폴더](data/)에서 [연령대와 커뮤니티 운영](data/community_ops.csv)과 [시간대별 동접](data/hourly_pattern.csv)을 뺀 파일과 내용이 같다. 두 표와 추가 분석 A1·A2는 2027년 1월 2일에 웹 보고서에만 더했고 자료 사전도 그에 맞춰 바꿨다.
- [편집 가능한 Markdown](report.md)은 [figures 폴더](figures/)의 SVG와 JPG를 상대 경로로 불러온다. 웹 보고서는 배포할 때 이 원고에서 만들어진다. PDF와 탐색기는 사본이므로 원고를 수정해도 자동 갱신되지 않는다.

|읽고 싶은 내용|쪽|바로가기|
|---|---:|---|
|핵심 판단과 역할 분담, 5종 근거 표기|1~4|[요약](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/road-to-area-51/report.html#c00) · [조사 설계](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/road-to-area-51/report.html#cscope)|
|시장, 진입 경험, 다섯 결말, 시간 배분|5~22|[시장](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/road-to-area-51/report.html#c01) · [첫 경험](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/road-to-area-51/report.html#c03) · [전체 흐름도](figures/progression.svg) · [루프](figures/loops.svg)|
|트럭, 도로, 물건, 전투, 생존, 경제|23~50|[차량](figures/truck.svg) · [개념도](figures/map.svg) · [재화 흐름](figures/economy.svg)|
|사건과 협동, 조작, 연출, 난이도, 심리|51~72|[UI 1](figures/wire-1.svg) · [UI 2](figures/wire-2.svg) · [성장과 난도](figures/balance.svg) · [감정](figures/emotion.svg)|
|숏폼, 수익화, 구현, 에셋, 반응, 운영, 일곱 작품 비교|73~103|[상위 영상](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/road-to-area-51/report.html#c18) · [상품 분석](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/road-to-area-51/report.html#c19) · [경쟁작](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/road-to-area-51/report.html#c24)|
|시스템 35개, 10개 평가 축과 의존 관계 116개|104~115|[점수와 근거](explorer.html#systems) · [연결도](figures/dependencies.svg) · [전체 행렬](figures/system-matrix.svg)|
|최종 질문 20개와 출처|116~125|[최종 판단](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/road-to-area-51/report.html#cjudge) · [출처 안내](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/road-to-area-51/report.html#cref) · [요청 항목별 위치](data/coverage.csv)|

### 질문에서 바로 찾기

[요청 항목 대조표](explorer.html#coverage)는 필수 결과물 20종, 본문 24장, 최종 질문 20개, 추가 파일 10종과 세부 주제 126묶음으로 구성했다. 요청서의 각 장에서 글머리표로 나열한 534개 항목은 관련된 것끼리 묶었다. 행을 열면 연결된 본문·표, 해당 질문에 대한 판정과 한계, 더 필요한 자료를 확인할 수 있다.

- [회전 반경](explorer.html#coverage/T06-04)에서 조향을 어느 수준까지 실측했는지 확인할 수 있다.
- [안전지대 도달 간격](explorer.html#coverage/T07-05)에는 평균과 분모, 마을과 저장점의 차이가 있다.
- [최종 질문 20개](explorer.html#coverage?1=%EC%B5%9C%EC%A2%85%20%EC%A7%88%EB%AC%B8)에서 관심 있는 결론을 고른 뒤 연결된 본문을 열 수 있다.

## 기획 회의에서 근거를 확인하는 법

1. **연료 소진의 결과**를 보려면 [일반 주행 정지](explorer.html#play_log/Q101)와 [재출발](explorer.html#play_log/Q102), 북극에서 [주유 전](explorer.html#images/Q202)과 [주유 후](explorer.html#images/Q204)를 비교한다. 0% 표시가 즉시 전멸을 뜻하는지, 사체가 현금과 연료를 동시에 주는지 구분할 수 있다.
2. **행동 비중**은 [네 영상 비교](explorer.html#mix)에서 항목을 선택해 해당 시점으로 돌아간다. 격점 A와 B는 정시 표본을 홀수·짝수 순서로 나눠 본 결과다. 영상 속 행동과 게임 내 결산 시간을 구분한다.
3. **투자 우선순위**는 [가중치 실험](explorer.html#bench)에서 경험과 부담을 다르게 평가해 본다. 순위가 바뀌면 해당 행에서 근거와 제거 시 영향을 확인하고, 비교 결과를 CSV로 저장할 수 있다. [실험 16개](explorer.html#experiments)는 다음 검증 제안이다.
4. **작업대와 입수 조건**은 [실측 Q108](explorer.html#images/Q108)에서 [부품 VP212](explorer.html#vehicles_parts/VP212)로 이동해 대조한다. 미리보기와 제작 성공을 구분한다. [전체 그림 34종](explorer.html#charts)과 [직접 촬영 137장](explorer.html#images)은 별도 목록에 있다.
5. **마을과 전투 순서**는 [세 판의 마을 간격](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/road-to-area-51/report.html#pg33)과 [전후 장면](explorer.html#route_intervals?1=%EB%A7%88%EC%9D%84%20%EC%A7%80%EB%AA%85%20%EB%85%B8%EC%B6%9C%20%C2%B7%20%EC%9E%AC%EC%83%9D%20%EC%8B%9C%EA%B0%81)을 대조한다. [매입 장부](explorer.html#shop_ledger)에는 주크박스와 피아노를 $180에 판 솔로와 4인 영상의 거래 전후 잔액이 있다.

## 주요 원자료

|게임 내용|판단과 근거|
|---|---|
|[아이템 304행](data/items.csv) · [적과 NPC 104행](data/enemies_npcs.csv)|[시스템 35개](data/systems.csv) · [평가 가정별 순위](data/system_scores.csv)|
|[차량과 부품 261행](data/vehicles_parts.csv) · [이벤트 152행](data/events.csv)|[실측 기록 251행](data/play_log.csv) · [첫 경험 시간대](data/ftue_windows.csv)|
|[에셋 59묶음](data/assets.csv) · [클래스 22행](data/classes.csv)|[영상 타임라인 784행](data/video_timeline.csv) · [영상별 분석](data/video_analysis.csv)|
|[수익화 상품 451건](data/monetization.csv) · [매매 장부](data/shop_ledger.csv)|[시장 시계열](data/market_history.csv) · [패치 전후 비교](data/market_windows.csv)|
|[기술 가설](data/implementation.csv) · [경쟁작 20개 항목](data/competition.csv)|[전체 자료 사전](data/evidence_map.csv) · [본문 외부 주소 607건](data/references.csv)|

CSV는 UTF-8 BOM 형식이다. 스프레드시트로 가져올 때 ID, 분초와 날짜 열을 텍스트로 설정하면 긴 번호와 앞자리 0을 유지할 수 있다. 아이템·적·차량·이벤트에는 변형, 한 사건의 단계, 이름과 동일성 검증이 필요한 후보가 포함된다. 행 수와 고유 콘텐츠 수를 구별하고, 빈칸을 0으로 계산하지 않는다.

## 조사 범위와 검수

- **[확인]** 기존 LV3 계정으로 Mac에서 일반 1인 두 판과 북극 1인 한 판을 진행했다. 세 판 모두 초반에 쓰러졌다. P는 첫 판 시각 노트다. Q는 첫 귀환 뒤의 노트와 선별한 사진이다. 일부 입력 앞뒤에는 기록을 위해 정지한 시간이 있다.
- **[관찰]** YouTube 35편 중 29편과 TikTok 2편에서 장면을 판독했다. 784행은 정시 표본 345개, 보강 판독 375개, 제작자의 장 구분 64개다. [영상별 행동 비중](data/time_shares.csv)은 정시 표본만 사용했다. 완주 결과는 [다른 플레이어들의 영상](data/run_results.csv)에서 대조했다. 댓글은 표본 안의 사례다.
- **[추정]·[해석]·[미확인]** 통계 서비스의 체류 시간, 공략의 수치, 감정 곡선, 기술 가설, 투자 효율과 실제 운영 지표를 구분했다. 실제 리텐션, 결제 전환율, 매출, 제작비, 내부 구현은 미확인이다. 기준 시각과 추후 필요한 자료는 [지표 원장](data/metrics.csv)과 [요청 항목 대조표](data/coverage.csv)에 정리했다.
- PM이 직접 플레이와 영상 연출을 맡고, 게임 기획·비주얼 및 공간·BM 및 밸런스 담당이 조사한 뒤 근거를 교차 검수했다. 본문의 이미지 95개가 웹 보고서와 일치하는지 확인했다. 공식 상품 ID와 가격, 시간 점유율, 거래 전후 잔액, 시스템 순위, PDF 책갈피·첨부 파일을 대조했다. 링크는 조사 시점 기준이며 로그인, 지역, 삭제, 버전 변경에 따라 달라질 수 있다.
