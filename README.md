# product-teardown-lab

**[웹 보고서와 데이터 탐색기 열기 ↗](https://xreal-mafia-tbd.github.io/product-teardown-lab/)**

로그인이나 설치 없이 브라우저에서 보고서를 읽고 표를 검색할 수 있습니다.

새 역기획은 `reports/<게임명>/report.md` 또는 `report.html`을 `main`에 올리면 웹 목록과 데이터 탐색기에 자동으로 반영됩니다. [등록 방법](pages/README.md) · [자동 배포 상태](https://github.com/XREAL-Mafia-TBD/product-teardown-lab/actions/workflows/pages.yml)

| 게임 | 웹 보고서 | 데이터 탐색기 |
|---|---|---|
| Road to Area 51 | [종합 보고서](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/road-to-area-51/report.html) · [핵심 질문 20개](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/road-to-area-51/report.html#cjudge) | [자료 검색](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/road-to-area-51/explorer.html) · [시스템 평가](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/road-to-area-51/explorer.html#bench) |
| +1 Speed Vehicle Evolve | [경영진용](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/sve-audit/report.html) · [탈것 13종](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/sve-audit/vehicles.html) | [자료 검색](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/sve-audit/explorer.html) · [레벨별 비용](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/sve-audit/explorer.html#levels) |
| Snipe For Animals | [웹 보고서](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/snipe-for-animals/report.html) · [A1 후속 검증](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/snipe-for-animals/report.html#a1-후속-검증) · [A2 역할별 검증 통합](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/snipe-for-animals/report.html#a2-역할별-검증-통합) | [표·본문·출처](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/snipe-for-animals/explorer.html#all) |
| +1 Speed Keyboard Escape | [경영진용](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/speed-keyboard-escape/report.html) · [첫 60초](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/speed-keyboard-escape/report.html#sequence) · [성장 계산기](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/speed-keyboard-escape/report.html#growth) | [자료 검색](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/speed-keyboard-escape/explorer.html) · [동접 검산](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/speed-keyboard-escape/explorer.html#refresh_hours) · [원자료와 검증 방법](reports/speed-keyboard-escape/) |

## +1 Speed Vehicle Evolve · Roblox 역기획

**[보고서 읽기](reports/pm-5e6201ea-8bd2-44b1-97a7-107a1b2896da.md)** · [조사 자료](reports/sve-audit/) · [선행 조사 검증](reports/sve-audit/prior-review.csv) · [QA 기록](reports/sve-audit/QA.md)

**더 멀리 달릴 수 있는데 언제 돌아오는 게 좋을까?** 첫 귀환대에서 1승을 받아 바로 진화한 플레이어와 10승까지 달려 진화 후 9승을 남긴 플레이어의 선택을 비교했다. 공개 영상 4편의 362개 시점과 Roblox 공개 자료를 대조했다. 직접 접속하거나 결제하지 않았다.

[진화 경로](reports/images/sve-tree.png) · [레벨별 성장 비용](reports/sve-audit/levels.csv) · [초기화와 보존](reports/sve-audit/reset.csv) · [판매 상품 80개](reports/sve-audit/bm-audit.csv) · [비교 게임 14종](reports/sve-audit/market-peers.csv)

오프라인에서 사진과 도식을 함께 보려면 저장소를 내려받아 압축을 풀고 `reports/sve-audit/report.html`을 연다.

## Road to Area 51 · Roblox 역기획

**[보고서 읽기](reports/road-to-area-51/report.md)** · [최종 질문 20개](reports/road-to-area-51/report.md#최종-핵심-질문-20) · [PDF 125쪽](reports/road-to-area-51/output/pdf/Road-to-Area-51.pdf) · [자료 안내](reports/road-to-area-51/) · [CSV 45개](reports/road-to-area-51/data/)

**언제 트럭을 세우고, 누구와 무엇을 태울까?** 길에서 구한 동료가 다음 위기에서 플레이어를 살린다. 2인 플레이 영상에서 [11분 15초에 탑승한 Earl](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=675s)이 [31분 15초에 플레이어를 소생시킨다](https://www.youtube.com/watch?v=N8t2__5-Cjw&t=1875s).

| 먼저 볼 내용 | PDF | 연결 자료 |
|---|---:|---|
| 첫 출발과 실패, 다섯 결말 | 11~18쪽 | [첫 플레이 기록](reports/road-to-area-51/data/ftue_milestones.csv) · [진행 흐름도](reports/road-to-area-51/figures/progression.svg) |
| 솔로·협동의 행동 차이와 보급 간격 | 19~33쪽 | [행동 비중](reports/road-to-area-51/data/time_shares.csv) · [마을 간격 그래프](reports/road-to-area-51/figures/town-gaps.svg) |
| 35개 시스템의 개발 우선순위 | 104~115쪽 | [평가와 근거](reports/road-to-area-51/data/systems.csv) · [검증 실험 16개](reports/road-to-area-51/data/experiments.csv) |

2026년 12월 30일에 일반 2판과 북극 1판을 직접 플레이했다. 세 판 모두 초반에 실패해 후반과 결말은 [다른 플레이어들의 성공 기록](reports/road-to-area-51/data/run_results.csv)으로 확인했다.

### 온라인과 오프라인에서 열기

[웹 보고서](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/road-to-area-51/report.html)에서 그림을 확대하고 [탐색기](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/road-to-area-51/explorer.html)에서 검색과 점수 조정을 할 수 있습니다. 오프라인에서는 [저장소 ZIP](https://github.com/XREAL-Mafia-TBD/product-teardown-lab/archive/refs/heads/main.zip)을 풀고 `reports/road-to-area-51/report.html`을 엽니다.

## Snipe For Animals · Roblox 역기획

첫 포획에서 우리 배치, 반복 수입과 훈련을 거쳐 다음 구역에 진입하는 과정을 분석했습니다. 2026년 12월에 따로 냈던 네 편을 [보고서 한 편](reports/snipe-for-animals/report.md)으로 합쳤습니다. 표와 본문 문단, 인용 출처를 [데이터 탐색기](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/snipe-for-animals/explorer.html#all)에서 함께 검색할 수 있습니다.

[경영진용 원문](reports/pm-488a3438-371b-49b7-b879-c03ab6a580f9.md) · [후속 검증 통합 원문](reports/pm-759fe574-1e48-4009-a5f0-6dfb64f2850d.md) · [후속 검증 원문](reports/pm-938ead75-5841-48d2-a7fb-eea830bb09a1.md) · [최종본 원문](reports/pm-59922590-2372-42f0-86bb-4c093bcc89db.md)

---

[웹 배포본 생성과 갱신 방법](pages/README.md)
