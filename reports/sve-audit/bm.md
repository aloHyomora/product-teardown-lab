# +1 Speed Vehicle Evolve의 구매 선택과 성장 비용

게임 안에서 결제를 진행하지 않았다. BM·밸런스 담당이 2026년 12월 30일 17:19:09 KST에 비로그인 목록 두 개를 독립 조회하고 17:19:39경 아이콘을 대조했다. 영상의 가격·동작·잔액은 [선행 CSV](../speed-vehicle-evolve-20261230/timeline.csv) 전사를 대상으로 검산했다. 이 문서의 영상 링크는 재판독할 위치다. 본문에서 PM이 별도로 검증한 장면과 구분한다.

> **핵심 인사이트 · 결론**
>
> 스타터팩의 2,500 Speed는 초반 레벨 조건을 여러 개 넘길 수 있다. 30승은 통과 자전거를 연달아 사기에 부족하다. 다음 선택이 얼마나 빨라지는지는 부족한 쪽이 레벨인지 승리인지에 달렸다.

## 1. 몇 개가 팔리고 어떤 목표가 겹치는가

[공식 자료] [패스 목록](https://apis.roblox.com/game-passes/v1/universes/10313492194/game-passes?passView=Full&pageSize=100)과 [개발자 상품 목록](https://apis.roblox.com/developer-products/v2/universes/10313492194/developerproducts?limit=100)의 후속 페이지 토큰이 각각 빈 문자열과 null이었다. 패스 17개 전부 판매 표시, 개발자 상품 63개 중 62개 판매 표시다. 나머지 NOTHING YET은 가격이 비어 있고 비판매다. [원본 패스](raw/bm-passes.json) · [원본 상품](raw/bm-products.json)

[계산] 이전 [80개 원장](../speed-vehicle-evolve-20261230/catalog.csv)의 유형과 ID를 키로 연결했다. 패스는 id, 개발자 상품은 DeveloperProductId를 썼다. 공통 ProductId는 [신규 대조표](bm-audit.csv)에 별도 보존했다. 80행 모두 유형·ID·표시명·가격·판매 여부·생성·수정 시각이 일치했다. 신규·이탈·변경 각 0건. 짧은 간격의 두 표본으로 장기간의 가격 안정성은 알 수 없다.

| 구분 | 수 | 해석 |
|---|---:|---|
| 공개 등록 | 80 | 비판매 1건 포함 |
| 판매 표시 | 79 | 실제 노출·결제 가능 경로·판매량 미확인 |
| 원문명 고유 수 | 73 | ×4·8·16·32·64·128 패스와 상품 이름이 각각 동일 |
| 공백 제거 후 소문자명 | 71 | Starter Pack과 StarterPack, x2와 X2도 합쳐짐 |
| 구매 목적 기준 분석 분류 | 14 | 타인 방해는 묶고, Speed 일괄 지급과 배율은 분리. 실제 효과 종류 수는 미확인 |

[공식 자료] 모든 행의 공개 설명란은 비었다. 상품 이름이 같아도 권리가 같다는 보장은 없다. 플랫폼상 [패스](https://create.roblox.com/docs/production/monetization/passes)는 한 번 구매하는 권리이고 [개발자 상품](https://create.roblox.com/docs/production/monetization/developer-products)은 재구매 가능한 형식이다. 이 게임이 특정 버튼을 다시 열어 주는지, 승수·트레일을 계속 유지하는지, 중복 구매분을 누적하는지는 확인할 수 없었다.

## 2. 플레이어가 막힌 시점과 구매 선택

가격 단위는 Robux다. P는 패스, D는 개발자 상품이다. 가격과 이름의 기준은 위 공개 원문이다. 각 행의 위치와 효과는 표시 단서 또는 분석 가설이며, 각 상품의 전체 이름·ID·가격·시각·표시 URL은 [80행 대조표](bm-audit.csv)에 실었다.

| 목적·판매 수 | 상품·가격 | 노출 단서와 무료 대안 | 대기를 줄이는 방식과 확인 한계 |
|---|---|---|---|
| 묶음 보상 2 | Starter Pack P 9, StarterPack D 9 | [F 00:53](https://www.youtube.com/watch?v=Qgw88xP7F6E&t=53s) 초반 상품 창. 무료는 주행과 귀환 | 30승·2.5K 표시. 어떤 ID를 언제 호출하는지, 자동 노출 여부 불명 |
| Speed 배율 14 | ×2·4·8·16·32·64·128 순으로 P 3·9·19·29·39·59·119 / D 4·9·19·29·39·69·129 | [F 03:32](https://www.youtube.com/watch?v=Qgw88xP7F6E&t=212s) ×4 후보. 무료는 일일 보상·훈련·진화 | 획득량 배율이라면 레벨 대기 단축. 이동 속도 자체와 중첩 규칙 불명 |
| Speed 묶음 3 | Speed #1~3 D 29·89·299 | 직접 노출 불명. 무료는 이동·훈련 | 일괄 지급 가설. +2500 패드와 번호 매핑 불명 |
| 승리 배율 1 | Double Wins P 129 | [F 01:13](https://www.youtube.com/watch?v=Qgw88xP7F6E&t=73s) 두 배 패드. 무료는 추가 귀환 | [공식 아이콘](https://tr.rbxcdn.com/180DAY-ba720af89ed6c304403975dfa93e0158/150/150/Image/Png/noFilter)도 2x Wins. 묶음·선물 적용 불명 |
| 진화 건너뛰기 23 | Skip Evolve (1)~(23) D 9~799 | [F 00:41](https://www.youtube.com/watch?v=Qgw88xP7F6E&t=41s) 진화 창 후보. 무료는 레벨과 승리 달성 | 단계별 가격. 우회 조건과 번호별 탈것 불명 |
| 환생 건너뛰기 1 | Skip Rebirth D 59 | [S 08:58](https://www.youtube.com/watch?v=kdRPVdXnFzQ&t=538s) 환생 창 후보. 무료는 재훈련 | 레벨 보존 문구 전사. 적용 대상과 상한 변경 불명 |
| 복구 2 | Revive D 9, Infinite Revives P 149 | [S 10:20](https://www.youtube.com/watch?v=kdRPVdXnFzQ&t=620s) 허브 복귀 시 9. 무료는 재출발 | 단건과 무한권의 복귀 지점·실패 유형·중복 여부 불명 |
| 훈련대 4 | Golden·Diamond·Shadow·ADMIN Treadmill P 39·179·499·749 | [R 05:47](https://www.youtube.com/watch?v=vAyAYE_-cio&t=347s) 기본·환생 훈련대. 유료 매핑 미확인 | [선행 아이템 표](../speed-vehicle-evolve-20261230/items.csv)에 Golden ×5·Diamond ×15. 실제 획득 주기와 곱산 미확인 |
| 궤적 8 | Golden·Toxic·Blizzard·Angel·Demon·Poision·Reaper D 9·19·49·99·199·299·399, Rainbow P 699 | [S 08:13](https://www.youtube.com/watch?v=kdRPVdXnFzQ&t=493s) Trails. Golden은 50승으로도 제시 | Golden ×1.5·Rainbow ×25 전사. 당시 Rainbow 499와 공개값 699 차이 원인 불명. Poision은 등록 철자 |
| 구간 이동 11 | Teleport Stage 3~13 D 3·9·18·27·36·45·54·72·81·90·99 | [R 05:57](https://www.youtube.com/watch?v=vAyAYE_-cio&t=357s) 메뉴 3~8. 무료는 직접 통과 | 앞 구간 통과 시간 절약 가능. 9~13 노출·승리 차감·반복 권리 불명 |
| 특수 탈것 1 | HYPERCAR P 360 | [푸른 차체 아이콘](https://tr.rbxcdn.com/180DAY-5d7f5282e7dacc02a9cd83821d784261/150/150/Image/Png/noFilter). 일반 진화로 같은 차 획득 여부 불명 | 외형 차별화 후보. Car와 동일성·성능·최종 진화 여부 불명 |
| VIP 패드 1 | VIP PAD P 299 | [R 01:55](https://www.youtube.com/watch?v=vAyAYE_-cio&t=115s) 유료 패드 후보. 무료는 승리 조건 패드 | 299만으로 Speed #3과 구분 불가. 효율·접근 범위 불명 |
| 월드 접근 1 | World 2 D 499 | 직접 노출·무료 진입 경로 미확인 | 등록만으로 월드 운영·입장 조건 추론 불가 |
| 타인 방해 7 | Jumpscare All·Player D 19·7, Freeze All·Player 29·9, Kill All·Player 39·19, Fling Player 12 | 실제 발동·무료 대안 미확인 | 명칭상 타인 개입. 실패 직후 상대방의 재시도율이 낮아지는지 따로 살필 필요 |

## 3. 수치로 다시 본 구매 가치

**[계산] 스타터팩은 속도와 승리에 서로 다르게 작용한다.** [F 00:53](https://www.youtube.com/watch?v=Qgw88xP7F6E&t=53s)의 Speed 311.7에 2,500만 더하면 2,811.7이다. [재구성한 RF 레벨표](game-levels.csv)의 Lv16 시작 약 2,584와 Lv17 시작 약 3,211 사이여서 [F 01:13](https://www.youtube.com/watch?v=Qgw88xP7F6E&t=73s)의 Lv16과 맞는다. 반면 [F 01:03](https://www.youtube.com/watch?v=Qgw88xP7F6E&t=63s)의 2.9K와 Lv9·160/160 동시 표시는 지연·편집 가능성이 있어 레벨 공식 검증에 쓰기 곤란하다. 0→31승은 +30만으로 설명되지 않는다. 1승의 별도 순증이 필요하다. 31승에서 통 10승을 빼면 21승이다. 레벨이 충분해도 자전거 25승까지 4승이 더 필요하다. [F 01:33](https://www.youtube.com/watch?v=Qgw88xP7F6E&t=93s) · [F 01:46](https://www.youtube.com/watch?v=Qgw88xP7F6E&t=106s)

**[계산] 배율 두 배가 귀환 횟수를 얼마나 줄이는가.** 같은 패드만 이용하고 중간에 지출하지 않으면 필요한 귀환 수는 부족분을 회당 보상으로 나누고 올림한 값이다. [R 03:51](https://www.youtube.com/watch?v=vAyAYE_-cio&t=231s)의 9/25승과 [R 07:10](https://www.youtube.com/watch?v=vAyAYE_-cio&t=430s)의 19승을 출발 상태로 비교했다. 아래는 +10 패드에 Double Wins가 온전히 적용된다고 가정한 예시다. 실제 보상이나 시간 측정은 아니다.

| 목표 | 부족분 | +10 귀환 | +20 귀환 가정 | 달라지는 행동 |
|---|---:|---:|---:|---|
| 9승에서 자전거 25승 | 16 | 2회 | 1회 | 다음 주행 1회 생략 가능 |
| 19승에서 자전거 25승 | 6 | 1회 | 1회 | 둘 다 즉시 귀환 가능. 구매 후 잔액만 4와 14로 다름 |
| 0승에서 보드 50승 | 50 | 5회 | 3회 | 같은 패드라면 2회 감소. 3회째 10승 잔액 |

**[계산] 50승을 쓸 때 속도 표시가 같은 단위인지부터 본다.** 자전거 ×1.5에서 보드 ×2로 갈 때 상대 배율은 1.333이다. Golden ×1.5가 기존 자전거와 곱해지면 합성 ×2.25다. 남은 성장량이 일정하고 획득 주기가 같을 때 기존 대비 소요량은 각각 75%와 66.7%다. [S 08:03](https://www.youtube.com/watch?v=kdRPVdXnFzQ&t=483s)과 [S 08:23](https://www.youtube.com/watch?v=kdRPVdXnFzQ&t=503s)의 팝업 비는 70.9÷47.3 ≈ 1.499다. S의 다른 탈것 사례이므로 F의 자전거에 그대로 곱해진다는 보장은 없다. 보드는 그다음 진화로 가는 단계라는 별도의 가치가 있다. [F 04:43](https://www.youtube.com/watch?v=Qgw88xP7F6E&t=283s)

**[계산] 실패 비용과 지름길 가격은 겹친다.** 9씩 16회면 144, 17회면 153으로 149를 넘는다. 두 복구 수단의 효력이 같아야 성립한다. Stage 3 이동 3은 단건 복구보다 싸고 Stage 4는 같으며 Stage 5부터 더 비싸다. 두 상품이 같은 위치에서 다시 시작하도록 해 주는지 확인해야 경제적 대체 관계를 판단할 수 있다.

**[계산] 가격표가 긴 이유.** 진화 23개와 구간 이동 11개가 판매 표시의 34/79, 약 43.0%다. Skip Evolve 1~12의 합 1,778과 13~23의 합 6,979는 전체 8,757과 일치한다. 중앙값 419다. 후반 11개가 가격 합계의 약 79.7%를 차지한다. 이는 번호에 따른 가격 경사다. 매출 분포·필수 구매액·실제 진화 단계 수는 측정하지 못했다.

## Reference

- [공식 상품 아이콘 API 응답](raw/bm-icons.json) · [43개 자산 판독 시트](raw/bm-sve.png). 이 시트는 공식 아이콘을 원 크기로 모으고 자산 ID별 대표 상품명 하나를 붙였다. 게임 화면과 구분한다. 43개 고유 아이콘 ID 모두 응답 완료, 고유 URL은 11개였다. Skip Evolve의 23개 자산은 [동일한 이중 화살표](https://tr.rbxcdn.com/180DAY-383d71e9d336c7fde8beed594b84c01e/150/150/Image/Png/noFilter)를 반환해 탈것 이름을 복원할 수 없었다. 11개 Teleport 아이콘도 동일한 포털이었다.
- [잔액·조건 대조](bm-checks.csv) · [판매 원장 대조](bm-audit.csv). 기존 URL의 상품 API를 다시 조회했다. 아이콘은 상품의 IconImageAssetId와 패스의 displayIconImageAssetId를 합쳐 [공식 썸네일 API 예시](https://thumbnails.roblox.com/v1/assets?assetIds=128989978258148&size=150x150&format=Png&isCircular=false)와 같은 형식으로 조회했다.
- 구매 전환·매출·실지급·결제 화면·권리 중첩·재접속 후 유지 범위는 검증하지 않았다. 가격은 비로그인 응답 기준이며 플레이어별 구매 가격을 보장하지 않는다.
