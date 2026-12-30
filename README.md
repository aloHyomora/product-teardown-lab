# product-teardown-lab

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

### 다른 PC에서 열기

GitHub에서 바로 읽으려면 [Markdown 본문](reports/road-to-area-51/report.md)을 연다. 검색과 그래프 확대, 시스템 점수 조정을 사용하려면 [저장소 ZIP](https://github.com/aloHyomora/product-teardown-lab/archive/refs/heads/main.zip)을 내려받아 압축을 푼 뒤 `reports/road-to-area-51/report.html`을 브라우저에서 연다. 같은 폴더의 `explorer.html`에서 자료를 검색할 수 있다.
