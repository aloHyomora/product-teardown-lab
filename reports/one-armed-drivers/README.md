# One Armed Drivers [ALPHA] 역기획

[웹 보고서](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/one-armed-drivers/report.html) · [데이터 탐색기](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/one-armed-drivers/explorer.html) · [공식 게임](https://www.roblox.com/games/118491569200856/One-Armed-Drivers)

2027년 1월 1일 UTC 기준으로 조사했다. 추가 분석 A1(연령대와 커뮤니티 운영)과 A2(숏폼 확산과 제보, 가입 선물)는 1월 2일에 더했다. [원고](report.md)의 마지막 절에서 영상 7편의 채널과 관찰 조건을 확인할 수 있다. 장면 판독은 공개 플레이 영상에 근거한다. 직접 플레이와 결제, 원본 효과음 식별, 내부 지표 검증은 하지 못했다.

## 기록을 따라가는 방법

- `B0923`은 [영상 B의 923초](https://www.youtube.com/watch?v=ToEXiYLrpis&t=923s)다. [장면 기록](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/one-armed-drivers/explorer.html#timeline/B0923)에서 타이어를 사려는 순간의 잔액과 가격을 비교할 수 있다. 장면에 연결된 `TX08`은 지갑의 전후 값, `WS11`은 정비소에서 본 선택지다.
- [타임라인](data/timeline.csv)의 초 단위 시각은 영상 시작 기준이다. [30초 간격 표본](data/samples.csv)은 타임라인의 일부다. [현금 변화](data/ledger.csv)의 `TX11`에는 `TX09`와 `TX10`이 포함된다. 표 사이에 같은 장면이 있으므로 전체 행 수를 관측 건수로 해석하지 않는다.
- [정산](data/finishes.csv)은 화면에서 마지막으로 읽힌 수량을 쓴다. 글자색과 수량의 관계는 여덟 사례에 한정된다. [배지](data/badges.csv)의 분모는 Alpha Release의 누적 수여 건수다.
- 행마다 ID, 검증 상태, 출처와 본문 위치를 담았다. 공란에는 해당되지 않는 값, 읽지 못한 값과 미기록 값이 포함된다. 날짜와 동시 접속자는 UTC 기준이며 정식 출시일과 촬영 서버의 버전은 확인하지 못했다.

## 업데이트와 검증

저장소 루트에서 실행한다. [검사 명령](../../pages/check.py)을 처음 실행하면 필요한 패키지가 `.venv`에 설치된다. Windows에서는 `.venv/bin/python` 대신 `.venv\Scripts\python`을 쓴다.

```sh
.venv/bin/python reports/one-armed-drivers/render.py
python3 pages/check.py
```

`report.md`, `data/*.csv`, `images/`가 원자료다. `render.py`의 `article()`은 본문에 그래프와 계산기를 더하고, 사이트 빌더가 이를 공통 보고서 화면에 넣는다. 탐색기는 저장소의 `explorer.html`을 그대로 게시하므로 원자료가 바뀌면 `render.py`로 다시 만들어 함께 커밋한다. `assets/widgets.*`는 보고서의 전용 기능, 나머지는 탐색기가 쓴다.

`verify.py`는 원고와 결과물의 일치, ID와 링크, 39개 이미지, 재생 시각, 손 위치 분류, 거래·정산과 동시 접속 통계를 검사한다. 표본 범위를 바꿀 때는 해당 검사의 기준값과 본문도 함께 갱신한다. 외부 사이트의 현재 값이나 실제 동작은 이 검사로 확인할 수 없다.
