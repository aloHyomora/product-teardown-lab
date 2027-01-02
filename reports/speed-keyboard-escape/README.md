# +1 Speed Keyboard Escape

[웹 보고서](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/speed-keyboard-escape/report.html) · [데이터 탐색기](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/speed-keyboard-escape/explorer.html) · [원고](report.md) · [CSV 72개](data/)

SecretVerse Studio의 [공식 게임](https://www.roblox.com/games/95082159892680/)을 2026년 12월 31일 한국 시간 기준으로 분석했다. 추가 분석 A1과 A2는 2027년 1월 2일에 더했다. Place ID는 **95082159892680**, Universe ID는 **9584852943**이다. 동명 게임 81245647985532를 분석 대상에서 제외했다.

**놓친 다리까지 다시 달려가는 동안에도 레벨이 오른다.** [첫 낙하](https://www.youtube.com/watch?v=3txzMPLzyQ8&t=242s)에서 출발 위치로 돌아와도 Lv20이 남았다. [같은 다리](https://www.youtube.com/watch?v=3txzMPLzyQ8&t=262s)에 다시 도착했을 때는 Lv21이다. 반복을 어떻게 설명할 수 있는지, 이 해석이 맞다면 어떤 조건에서 틀릴 수 있는지 함께 기록했다.

## 질문에서 근거까지

|찾는 내용|보고서에서 볼 곳|직접 확인할 자료|
|---|---|---|
|시장성 및 흥행 이력|[14시 집계와 11시 행사 비교](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/speed-keyboard-escape/report.html#hourly) · [출시 이후 성장](images/arc.png)|[마감 수치](data/refresh.csv) · [720시간](data/refresh_hours.csv) · [장기 관측](data/market_history.csv) · [제외 조건](data/market_summary.csv)|
|처음 보는 길에서 다음 행동까지|[루프](images/loop.png) · [장면 11개](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/speed-keyboard-escape/report.html#sequence) · [감정 가설](images/feeling.png)|[상태와 판단 시점](data/design_windows.csv) · [초별 관측](data/seconds.csv) · [피드백](data/fx_samples.csv)|
|실제 이동과 성장|[이동 시간](images/run.png) · [조건별 계산기](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/speed-keyboard-escape/report.html#growth)|[71개 요구량](data/levels.csv) · [다른 채널](data/level_check.csv) · [곡선](data/curve.csv) · [가정별 결과](data/scenario.csv)|
|실패·정산·환생의 차이|[보존 도식](images/retain.png) · [승리 잔고 계산기](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/speed-keyboard-escape/report.html#spending)|[상황별 보존](data/design_save.csv) · [장비 및 이동 비용](data/bm-costs.csv) · [후반 성장](data/prestige.csv)|
|공간·시청각·월드|[키캡](images/keycaps.png) · [조작 화면](images/hud.png) · [맵](images/map.png)|[음향](data/sound.csv) · [화면 좌표](data/visual_boxes.csv) · [월드](data/visual_worlds.csv)|
|과금 · 소셜 · 라이브|[경제 흐름](images/economy.png) · [행사 현장](images/live.png)|[상품 319개](data/products.csv) · [영상 가격](data/bm-scenes.csv) · [행사 기록](data/fx_live.csv) · [공개 반응](data/market_community.csv)|
|경쟁작과 숏폼|[17개 대조작](images/peer.png) · [Vehicle Evolve 집중 비교](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/speed-keyboard-escape/report.html#vehicle)|[성과](data/peers.csv) · [행동과 비용](data/peer_rules.csv) · [영상 26편](data/videos.csv) · [추천 장면 10개](data/clips.csv)|
|추가 분석|[A1 연령대와 커뮤니티 운영](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/speed-keyboard-escape/report.html#ops) · [A2 숏폼 확산과 공지 원문](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/speed-keyboard-escape/report.html#spread)|[쇼츠 상위 영상](data/shorts.csv)|
|개발 우선순위와 한계|[최소 구성](images/minimum.png) · [40문답](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/speed-keyboard-escape/report.html#questions) · [QA와 Reference](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/speed-keyboard-escape/report.html#qa)|[50개 기능 평가](data/systems.csv) · [성공과 위험 각 10개](data/factors.csv) · [질문별 판단](data/questions.csv) · [열람 기록](data/link_status.csv)|

원고 안의 표 링크는 웹 보고서에서 열면 탐색기의 해당 행으로 연결된다. 예를 들어 [질문 1의 답과 근거](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/speed-keyboard-escape/explorer.html#questions/Q01)에서 GC12를 누르면 관찰 시각과 영상 주소가 나온다. 탐색기에서 보이는 표는 일부 열이다. 행을 선택하면 숨겨진 열과 검증 상태까지 확인할 수 있다. 내려받기는 필터 적용 전 표 전체를 저장한다.

## 읽을 때 주의할 점

- 14시 마감은 12월 31일 13시까지의 정시 표본을 포함한다. 11시 마감 자료와 겹치는 717시간을 비교했다. 비교작은 별도의 12시 마감 표를 썼다. 두 서비스의 그래프는 표본 간격이 다르므로 한 시간 안에서 먼저 평균한다. 하락률을 이용자 이탈률로 해석할 수 없다.
- 통계와 가격은 조회 당시 값이다. 통계 URL로 다시 열면 최신 시점이 보일 수 있다. 비교작 원자료 열 이름 K00~K19는 [공식 식별표](data/peer_sources.csv)에서 찾는다. 결측과 0을 구별한다.
- 영상 K의 재생 00:01이 경과 0초다. 소수점 표본 링크는 직전 정수초로 연결된다. [실제 화면 48개](data/screens.csv)는 장면 출처와 함께 인용했다. [첫 경험 11구간](data/timeline.csv)에서는 일부 화면을 다시 사용했다. PNG 도식 20개는 관측과 가설을 도해했다.
- 독립 계정이 없어 직접 플레이와 결제를 하지 않았다. 입력 시각, 서버 내부 판정, 재접속 후 보존, 음악과 효과음의 원천, 매출과 사용자별 유지율의 한계는 원고에서 구분했다. 외부 문서 열람 여부는 그 주장에 대한 보증과 다르다.

## 같은 결과 재현하기

저장소 루트에서 [검사 명령](../../pages/check.py)을 실행한다. 처음에는 필요한 패키지를 `.venv`에 설치한다.

```sh
python3 pages/check.py
```

[검산 코드](verify.py)는 CSV를 읽어 시장 집계와 등급, 첫 60초의 성장량, 레벨별 곡선과 통과 시간, 상품·질문 ID를 확인한다. 본문의 전용 기능과 40문답이 모두 만들어지는지, 탐색기가 데이터를 반영하는지도 확인한다. 외부 조회나 게임 내부 검증은 수행하지 않는다.

[원고](report.md), [자료 선택 목록](tables.txt), CSV를 변경하면 [렌더러](render.py)로 `explorer.html`을 갱신한 뒤 검산한다. 웹 보고서는 배포할 때 원고에서 만들어진다. 관측치가 달라지면 본문 수치와 분석용 PNG도 따로 대조한다.

```sh
.venv/bin/python -B reports/speed-keyboard-escape/render.py
python3 pages/check.py
```

Windows에서는 `.venv/bin/python` 대신 `.venv\Scripts\python`, `python3` 대신 `py`를 쓴다.

웹 보고서는 사이트 빌더가 공통 화면으로 만들며, 그래프와 계산기는 `render.py`의 `article()`이 더한다. 오프라인에서는 이 폴더 전체를 유지한 채 [explorer.html](explorer.html)을 열거나 `python3 pages/check.py --serve`로 사이트를 연다. 원영상과 외부 통계에는 인터넷 연결이 필요하다.
