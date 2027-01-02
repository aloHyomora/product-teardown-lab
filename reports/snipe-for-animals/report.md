# Snipe For Animals

가까운 동물 한 마리가 우리에서 돈을 벌면, 사거리를 늘려 아까 놓친 표적을 다시 노린다.

> **핵심 인사이트 · 첫 버전에서는 동물 한 마리를 잡아 수입을 만들고, 그 수입과 훈련으로 다음 지역의 동물까지 잡는 경험을 완성한다.**

| 결정 | 먼저 확인할 것 |
| --- | --- |
| **먼저 만들 것 · 첫 포획부터 다음 지역 첫 포획까지** | 결과 화면을 본 유저가 스스로 우리를 찾아 동물을 배치하고, 잔액이 오르는 이유를 이해하는지 본다. |
| **비교 실험할 것 · 남은 훈련량과 짧은 이벤트** | 다음 지역까지 얼마나 남았는지 알려주면 목표를 끝까지 따라가는지 본다. 기본 흐름이 자리 잡으면, 사냥터에 잠시 다른 표적이 나타나는 이벤트부터 시험한다. |
| **보류할 것 · 순위 보상과 자동 구매 제안** | 순위표를 본 초보자가 다시 훈련하는지, 비교에 부담을 느껴 나가는지부터 확인한다. 결제 안내는 유저가 실제로 어디에서 막히는지 파악한 뒤 결정한다. |

![Snipe For Animals 공식 대표 이미지](https://tr.rbxcdn.com/180DAY-95a28b2e8a156dd1a566bd848e98cb54/500/280/Image/Jpeg/noFilter)

*《Snipe For Animals》 공식 대표 이미지.* [Roblox 공식 페이지](https://www.roblox.com/games/134649509355224/Snipe-For-Animals)

Marde Studios · Place 134649509355224 · Universe 10776692342 · 조사일 2026년 12월 14일.

**추가 분석에서 더해진 판단**

- [A1. 후속 검증](#a1-후속-검증) · 첫 포획을 첫 수입으로 잇는 배치 안내부터 만든다. 사거리 목표와 순위 노출은 비교한 뒤 결정한다.
- [A2. 역할별 검증 통합](#a2-역할별-검증-통합) · 유저가 자기 우리를 찾아 동물을 놓고, 그 동물이 돈을 번다는 것까지 이해하게 만든다.
- [A3. 유저 연령대와 커뮤니티 운영](#a3-유저-연령대와-커뮤니티-운영) · 접속 중단 때 아는 것과 모르는 것을 나눠 알린 공지를 기본 틀로 삼는다. 코드에는 만료 시각을 붙인다.
- [A4. 동접 추이와 접속 중단, 숏폼 확산](#a4-동접-추이와-접속-중단-숏폼-확산) · 행사로 모인 사람이 두 시간 뒤에도 남을 목표를 만든다. 희귀한 결과는 몇 단계로 키워 가며 공개한다.

## 1. 게임 개요와 시장 성과

### 공개 페이지와 시장 자료

Marde Studios의 공개 게임이다. 기능 설명은 [Roblox 공식 페이지](https://www.roblox.com/games/134649509355224/Snipe-For-Animals)에서 확인했다. 출시 초기의 일별 방문은 [Drag a Zombie Home 보고서의 급성장 비교](../drag-a-zombie-home/report.html#a1-snipe-for-animals와-비교한-12월-말-급성장)에 있다.

[확인] 2027년 1월 2일 16시 12분(한국 시각)의 [동시 접속](https://games.roblox.com/v1/games?universeIds=10776692342)은 **79,331명**, 누적 방문은 **380,295,115회**다. [평가](https://games.roblox.com/v1/games/votes?universeIds=10776692342)는 좋아요 301,131개, 싫어요 15,305개로 긍정이 95.2%다.

[관찰] 주 평균 동접은 12월 12~18일 197,390명에서 12월 26일~1월 1일 108,502명으로 줄었다. 관측 기간 최고는 12월 12일의 1,165,050명이다. [일별 기록](explorer.html#file-player-trend)

**이어서 볼 추가 분석** · [A4. 동접 추이와 접속 중단, 숏폼 확산](#a4-동접-추이와-접속-중단-숏폼-확산)

## 2. 핵심 재미와 반복 루프

### 유저가 한 번 더 사냥하는 이유

처음에는 가까운 동물 한 마리를 잡는다. 다음 할 일은 잡은 동물을 자기 우리에 넣는 것이다. 우리에 넣은 동물이 돈을 벌기 시작하면, 다음 사냥에는 새 동물을 모으는 재미와 우리 수입을 늘리는 이유가 함께 생긴다. 당장 닿지 않는 표적을 발견하면 더미에서 사거리를 늘리고, 같은 절벽에 돌아와 아까 놓쳤던 표적을 다시 노린다. [공식 게임 설명](https://www.roblox.com/games/134649509355224/Snipe-For-Animals) · [초반 플레이 기록](https://playsurge.gg/breakdowns/snipe-for-animals#first-60-seconds)

> **핵심 인사이트 · 보상을 받은 자리에서 다음에 할 일이 보여야 첫 사냥이 두 번째 사냥으로 이어진다.**

![녹색 사격로를 따라 이동하는 아바타](../images/snipe-shooting-lane.webp)

*초록색 길을 따라가면 사격 위치에 닿는다.* [초반 가이드](https://allthings.how/snipe-for-animals-starter-guide-savanna-to-desert/)

*공용 사격 위치로 이어지는 경로 사례다. 신규 계정의 첫 화면과 구역 경계는 별도 확인이 필요하다.* [AllThings.How 초반 가이드](https://allthings.how/snipe-for-animals-starter-guide-savanna-to-desert/#how-to-snipe-animals-in-the-shooting-lane)

![조준경에 표적 희귀도와 최대 사거리가 표시된 화면](../images/snipe-scope-range.webp)

*조준경 안에서 표적의 희귀도와 사거리 한계를 함께 읽을 수 있다.* [화면 출처](https://allthings.how/snipe-for-animals-guide-how-luck-rolls-and-range-training-work/)

![포획 도중 주사위와 행운 배율이 보이는 화면](https://static.allthings.how/wp-content/uploads/2026/12/snipe-for-animals-8374667625-5.webp)

![확률 표기와 함께 빛나는 알](https://static.allthings.how/wp-content/uploads/2026/11/snipe-for-animals-starter-guide-7341993570-4.webp)

*명중하면 주사위와 알 연출을 거쳐 결과가 공개된다. 두 사진은 서로 다른 포획 장면이다.* [주사위 화면](https://allthings.how/snipe-for-animals-guide-how-luck-rolls-and-range-training-work/) · [알 화면](https://allthings.how/snipe-for-animals-starter-guide-savanna-to-desert/) · [첫 포획 영상 후보 00:26](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=26s)

*주사위와 Luck 표시는 결과가 공개되기 전 한 단계다. 정지 화면으로 연출 길이와 음향까지 판정할 수는 없다.* [AllThings.How 게재 화면 · Marde Studios](https://allthings.how/snipe-for-animals-guide-how-luck-rolls-and-range-training-work/)

*주사위 뒤 확인할 알 공개 화면의 사례다. 현재 확률이나 조작 복귀 시각은 이 화면으로 판정할 수 없다.* [AllThings.How 초반 가이드](https://allthings.how/snipe-for-animals-starter-guide-savanna-to-desert/#how-to-snipe-animals-in-the-shooting-lane)

![우리에 놓인 동물과 개체별 초당 수입 표시](https://static.allthings.how/wp-content/uploads/2026/12/snipe-for-animals-8374667625-21.webp)

*동물 위에 적힌 숫자는 초당 수입이다. 첫 배치 뒤 잔액이 언제 오르는지는 따로 확인해야 한다.* [우리 화면 출처](https://allthings.how/snipe-for-animals-guide-how-luck-rolls-and-range-training-work/#plot-pet-capacity-equip-best-and-selling-animals)

*동물 모델과 개체별 수입이 같은 화면에 보인다. 초반 첫 배치 직후의 잔액 증가는 별도 확인이 필요하다.* [AllThings.How 게재 화면 · Marde Studios](https://allthings.how/snipe-for-animals-guide-how-luck-rolls-and-range-training-work/)

실제 플레이에서 볼 것은 유저가 멈추거나 방향을 바꾸는 순간이다. 결과 화면을 오래 보는지, 바로 우리로 가는지, 사거리 경고를 본 뒤 훈련으로 돌아가는지를 기록한다. 희귀 포획이 서버에 알려질 때 다른 유저가 고개를 돌리거나 표적을 바꾸는지도 중요하다. 공개 자료에서 희귀 포획 배너의 사례는 찾았지만, 이를 본 일반 유저의 반응은 확보하지 못했다. [희귀 포획 알림 후보 05:07](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=307s) · [PlaySurge 장면 분석](https://playsurge.gg/breakdowns/snipe-for-animals#satisfying-moments)

**이어서 볼 추가 분석** · [A1. 후속 검증](#a1-후속-검증) · [A2. 역할별 검증 통합](#a2-역할별-검증-통합)

## 3. 첫 플레이

### 첫 접속부터 Forest까지

> **핵심 인사이트 · 진행을 판단할 때는 사거리 도달과 실제 첫 포획을 따로 기록한다.**

![조준경 안에 희귀도와 MAX RANGE가 함께 표시된 화면](https://static.allthings.how/wp-content/uploads/2026/12/snipe-for-animals-8374667625-11.webp)

*조준 중 표적 희귀도와 도달 경계를 함께 알려주는 사례다. Forest의 수치나 해금 방식을 이 장면에서 확정할 수 없다.* [AllThings.How 게재 화면 · Marde Studios](https://allthings.how/snipe-for-animals-guide-how-luck-rolls-and-range-training-work/)

| 영상 시각 | 플레이어 행동 → 화면 결과 | 해석 → 추가 확인 조건 |
|---|---|---|
| [00:12](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=12s) | 허브에 등장 → **[2차]** 첫 사냥 목표와 이웃 우리의 대형 동물이 보였다고 한다. 별도 가이드는 절벽 방향 노란 화살표를 보고한다. | **[추론]** 당장 갈 방향과 장기 보상이 첫 화면에 함께 놓인다. **[미확인]** 조작 가능 첫 프레임, 안내 등장 순서, 혼잡한 허브의 시야 가림. [MetaNew 튜토리얼](https://newgame.co.jp/metaverse/en/roblox/134649509355224/snipe-for-animals/guide/) |
| [00:26–00:39](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=26s) | 절벽에서 기본 총으로 Farm Chick을 조준·발사 → **[2차]** 탄환 카메라, 주사위 `Luck x2`, 알 성장, `Gold Chick`과 `6 Cash/s` 공개. | **[추론]** 결과 공개는 멀리 있던 표적을 우리에 들일 수입원으로 보여준다. **[미확인]** 명중과 인벤토리 등록 시점, 첫 포획 보정, 실제 잔액 증가. `6 Cash/s`는 해당 개체의 표시 생산율이다. [PlaySurge 첫 포획](https://playsurge.gg/breakdowns/snipe-for-animals#first-60-seconds) |
| [00:40](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=40s) | 결과를 확인하고 우리로 이동 → **[2차]** 배치 안내가 표시됐으며 가이드는 우리 원형 표식과 보유 목록 선택을 설명한다. | **[추론]** 목표 문구가 행동을, 바닥 표시가 위치를 알려준다. **[미확인]** 배치 확정 입력, 우리 내 모델 출현과 슬롯 점유. 두 항목을 확인해 배치 완료를 판정한다. [배치 가이드](https://snipeforanimals.org/how-to-play/) · [MetaNew 배치 조작](https://newgame.co.jp/metaverse/en/roblox/134649509355224/snipe-for-animals/guide/) |
| 시각 미확인 | 배치 후 대기 → **[관측]** 공식 설명은 우리에 둔 동물의 수입을 명시한다. **[미확인]** 첫 잔액 증가와 이후 주기. | 배치 직전·직후 잔액과 첫 두 증가를 기록해 반복 수입과 일회성 지급을 판별한다. [Roblox 공식 설명](https://www.roblox.com/games/134649509355224/Snipe-For-Animals) |
| [00:47–00:52](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=47s) | 더미를 사격 → **[2차]** 발당 `+1 Range`, 다음 지역 진행 표시, 훈련 이탈 버튼과 이후 총기 구매 목표가 보고됐다. | **[추론]** 같은 발사 입력이 사냥에서는 수집, 훈련에서는 거리 진척을 만든다. **[미확인]** 기본 더미 활성화 조건, 선행 배치 필요 여부, 실제 총기 카드 활성화 시점. [PlaySurge HUD·초반 기록](https://playsurge.gg/breakdowns/snipe-for-animals#screens) |
| [00:57](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=57s) | 같은 절벽으로 돌아가 Forest 방향을 조준 → **[2차]** Forest에 사거리가 닿았다는 보고. | **[추론]** 같은 사격 위치에서 도달 경계가 멀어지면 수치 성장을 공간에서 느낄 수 있다. **[미확인]** 지역 상태 변경, 특정 Forest 표적의 사거리 통과, 유효 명중, 첫 Forest 동물 등록. 네 사건을 따로 기록한다. [PlaySurge 진행표](https://playsurge.gg/breakdowns/snipe-for-animals#progression) |

**진행 판정.** 시작 장비는 팬 DB 기준 Sidekick, 첫 사냥 지역은 Farm이다. 이후 배치·첫 반복 수입·더미 훈련·Forest 첫 포획을 각각 퍼널 사건으로 잡는다. 총기 구매 안내나 구매 가능 토스트는 진행 신호로 기록한다. 기본 총만으로 Forest 첫 포획이 가능한지, 별도 해금 판정이나 총기 교체가 필요한지는 열린 질문이다. [DB Wiki 총기](https://snipeforanimalsdb.wiki/guns) · [DB Wiki 지역](https://snipeforanimalsdb.wiki/animals-and-zones) · [PlaySurge 화면 기록](https://playsurge.gg/breakdowns/snipe-for-animals#screens)

## 4. 화면·공간·연출

### 아트·공간과 연출

```text
이동   허브 → 공용 사격 절벽 → 내 우리 → 인접 더미 → 같은 절벽
조준   절벽 → 가까운 Farm → 더 깊은 Forest → Savanna 이후
```

- **공간과 가독성.** **[2차]** 절벽의 밝은 경계, 색으로 나뉜 협곡 구획, 인접한 우리와 더미, 우리 위로 솟는 대형 동물이 보고됐다. 원경에서는 구역 경계와 이동하는 표적, 중경에서는 절벽·울타리와 동물 실루엣, 근경에서는 바닥 원·용량 표지·증분 HUD가 각각 읽힐 수 있다 **[추론]**. `MAX RANGE`와 `Too Far!`는 구역 인지와 발사 성공 가능성을 연결하는 후보 단서다. 실제 방위·거리·출입문, Farm/Forest 팔레트, Gold 변이 재질, 시작 장비 세부 모델, 조명과 PC·터치 HUD 가림은 **[미확인]**이다. 선행 비주얼 자료의 링크·캡션을 활용했으며 원본 이미지 픽셀과 영상 프레임을 확인하지 못했다. [PlaySurge 맵](https://playsurge.gg/breakdowns/snipe-for-animals#map) · [All Things How 화면 캡션](https://allthings.how/snipe-for-animals-guide-how-luck-rolls-and-range-training-work/) · [MetaNew 거리 경고·조작](https://newgame.co.jp/metaverse/en/roblox/134649509355224/snipe-for-animals/guide/)
- **결과 공개와 조작 복귀.** **[2차]** 첫 포획은 탄환 시점·행운 주사위·알·결과 카드 순으로 보고됐다. 훈련은 타격마다 Range 증가를 보여준다. **[추론]** 포획은 결과 공개까지의 기대감을, 훈련은 다음 입력을 유도하는 진척감을 강조한다. 일반 반복 포획에서 카메라·이동·다음 발사가 각각 돌아오는 시점, 확인 버튼 대기, 실패 시 전환, 반동·섬광과 게임 고유 효과음은 **[미확인]**이다. 입력과 게임 출력 오디오를 함께 녹화하고 해설·음악·편집음은 별도 트랙으로 대조한다. [첫 포획 00:29](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=29s) · [훈련 00:47](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=47s) · [PlaySurge 루프](https://playsurge.gg/breakdowns/snipe-for-animals#core-loop)
- **중후반의 공개 범위.** **[2차]** 작은 보상으로 끝나는 공개 [02:23](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=143s), 희귀 포획 서버 배너 [05:07](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=307s), Ruby Emperor의 알 타격 [05:11](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=311s), 알 팽창·섬광·카메라 후퇴 [06:35](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=395s), 무지개 알 상승·낙하 [06:39](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=399s)가 보고됐다. **[추론]** 일부 희귀 결과는 사냥 당사자의 화면과 허브의 다른 플레이어까지 공개 범위를 넓힌다. 각 장면의 일반 사격·구매 알 출처와 동일 포획 내 연속성은 **[미확인]**이다. [PlaySurge 연출·다른 플레이어 기록](https://playsurge.gg/breakdowns/snipe-for-animals#satisfying-moments)

> **핵심 인사이트 · 포획 연출을 검토할 때는 보상 공개, 배치로 이어지는 안내, 조작 복귀를 각각 본다.**

[첫 포획 장면 후보 00:26](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=26s) · [희귀 결과 공개 후보 06:35](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=395s)

## 5. 성장과 경제

### 사거리와 더미, 우리 확장

유저가 더미를 바꾸고 싶은 순간은 다음 지역이 눈앞에 있는데 현재 사거리로는 닿지 않을 때다. 예를 들어 목표까지 사거리가 750 남았다고 하자. 한 발에 1씩 오르면 750발, 한 발에 5씩 오르면 150발이 필요하다. 더미 업그레이드를 살 돈을 기다릴지, 지금 장비로 바로 훈련할지 선택할 이유가 여기서 생긴다. 이 계산은 설명용이다. 실제 발사 간격과 구매 대기 시간까지 포함한 소요 시간은 따로 측정해야 한다. [더미별 훈련 수치](https://snipeforanimalsdb.wiki/dummies)

> **핵심 인사이트 · 더미는 같은 목표까지 필요한 반복을 줄인다. 좋은 총은 노릴 수 있는 결과를 바꾸고, 우리 확장은 그 결과를 수입으로 바꿀 자리를 늘린다.**

![훈련 중 Savanna까지의 사거리 진행도](https://static.allthings.how/wp-content/uploads/2026/11/snipe-for-animals-starter-guide-7341993570-2.webp)

*화면에 다음 지역 Savanna까지의 진행도가 보인다.* [훈련 화면 출처](https://allthings.how/snipe-for-animals-starter-guide-savanna-to-desert/#dummy-training-range-per-shot-and-upgrade-costs)

*현재 진척과 다음 목표의 요구량을 한 화면에 보여준다. Forest 임계값과 시작 더미의 증가량은 별개다.* [AllThings.How 초반 가이드](https://allthings.how/snipe-for-animals-starter-guide-savanna-to-desert/#dummy-training-range-per-shot-and-upgrade-costs)

### 우리 보강과 더미 투자

> **핵심 인사이트 · 우리 보강은 반복 수입을, 더미 투자는 다음 지역까지 필요한 반복 행동을 바꾼다.**

#### Cash가 바꾸는 세 가지

| 지출 | 보고된 사례 | 설계상 의미와 미확인 |
|---|---|---|
| 총기 | **[2차]** Sidekick 기본 지급. Bandit Six에는 Golden 주사위, Bushwhacker `1.5M Cash`에는 내장 스코프와 Golden 주사위 3개가 보고됐다. | **[추론]** 조준 편의와 결과의 질에 투자한다. 총기별 포획 기대수입과 특정 표적의 필수 장비 여부는 **[미확인]**이다. [DB Wiki 총기](https://snipeforanimalsdb.wiki/guns) |
| 더미 | **[2차]** Wood `+1`, Straw `1.5K / +2`, Stone `5K / +5`, Cactus `15K / +10`. 증분은 발당 Range다. | **[추론]** 더미 투자는 다음 지역까지의 반복 입력을 줄인다. 남은 Range가 750이고 배율이 없으면 Wood 750발, Stone 150발이라는 단순 계산이 성립한다. 구매 대기와 이동·발사 간격은 실측이 필요하다. [DB Wiki 더미](https://snipeforanimalsdb.wiki/dummies) |
| 우리 용량 | **[2차]** 기본 8칸, 첫 확장 `8→10 / 20K Cash`, 후속 `10→12 / 40M Cash` 보고. | **[추론]** 빈 슬롯에는 추가 포획이, 가득 찬 뒤에는 교체와 확장이 생산량을 높이는 선택지가 된다. `8/8`이 첫 확장의 활성 조건인지는 **[미확인]**이다. [MicoSoup 00:50](https://www.youtube.com/watch?v=kicP2V-zU-A&t=50s) · [PlaySurge 진행표](https://playsurge.gg/breakdowns/snipe-for-animals#progression) |

**중반 연결.** **[2차]** 팬 DB는 Savanna `750` → Jungle `3K` → Desert `15K` → Snow `50K` Range를 제시하고, Farm·Forest 도감 완성에 각각 Money·Range 보너스를 보고한다. `NEXT: SAVANNA`, `496 / 750` 표시도 가이드에 보고됐다. **[추론]** 이 구간에서는 더 좋은 개체를 배치해 더미 투자를 앞당기거나, 도감을 채워 수입·훈련을 보강하는 선택이 생긴다. 챌린지의 Ruby Gorilla `39K Cash/s`와 Gold Sea King `386M Cash/s`는 변이·크기·장비·유료 효과를 통제하지 않은 개체 사례다. 지역별 평균 수입 증가율은 미확인이다. [DB Wiki 지역·도감](https://snipeforanimalsdb.wiki/animals-and-zones) · [초반 가이드 Range 설명](https://snipeforanimals.org/how-to-play/) · [PlaySurge 개체 사례](https://playsurge.gg/breakdowns/snipe-for-animals#items)

## 6. 수익화

### 유료 상품이 필요해지는 순간

유료 상품이 필요한 순간은 유저가 같은 행동을 더 해야 하거나, 원하는 결과를 기다려야 할 때다. 사거리 팩은 훈련 일부를 건너뛰는 선택이고, 수입 배율은 장비나 우리 확장 비용을 모을 때까지의 대기를 줄이는 선택이다. 알이나 행운 상품은 원하는 동물을 얻는 과정에 개입한다. 실제 상점에 상품이 있다는 사실과, 게임이 사거리 부족이나 우리 만석 직후 결제를 권하는지는 별개다. 공개 자료에는 상점과 구매 안내 사례가 있지만, 자동 Robux 제안의 조건은 확인하지 못했다. [상품 목록](https://snipeforanimals.app/shop) · [공개 챌린지의 상점 기록](https://playsurge.gg/breakdowns/snipe-for-animals#screens)

![무기 진열대가 있는 총기 상점 카운터](https://static.allthings.how/wp-content/uploads/2026/11/snipe-for-animals-starter-guide-7341993570-8.webp)

*유저가 직접 찾아가는 총기 상점. 자동 결제 안내가 언제 뜨는지는 이 사진에서 알 수 없다.* [상점 화면 출처](https://allthings.how/snipe-for-animals-starter-guide-savanna-to-desert/#gun-shop-prices-and-which-guns-to-buy-first)

*월드 안에서 플레이어가 접근하는 상점의 사례다. 자동 Robux 결제 제안의 근거로 사용하지 않는다.* [AllThings.How 초반 가이드](https://allthings.how/snipe-for-animals-starter-guide-savanna-to-desert/#gun-shop-prices-and-which-guns-to-buy-first)

### 상품 목록과 실제 노출

[Cash 총기 상점 화면 후보 01:44](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=104s) · [Robux 상점 화면 후보 04:57](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=297s)

| 기록 단위 | 확인 범위 |
|---|---|
| **상품 존재** | **[2차]** 팬 상점은 영구 Money·Range 배율, Cash·Range 팩, 알·주사위·Lucky Snipe 등 소모품을 등재한다. 12월 10일의 24개는 상점 전체 집계이고 12월 12일 팬 DB의 4개는 게임패스 집계다. 공식 Store 탭은 공개 응답에서 상품 행과 계정별 최종가를 확인할 수 없었다. 팬 DB는 Christmas Premium·Plus 추가를 보고하며 숫자 가격은 제시하지 않는다. [공식 Roblox 페이지](https://www.roblox.com/games/134649509355224/Snipe-For-Animals) · [팬 상점](https://snipeforanimals.app/shop) · [패치·패스](https://snipeforanimalsdb.wiki/updates-and-passes) |
| **플레이어가 연 상점** | **[2차]** Cash 총기 상점 화면 [01:44](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=104s), Robux 상점과 선물 버튼 [04:57](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=297s)이 보고됐다. 가이드는 총기 카운터 접근 시 상점이 열린다고 설명한다. Robux 상점 직전 클릭·접근 등 선행 입력은 **[미확인]**이다. [PlaySurge 화면 기록](https://playsurge.gg/breakdowns/snipe-for-animals#screens) · [MetaNew 가이드](https://newgame.co.jp/metaverse/en/roblox/134649509355224/snipe-for-animals/guide/) |
| **자동 구매 제안** | **[2차]** 총기 구매 목표 [00:52](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=52s), 구매 가능 토스트 [01:09](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=69s), 훈련 HUD의 `x2` 버튼이 보고됐다. 사거리 미달·희귀 배너·슬롯 부족 직후 자동 Robux 결제 제안이 뜨는지 **[미확인]**이다. [PlaySurge HUD](https://playsurge.gg/breakdowns/snipe-for-animals#screens) |

**유료 개입의 위치.** **[추론]** 배율은 Cash 대기와 훈련 발수를 줄이고, 즉시 지급 팩은 해당 단계를 건너뛰며, 알·주사위·소모품은 수집 경로 또는 결과에 개입한다. **[2차]** 챌린지에서 Range 팩 반복 구매 후 `383K→4.58M`으로 증가한 한 사례가 보고됐다. 팩 지급 산식, 구매 횟수와 총비용, 대응하는 무구매 소요 시간, 일반화 가능한 확률·구매 전환율·매출은 **[미확인]**이다. 보이는 거리 밖 표적과 이웃의 희귀 동물이 상품 가치에 영향을 준다는 설명은 구매 동기 가설로 둔다. [팩 화면 05:25](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=325s) · [Range 증가 08:15](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=495s) · [PlaySurge 수익화 분석](https://playsurge.gg/breakdowns/snipe-for-animals#monetization-summary)

## 7. 유저 이해

### 반응 자료의 범위

희귀 포획 배너와 서버 1위 도전 영상은 확인했다. 이를 본 일반 유저의 반응은 본문 조사에서 확보하지 못했다.

[관찰] 숏폼에서는 행운 배수가 뜨고 알이 점점 커지며 희귀 동물이 공개되는 장면이 퍼졌다. 조회수가 가장 높은 ‘비밀 터널’ 네 편은 꾸민 이야기로 보여 실제 플레이에서 뺐다.

**이어서 볼 추가 분석** · [A3. 유저 연령대와 커뮤니티 운영](#a3-유저-연령대와-커뮤니티-운영) · [A4. 동접 추이와 접속 중단, 숏폼 확산](#a4-동접-추이와-접속-중단-숏폼-확산)

[미확인] 이 게임의 유저 연령 비율. Roblox는 게임별 나이 통계를 [제작자와 분석 권한이 있는 그룹 구성원에게만](https://create.roblox.com/docs/production/analytics/demographics) 보여 준다. 제작사가 화면을 공개해야 알 수 있다.

[미확인] 틱톡에서 퍼진 범위. 로그인 없이 연 태그 화면에서 영상 수와 조회수를 읽을 수 없었다. 앱에서 태그별 상위 영상을 기록하면 확인할 수 있다.

## 8. 소셜과 커뮤니티 운영

### 순위표가 만드는 새 목표

PlaySurge는 허브에서 가장 희귀한 포획과 돈을 비교하는 게시판을, 별도 플레이어 목록에서는 사거리와 수입을 기록했다. 이웃 우리에서 큰 동물을 보거나 순위에서 앞선 사람을 보면, 다음 목표가 단순히 지역을 여는 일에서 특정 동물을 잡거나 다른 사람을 따라잡는 일로 바뀔 수 있다. 실제로 서버 1위를 목표로 내세운 제작자 영상이 있다. 영상 제목은 경쟁이 콘텐츠가 된 사례다. 일반 유저도 같은 이유로 계속 플레이하는지는 실측이 필요하다. [허브 게시판 후보 00:42](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=42s) · [목록 후보 06:01](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=361s) · [서버 1위 도전 영상](https://www.youtube.com/watch?v=ZzTnGF_-0bk)

> **핵심 인사이트 · 순위표의 가치는 열람 수보다 그다음 행동에 있다. 순위표를 본 뒤 다시 훈련하는 유저와 그 자리에서 떠나는 유저를 함께 본다.**

비교할 때는 게시판이 우연히 시야에 들어온 경우와 직접 목록을 연 경우를 구분한다. 이후 30초 안에 훈련, 표적 변경, 이웃 우리 방문이 늘어나는지 본다. 다음 날 재접속도 따로 확인한다. 원작의 정렬 기준, 서버·친구·전체 중 집계 범위, 갱신·보상 규칙과 유료 성장분의 반영 여부는 아직 확인하지 못했다.

![서버 1위를 목표로 한 Snipe For Animals 영상 썸네일](https://i.ytimg.com/vi/ZzTnGF_-0bk/hqdefault.jpg)

*제작자가 서버 1위를 목표로 내건 영상. 게임 안 순위표 화면은 별도 확인이 필요하다.* [제작자 영상](https://www.youtube.com/watch?v=ZzTnGF_-0bk)

**이어서 볼 추가 분석** · [A1. 후속 검증](#a1-후속-검증) · [A2. 역할별 검증 통합](#a2-역할별-검증-통합) · [A3. 유저 연령대와 커뮤니티 운영](#a3-유저-연령대와-커뮤니티-운영) · [A4. 동접 추이와 접속 중단, 숏폼 확산](#a4-동접-추이와-접속-중단-숏폼-확산)

[미확인] Roblox가 게임을 내린 구체적인 이유. 그룹 공지 2건은 심사 때문이라고 밝히고 업데이트, 동물 소재, 저작권은 원인이 아니라고만 적었다. 제작사나 Roblox가 위반 항목을 공개해야 알 수 있다.

[미확인] Discord 코드 공지의 원문. 보상과 종료 시각은 중계 사이트의 요약으로 확인했다. 원문은 서버에 들어가야 볼 수 있다.

## 9. 라이브 운영

### 사냥에 변화를 주는 정기 이벤트

> **핵심 인사이트 · 눈보라는 사냥터에 새 표적을 내보내고, 크리스마스 아레나는 다른 플레이어와 모일 시간을 만든다. 두 이벤트에서 얻은 보상은 다시 동물 수집과 성장에 쓰인다.**

12월 14일 공개 자료를 기준으로, 눈보라와 크리스마스 아레나는 각각 30분 주기로 소개된다. 두 일정이 적용되는 기간에는 정각과 30분에 눈보라, 15분과 45분에 아레나가 돌아온다. 같은 서버에서 한 시간 연속으로 관찰한 결과는 아니다. **Gun Game의 타이머는 별도로 확인했으며, 여기에 아레나 시간을 적용하지 않았다.** [겨울 이벤트 시간표](https://snipeforanimalsroblox.wiki/christmas-update) · [크리스마스 이벤트 가이드](https://techwiser.com/snipe-for-animals-christmas-event-guide/)

#### 눈보라와 얼음 조각

팬 가이드 기준 매시 **:00·:30**, 약 5분. 화면의 눈보라 타이머가 끝나면 사냥터에서 서리나방(Frost Moth)을 노린다.

서리 조각(Frost Shards)을 모아 냉동 장치(Frost Machine)에서 보유 동물에 서리 변이를 시도한다. 성공하면 그 동물의 수입이 늘어난다. 동물 한 마리를 더 잡는 대신 이미 가진 동물의 가치를 높이는 기회다. [눈보라 가이드](https://allthings.how/snipe-for-animals-christmas-event-guide-frost-machine-and-xmas-part-2/) · [눈보라 영상 사례](https://www.youtube.com/watch?v=f9Caj-f4sjI)

![판매대 옆 서리 변이 장치](https://static.allthings.how/wp-content/uploads/2026/12/snipe-for-animals-explain-christmas-event-including-things-n-7462464320.webp)

*판매대 옆 냉동 장치에서 눈보라 때 모은 서리 조각을 쓴다.* [화면 출처](https://allthings.how/snipe-for-animals-christmas-event-guide-frost-machine-and-xmas-part-2/#how-to-freeze-animals-with-the-frost-machine)

#### 크리스마스 협동 아레나

매시 **:15·:45**, 입장문이 5분 동안 열린다고 복수 가이드가 설명한다. 입장하면 같은 서버의 유저들과 적 무리를 막는다. 5번째 라운드마다 호두까기 인형 보스가 나온다.

적을 처치해 지팡이 사탕(Candy Canes)을 모은다. 가이드에는 보스 처치 보너스 500개와 이벤트 무기, 도달 라운드 순위가 소개된다. 사탕은 한정 동물이 나오는 알이나 훈련·수입 부스트 등에 쓴다. 5분은 입장 시간이다. [아레나와 보상](https://progameguides.com/roblox/complete-snipe-for-animals-christmas-update-guide/) · [이벤트 보상과 순위](https://snipeforanimalsdb.wiki/christmas-update)

![크리스마스 협동 아레나 입장문](https://progameguides.com/wp-content/uploads/2026/12/image-showing-the-Arena-Portal-in-Snipe-for-Animals.jpg?resize=1200%2C675)

*포털이 열리면 협동 전투에 참여할 유저가 우리 구역의 입구로 모인다.* [화면 출처](https://progameguides.com/roblox/complete-snipe-for-animals-christmas-update-guide/#how-to-earn-candy-canes-in-snipe-for-animals)

#### Gun Game

12월 14일 가이드에서 별도의 시작 타이머와 다른 유저가 함께 있는 전투장 화면을 확인했다. 12월 12일 공개 영상 설명은 Gun Game과 호두까기 인형을 07:50 챕터에 함께 적었다.

**Gun Game 자체가 사탕을 지급하는지, 몇 분마다 열리는지, 순위나 승리로 보상이 달라지는지는 미확인.** 사탕 지급을 교차 확인한 곳은 협동 아레나다. 화면의 모드 이름과 시작·종료 때 사탕 잔액을 맞춰 봐야 한다. [Gun Game 화면](https://allthings.how/snipe-for-animals-christmas-event-guide-frost-machine-and-xmas-part-2/#christmas-event-timers-and-buttons-on-your-screen) · [영상 챕터 후보 07:50](https://www.youtube.com/watch?v=Xx8h7am9WK8&t=470s)

![Gun Game 전투장과 선택한 무기가 보이는 화면](https://static.allthings.how/wp-content/uploads/2026/12/snipe-for-animals-explain-christmas-event-including-things-n-7462464320-9.webp)

*Gun Game에서 다른 유저와 함께 있는 장면이다. 이 정지 화면에는 사탕 지급 결과가 없다.* [화면 출처](https://allthings.how/snipe-for-animals-christmas-event-guide-frost-machine-and-xmas-part-2/#christmas-event-timers-and-buttons-on-your-screen)

#### 크리스마스 패스와 함께 볼 활동

크리스마스 패스에는 시간별·일일 퀘스트가 있다. Lucky Snipe는 화면에 별도 배너가 보인다. 외부 가이드에는 썰매와 고블린 저격 챌린지도 등장한다.

패스 퀘스트는 경험치를 쌓아 보상을 받는 경로다. Lucky Snipe, 썰매, 고블린 챌린지의 정확한 주기와 보상은 추가 확인 대상으로 둔다. [패스 안내](https://techwiser.com/snipe-for-animals-christmas-event-guide/) · [Lucky Snipe 화면](https://allthings.how/snipe-for-animals-christmas-event-guide-frost-machine-and-xmas-part-2/) · [썰매·챌린지 소개](https://www.rosenberryrooms.com/complete-snipe-for-animals-christmas-update-guide/)

![크리스마스 패스의 지팡이 사탕 상점](https://progameguides.com/wp-content/uploads/2026/12/image-showing-the-Candy-Cane-Shop-in-Snipe-for-Animals.jpg?resize=1200%2C675)

*사탕으로 한정 동물이 나오는 알을 사거나, 훈련을 빠르게 해 주는 보상을 살 수 있다.* [화면 출처](https://progameguides.com/roblox/complete-snipe-for-animals-christmas-update-guide/#where-to-spend-candy-canes-in-snipe-for-animals)

**이어서 볼 추가 분석** · [A1. 후속 검증](#a1-후속-검증) · [A2. 역할별 검증 통합](#a2-역할별-검증-통합) · [A4. 동접 추이와 접속 중단, 숏폼 확산](#a4-동접-추이와-접속-중단-숏폼-확산)

## 10. 경쟁작과 포지션

### 같은 시각에 본 비슷한 게임

| 게임 | 손으로 하는 일 | 동접 | 누적 방문 | 긍정 평가 |
|---|---|---:|---:|---:|
| **Snipe For Animals** | 사거리를 훈련하고 먼 동물을 쏘아 우리에 둔다. | 81,309 | 3.80억 | 95.2% |
| [Steal An Egg](https://www.roblox.com/games/107778070777162) | 알을 훔쳐 부화시키고 달리기 속도를 키운다. | 680,748 | 145.64억 | 91.1% |
| [Drag a Zombie Home](https://www.roblox.com/games/110301899020581) | 좀비를 쓰러뜨려 집까지 끌고 온다. | 44,736 | 770만 | 87.2% |
| [Throw Food For Animals](https://www.roblox.com/games/120219252362013) | 먹이를 멀리 던져 동물을 부르고 던지는 힘을 키운다. | 8,564 | 6.82억 | 93.8% |
| [Snipe For Anime](https://www.roblox.com/games/119411665146303) | 같은 저격 방식으로 애니메이션 캐릭터를 모은다. | 7,072 | 544만 | 98.9% |

[확인] 2027년 1월 2일 16시 23분(한국 시각)에 [한 번에 조회한 값](https://games.roblox.com/v1/games?universeIds=10776692342,10563114921,10766972131,10780419410,10781594103)이다. 하는 일은 각 게임의 공식 설명을 줄였다. 출시일이 달라 누적 방문으로 인기를 비교할 수 없다.

[해석] Throw Food For Animals는 9월에 먼저 나왔고, 힘을 키워 더 먼 동물을 얻는 흐름도 닮았다. 다른 점은 얻는 순간이다. 이 게임은 조준경으로 직접 겨누고 결과를 크게 공개한다. Snipe For Anime은 그 방식을 그대로 가져왔지만 동접이 10분의 1에 못 미친다. 소재만 바꿔 따라가기보다 얻은 뒤의 행동을 다르게 만드는 편이 낫다. Drag a Zombie Home은 쓰러뜨린 적을 직접 끌고 오게 해 차이를 만들었다. [급성장 비교](../drag-a-zombie-home/report.html#a1-snipe-for-animals와-비교한-12월-말-급성장)

## 11. 제작 시사점

### 첫 프로토타입의 범위

> **핵심 인사이트 · 첫 프로토타입은 ‘포획 → 배치 → 첫 반복 수입 → 훈련 → 다음 구역 첫 포획’ 한 바퀴에 집중한다.**

| 결정 | 근거 | 검증 기준 |
| --- | --- | --- |
| 먼저 구현 | 결과 화면에서 우리로 안내하고, 배치 후 첫 두 잔액 증가를 플레이어가 알아볼 수 있게 한다. 공식 설명은 배치와 생산의 연결을 확인한다. | 결과 화면 안내 유무를 비교해 첫 포획 후 60초 이내 배치율과 첫 반복 수입 확인율을 본다. |
| 다음으로 비교 | 훈련 HUD에 다음 지역까지 남은 사거리를 표시한다. 공개 가이드에 유사한 훈련·거리 HUD 사례가 있다. | 현재 Range만 표시하는 조건과 비교해 훈련 시작 후 5분 이내 새 지역 첫 포획률과 사거리 실패 횟수를 본다. |
| 실측 후 결정 | Forest 경계, 첫 배치 이후 수입 주기, 유료 제안 노출 조건은 확인이 필요하다. | 기본 장비 세션 녹화에서 배치 완료·첫 잔액 증가·도달·포획을 따로 기록한다. |

60초·5분은 프로토타입 비교용 관찰 구간이다. 원작의 무구매 소요 시간과 Forest 임계값은 미확인이다. 조사 기준일은 2026년 12월 14일이다. [공식 게임 설명](https://www.roblox.com/games/134649509355224/Snipe-For-Animals) · [PlaySurge 초반 기록](https://playsurge.gg/breakdowns/snipe-for-animals#first-60-seconds)

### 다음 테스트에서 확인할 행동

| 실험 | 어떻게 판단할까 |
| --- | --- |
| **첫 포획 뒤 배치 안내** | 안내 유무를 비교한다. 첫 포획 후 60초 내 배치율과, 배치 후 두 차례 수입이 들어오는 것을 알아챈 비율을 본다. |
| **다음 지역까지 남은 훈련량** | 현재 사거리만 보여주는 화면과 남은 훈련량도 보여주는 화면을 비교한다. 훈련 시작 후 5분 내 새 지역 첫 포획률과 사거리 부족으로 실패한 횟수를 본다. |
| **순위표 노출** | 같은 진행 단계에서 순위표가 있는 경우와 없는 경우를 비교한다. 본 직후 훈련이나 사냥으로 돌아오는 비율, 초보자의 중도 이탈을 함께 본다. |
| **짧은 시즌 이벤트** | 한 서버에서 타이머 두 번 이상을 연속으로 기록한다. 알림을 본 뒤 어디로 가는지, 실제로 어떤 보상을 받고 어디에 쓰는지, 끝난 뒤 평소 사냥으로 돌아오는지를 본다. Gun Game은 협동 포털과 시간을 따로 적고 보상 전후 잔액을 대조한다. |

60초와 5분은 비교 실험에 쓰는 기준이다. 원작의 평균 플레이 시간으로 해석하지 않는다.

![My Animals 목록과 Equip Best 버튼](https://static.allthings.how/wp-content/uploads/2026/11/snipe-for-animals-starter-guide-7341993570-21.webp)

*보유 동물 목록과 자동 배치 버튼이 보인다. 첫 포획을 마친 유저가 이 화면에 도움 없이 도달하는지 확인한다.* [화면 출처](https://allthings.how/snipe-for-animals-starter-guide-savanna-to-desert/#placing-animals-on-your-plot-with-equip-best)

### 상충 기록과 검증 우선순위

| 우선 | 상충하거나 빠진 근거 | 판정 방법 |
|---|---|---|
| **P0** | Forest `25 Range`(MetaNew), `약 100`에서 도달(PlaySurge), 초반 해금으로만 표기(DB Wiki). `25`는 임계값 후보, `약 100`은 특정 표적 도달 사례일 수 있다. | Sidekick과 동일 절벽 위치에서 `24/25/26`을 확인하고 필요시 `100` 전후까지 검사한다. `Reaches`·사거리 경고·표적 위치·명중·등록을 기록한다. [MetaNew 지역표](https://newgame.co.jp/metaverse/en/roblox/134649509355224/snipe-for-animals/guide/) · [PlaySurge 진행표](https://playsurge.gg/breakdowns/snipe-for-animals#progression) · [DB Wiki 지역표](https://snipeforanimalsdb.wiki/animals-and-zones) |
| **P0** | Wood 기본 더미 `Free ($1)`(DB Wiki), `1 Cash`(PlaySurge), 별도 활성화 조작 보고(MetaNew). 첫 수입과 튜토리얼 잠금 순서도 미확인. | 배치 전후 더미 접근, 표지·버튼 상태, 훈련 가능 여부와 잔액을 기록한다. 실제 Cash 지불이 필수면 무구매 실행의 차단 지점으로 남긴다. [DB Wiki 더미](https://snipeforanimalsdb.wiki/dummies) · [PlaySurge 진행표](https://playsurge.gg/breakdowns/snipe-for-animals#progression) |
| **P1** | Bandit Six `30 / 50 Cash`, Glacier `40B / 60B Cash`(DB Wiki / PlaySurge). `Wood→Straw`도 팬 가이드는 울타리 표지, 더미 자료는 훈련 업그레이드로 설명한다. | 카드 통화·가격·구매 가능 상태를 동일 빌드로 촬영한다. `Wood→Straw`와 `8→10` 표지가 가리키는 대상을 위치와 아이콘으로 확인한다. 자연 수입으로 가격 전후를 지나고 `7/8`과 `8/8`의 확장 버튼을 비교한다. [DB Wiki 총기](https://snipeforanimalsdb.wiki/guns) · [PlaySurge 아이템](https://playsurge.gg/breakdowns/snipe-for-animals#items) · [초반 표지 가이드](https://snipeforanimals.org/how-to-play/) |
| **P1** | x2 Money / x2 Range는 팬 상점 `99/149`, 팬 DB `149/149`, 챌린지 `80/120 Robux`. Scaled Egg 1개 `79 / 64 Robux` 사례, Lucky Snipe 10개 `123 / 125 Robux` 기록도 있다. | 동일 빌드에서 날짜·서버·플랫폼·계정 지역·상품 ID와 가격을 기록한다. PlaySurge는 지역 가격을 원인으로 설명하지만 이 조사에서 계정 지역이나 시점 효과를 확인하지 못했다. 결제 확정 없이 화면을 비교한다. [팬 상점](https://snipeforanimals.app/shop) · [팬 DB 패스](https://snipeforanimalsdb.wiki/updates-and-passes) · [챌린지 가격 기록](https://playsurge.gg/breakdowns/snipe-for-animals#robux-two-price-sets-seen-second-is-the-lower-regional-price) |
| **P2** | 일반·희귀 연출 시간과 사운드, 모바일 가독성, 재접속 시 진행·수입 복원. | 일반과 자연 발생 희귀 결과의 조작 복귀 프레임을 비교한다. PC·터치에서 같은 장면을 녹화하고 포획 직후·첫 반복 수입 후·Forest 첫 포획 후 정상 종료하여 복귀 상태를 대조한다. [장치·오프라인 수입 가이드](https://newgame.co.jp/metaverse/en/roblox/134649509355224/snipe-for-animals/guide/) · [접속 제보](https://www.reddit.com/r/roblox/comments/1yhftxp/snipe_for_animals_gone/) |

**공통 재현과 인계.** 신규 계정으로 코드·상자·부스트·Cash 지출·Robux 구매 없이 접속부터 Forest 첫 포획까지 연속 녹화한다. 날짜, 빌드 또는 서버 식별 정보, 이벤트·활성 효과, 기기·해상도, 계정 지역, 혼잡도, FPS·핑을 남긴다. 기획은 첫 입력·인벤토리 등록·배치·Forest 경계를 찍고, 비주얼은 같은 프레임에서 이동 목표·표적·HUD 가림을 표시한다. 연출은 조준·카메라·이동·재발사 복귀와 게임 오디오를 기록한다. 밸런스는 첫 두 잔액 증가와 카드 활성화, 직접 Shop 열기와 자동 노출을 표기한다. 상점 미진입 상태에서 사거리 미달·첫 훈련·슬롯 만석·재접속을 먼저 녹화하고, 이후 직접 상점을 열어 비교한다. PM은 영상 시각과 실제 경과 시간을 함께 남기고 조건이 다른 표본은 따로 제시한다. 첫 Gold 결과가 반복되면 보정 후보로 남기며 소표본으로 확률을 확정하지 않는다.

### 오리지널 게임에서 검증할 설계 가설

| 역할 | 가설과 비교 조건 | 주 지표와 보조 지표 |
|---|---|---|
| 기획 | 첫 포획 결과 화면에서 배치 행동으로 바로 이어지는 안내를 제공하면 첫 배치가 늘어난다. 결과 화면 안내의 유무만 바꾼다. | 첫 포획 성공자 중 **60초 내 첫 배치 완료율**, 포획→슬롯 점유 시간, 첫 반복 수입 도달률. |
| 기획 | 훈련 HUD에 다음 지역까지 남은 Range를 보여주면 새 지역 포획이 늘어난다. 현재 Range 표시와 잔여 Range 병기를 비교한다. | 훈련 시작자 중 **5분 내 새 지역 첫 포획률**, 도달→포획 시간, 사거리 초과 시도. |
| 아트·공간 | 행동 문구에 사격선·내 우리·더미의 서로 다른 근접 표식을 더하면 첫 왕복의 길 찾기 오류가 줄어든다. 배치와 문구는 고정한다. | **첫 이동 방향 정답률**, 오진입 횟수, 포획 확인→배치 시간. PC·터치별 관찰. |
| 아트·공간 | 색에 종별 실루엣과 도달 상태 라벨을 더하면 원거리 표적을 더 잘 판별한다. 표적 크기와 이동 속도는 고정한다. | **발사 전 종·도달 상태 정답률**, 사거리 미달 시도율, 첫 신규 지역 명중 시간과 HUD 가림. |
| 연출 | 일반 포획 카드 표시 중 조준 제어를 돌려주면 연속 사냥이 이어진다. 결과 정보와 효과음을 맞추고 조작 복귀 시점만 바꾼다. | **다음 유효 발사까지 시간**, 연속 포획 중단율, 결과 이름·가치 회상률. |
| 연출 | 더미 타격음과 Range 증가 UI의 시점을 맞추면 입력의 효과를 알아차리기 쉽다. 실제 증가량과 모션은 고정한다. | **첫 발의 성장 효과 인지율**, 조작 복귀 전 중복 입력, 훈련 이탈→다음 유효 발사 시간. |
| BM·밸런스 | 기본 장비에서 첫 지역까지의 훈련 발수를 줄이면 첫 지출 전에 새 표적을 더 많이 경험한다. 가격·생산율·장비 효과는 고정한다. | 첫 배치 완료자 중 **5분 내 새 지역 첫 포획률**, 유효 훈련 발수, 첫 Cash 사용처, 새 개체 배치율. |
| BM·밸런스 | 직접 연 모의 상점에 팩 구매 후 도달 가능 지역을 표시하면 지급 효과를 더 정확히 예측한다. 가격·지급량만 표시하는 조건과 비교한다. | **도달 가능 지역 예측 정답률**, 상점→무구매 훈련 복귀율, 새 지역 첫 포획률. 실결제 없이 측정. |

**실험 순서.** 첫 배치 안내와 필요한 훈련 발수부터 독립적으로 비교한다. 배치 완료·첫 수입 도달과 새 지역 첫 포획을 함께 기록해야 어느 단계가 병목인지 판별할 수 있다. 공간 가독성과 연출 제어 복귀는 장면별 비교로 이어가고, 모의 상점 실험은 기본 성장 루프의 기준 결과를 확보한 뒤 수행한다. 60초와 5분은 프로토타입 비교에 쓰는 관찰 구간이다.

**이어서 볼 추가 분석** · [A1. 후속 검증](#a1-후속-검증) · [A2. 역할별 검증 통합](#a2-역할별-검증-통합)

---

## 추가 분석

요청한 순서대로 쌓았다. 요청 원문이 남아 있지 않아 질문은 당시 보고서의 내용을 바탕으로 다시 적었다. 본문의 승인본과 (1)은 위의 기본 보고서를 가리킨다.

---

### A1. 후속 검증

*요청일 2026-12-14 · 질문: 첫 버전에서 정한 네 가지 실험을 원작의 어떤 장면과 어떤 지표로 판단하나?*

> **핵심 인사이트 · 첫 포획을 첫 수입으로 연결하는 배치 안내부터 만든다. 사거리 목표와 순위 노출은 행동이 달라지는지 비교하고, 시즌 이벤트의 주기와 보상은 모드별 실측 후 결정한다.**

| 결정 | 오리지널 프로토타입의 채택 기준 |
| --- | --- |
| **먼저 구현** · 첫 포획 뒤 배치 안내와 잔액 계측 | 안내를 본 신규 유저의 60초 내 배치율이 높아지고, 실제 수입 증가를 이해하는 유저가 늘면 유지한다. |
| **비교 실험** · 다음 지역까지 남은 사거리, 허브 순위 노출 | 사거리 안내는 훈련 후 5분 내 새 지역 첫 포획률로 판단한다. 순위 노출은 훈련·사냥 재개율이 높아지고 초보 이탈이 악화되지 않을 때 채택한다. |
| **실측 후 결정** · 시즌 알림, 복귀 안내, 모드별 재화 | 알림이 참여와 기본 사냥 복귀를 함께 돕는지 본다. Gun Game의 시작 간격과 사탕 지급 조건은 원작 실측 전까지 설계 근거로 보류한다. |

아래 60초·5분과 비교군 조건은 실험 설계 기준이다. 원작 진행 시간과 구분한다. 협동 포털의 5분은 공개 가이드가 보고한 **입장 가능 시간**이다. 원작 관찰은 무구매로 진행하고, UI와 경쟁 노출 A/B는 오리지널 프로토타입에서 진행한다.

#### 첫 포획 뒤 배치 안내 · 첫 잔액 증가까지 연결한다

> **핵심 인사이트 · 00:40은 우리에 배치하라는 지시가 뜬 시점이다. 안내의 성과는 배치가 완료되고 유저가 실제 잔액 증가를 알아차렸을 때 판단한다.**

**공개 근거.** PlaySurge는 챌린지 영상에서 병아리 조준·발사(00:26), Gold Chick 공개와 `$6/s` 표시(00:39 전후), 배치 지시(00:40), 더미 훈련(00:47)을 기록했다. 생산율 표시는 우리에 둘 이유를 알려준다. 배치 버튼 입력, 우리 안에 같은 개체가 나타난 순간, 실제 현금 HUD의 첫 증가와 두 번째 증가는 남은 확인 항목이다. 유료 구매가 포함된 영상이므로 장면 위치를 찾는 데 쓴다. [PlaySurge 초반 분석](https://playsurge.gg/breakdowns/snipe-for-animals#first-60-seconds) · [첫 발사 00:26](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=26s) · [배치 지시 00:40](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=40s) · [훈련 00:47](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=47s)

가이드에는 첫 포획 직후 우리 앞 원으로 이동하는 안내와, 보유 목록에서 수입이 높은 동물을 자동 배치하는 버튼이 각각 등장한다. 후자의 화면만으로 신규 유저가 첫 배치를 이해했다고 판단할 수 없다. 첫 배치를 직접 해 본 유저가 두 번째 동물도 도움 없이 배치하는지 확인하면 안내가 한 번의 성공을 넘어 조작을 가르쳤는지 알 수 있다. [우리 앞 원 안내](https://snipeforanimals.org/how-to-play/#2-pens) · [자동 배치 안내](https://newgame.co.jp/metaverse/en/roblox/134649509355224/snipe-for-animals/guide/)

![우리 안에 놓인 동물과 개체별 초당 수입 표시](https://static.allthings.how/wp-content/uploads/2026/12/snipe-for-animals-8374667625-21.webp)

*승인본의 우리 화면. 개체 위의 초당 수입과 실제 현금 잔액을 구별해서 본다. 이 정지 화면은 첫 배치나 수입 증가 시점을 보여주지 않는다.* [우리 화면 출처](https://allthings.how/snipe-for-animals-guide-how-luck-rolls-and-range-training-work/#plot-pet-capacity-equip-best-and-selling-animals)

**원작에서 볼 장면.** 신규 계정·기본 장비·빈 우리에서 접속부터 연속 녹화한다. 포획 결과가 확정된 순간부터 우리 도착, 배치 입력, 개체 등장, 현금 HUD의 두 차례 증가까지 기록한다. 각 잔액 증가 직전에 수금 입력이 있었는지, 다른 보상이나 판매가 섞였는지 기록해 배치에 따른 수입을 식별한다.

**프로토타입 비교.** 같은 첫 포획 결과·우리 위치·지급 간격을 가진 초회 유저를 무작위 배정한다. A는 기존 결과 화면, B는 같은 화면에 우리 방향과 배치 행동을 안내한다. 주 지표는 첫 포획 확정 후 60초 내 첫 배치율이다. 두 번의 실제 잔액 증가 기회가 지난 뒤, 수입이 왜 들어왔는지 유저가 설명할 수 있는지 확인한다. 악화 지표는 잘못된 상호작용과 다음 사냥 전 이탈이다. 배치만 늘고 수입 이해가 그대로면 배치 안내는 유지하고 첫 잔액 증가를 보여주는 피드백을 별도 시험한다. 배치율이 그대로이고 잘못된 입력이 늘면 안내를 추가하기 전에 배치 조작과 우리 접근 경로를 수정한다.

#### 사거리 HUD · 다음 지역에서 실제로 잡는지 본다

> **핵심 인사이트 · 다음 지역 표시는 훈련에 목표를 준다. 채택 여부는 바를 채운 횟수보다 새 지역에서 첫 포획을 완료한 비율로 판단한다.**

**공개 근거.** PlaySurge는 00:47에 더미 훈련 중 현재 `RANGE`와 `NEXT` 지역 진행 바를, 00:57에 절벽으로 돌아가 Forest에 사거리가 닿은 사례를 기록했다. 00:57은 첫 Forest 포획을 입증하지 않는다. 승인본에 정리된 Forest 사거리 자료도 서로 달라, 00:57을 정확한 임계값으로 사용하지 않는다. [훈련 00:47](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=47s) · [Forest 도달 후보 00:57](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=57s) · [PlaySurge HUD 분석](https://playsurge.gg/breakdowns/snipe-for-animals#screens)

![더미 훈련 화면의 현재 사거리와 다음 지역 Savanna 진행도](https://static.allthings.how/wp-content/uploads/2026/11/snipe-for-animals-starter-guide-7341993570-2.webp)

*승인본의 Savanna 사례. 현재 사거리 숫자와 다음 지역 진행 바가 서로 다른 질문에 답한다. Forest의 해금 조건이나 남은 발 수의 표기 여부를 이 화면에서 추정하지 않는다.* [훈련 화면 출처](https://allthings.how/snipe-for-animals-starter-guide-savanna-to-desert/#dummy-training-range-per-shot-and-upgrade-costs)

**원작에서 볼 장면.** 시작 사거리·더미·부스트·사격 위치를 기록한다. 같은 위치에서 사거리 경고가 뜨는 마지막 시도, Forest 표적의 첫 유효 명중, 포획 결과·인벤토리 등록을 각각 기록한다. 지역 진입 알림이 보이면 별도로 남긴다. 표적 위치가 달라질 수 있으므로 경고가 사라진 한 장면만으로 지역 전체의 조건을 확정하지 않는다.

**프로토타입 비교.** 첫 훈련 유저를 기기별로 나눠 무작위 배정한다. 시작 사거리, 발당 증가량, 표적 배치와 스폰 조건을 맞춘다. A는 현재 사거리만, B는 현재 사거리와 다음 지역명·목표까지 남은 사거리를 보여준다. 주 지표는 훈련 시작 후 5분 내 새 지역 첫 포획률이다. 악화 지표는 사거리 부족 시도와 훈련 중 이탈이다. 사거리 도달만 빨라지고 첫 포획이 그대로면 훈련 HUD보다 사냥터 복귀 동선과 새 표적 식별을 먼저 개선한다. 구간 내 포획이 늘어도 사거리 부족 시도가 많아지면 사격 화면과 훈련 화면의 안내가 같은 기준을 전달하는지 확인한다.

#### 순위 노출 · 비교 직후 다음 행동을 확인한다

> **핵심 인사이트 · 희귀 포획·돈을 보여주는 허브 게시판과 사거리·수입을 보여주는 플레이어 목록은 다른 목표를 만든다. 첫 실험은 허브 게시판 노출만 바꾼다.**

| 공개 자료의 장면 | 화면에 보고된 정보 | 확인할 다음 행동 |
| --- | --- | --- |
| 허브 게시판 · [00:42](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=42s) | 가장 희귀한 포획과 보유 돈을 비교하는 보드. PlaySurge는 2분을 언급하지만, 반복 갱신이 확인된 연속 표본은 없다. | 우리로 이동하며 지나친 유저와 읽기 위해 멈춘 유저를 구분한다. 이후 표적 변경, 훈련 재개, 이탈을 기록한다. |
| 플레이어 목록 · [06:01](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=361s) | 플레이어별 사거리와 수입. 게시판과 다른 정보다. | 누가 목록을 열거나 읽었는지, 직후 더미로 갔는지, 그대로 하던 일을 이어 갔는지 본다. |

두 장면은 PlaySurge의 2차 분석에서 확인했다. 서버 1위를 목표로 삼은 영상 제목은 제작자 한 명의 콘텐츠 사례다. 일반 유저가 순위를 보고 더 사냥하거나 이탈했다는 관찰은 확보하지 못했다. 화면이 없는 순위 항목은 위 비교표로 제시한다. [PlaySurge 경쟁 장면](https://playsurge.gg/breakdowns/snipe-for-animals#other-players) · [서버 1위 도전 영상](https://www.youtube.com/watch?v=ZzTnGF_-0bk)

**프로토타입 비교.** 첫 배치를 마친 같은 성장 단계 유저를 모집한다. 게시판을 공유하므로 서버 단위로 A/B를 무작위 배정하고 인원·성장 격차·친구 동반 비율을 맞춘다. A는 게시판을 숨기고 B는 같은 허브 위치에 노출한다. 플레이어 목록과 보상은 양쪽에서 동일하게 유지한다. 주 지표는 두 군 모두 같은 허브 지점을 통과한 시점부터 60초 내 훈련·사냥 재개율이다. B에서 게시판을 실제로 읽은 반응도 기록하되, 채택 판단은 배정된 전체 유저를 비교한다. 악화 지표는 초보 유저의 첫 세션 이탈과 허브 체류 지연이다. 재개율이 올라가도 초보 이탈이 늘면 기본 노출을 보류하고 첫 해금 이후 또는 선택형 노출을 시험한다. 조회만 늘고 재개율이 그대로면 첫 세션에는 게시판을 우선 구현하지 않는다.

#### 짧은 시즌 이벤트 · 입장과 복귀, 지급과 사용을 추적한다

> **핵심 인사이트 · 눈보라는 사냥을 이어가는 날씨 이벤트이고 협동 아레나는 포털로 이동하는 활동이다. 알림의 성과는 참가와 복귀를 함께 보고, 사탕 지급은 모드 이름과 잔액이 이어지는 장면으로 판정한다.**

| 활동 | 타이머 → 행동 → 보상과 사용처 | 남은 검증 |
| --- | --- | --- |
| **눈보라** | AllThingsHow의 별도 겨울 가이드는 날씨 배너와 사냥터의 눈, 기존 사격 유지에 대해 설명한다. 서리나방을 잡아 얻는 서리 조각은 냉동 장치에서 보유 동물의 변이 시도에 쓴다는 보고가 있다. 승인본의 `:00/:30`과 약 5분은 2차 자료 기준이다. [눈보라 가이드](https://allthings.how/snipe-for-animals-blizzard-and-the-frost-machine-winter-event/) · [서리 조각 사용](https://allthings.how/snipe-for-animals-what-does-the-frost-machine-do/) | 사냥 중 배너를 본 유저가 표적을 바꾸는지, 날씨가 끝난 뒤 일반 표적으로 돌아오는지 본다. 날씨 시작·종료와 냉동 장치의 시즌 종료 타이머를 따로 기록한다. |
| **크리스마스 협동 아레나** | Pro Game Guides는 매시 `:15/:45`에 포털이 5분간 열린다고 보고한다. 입장 후 적 무리와 호두까기 인형 보스에 도전하며, 적 처치·보스 보너스와 패스 보상은 사탕 획득 경로다. 사탕 상점의 알은 수집 목표로, 훈련·수입 부스트는 기본 성장으로 이어진다. [포털·사탕 획득](https://progameguides.com/roblox/complete-snipe-for-animals-christmas-update-guide/#how-to-earn-candy-canes-in-snipe-for-animals) · [사탕 사용처](https://progameguides.com/roblox/complete-snipe-for-animals-christmas-update-guide/#where-to-spend-candy-canes-in-snipe-for-animals) | 개방·마감과 전투 시작·종료를 각각 기록한다. 처치, 보스 격파, 결과 화면, 패스 보상 수령 직전·직후의 잔액으로 지급 원인을 나눈다. 상점에서 알 또는 부스트를 고른 뒤 무엇을 하는지 확인한다. |
| **Gun Game** | 승인본은 AllThingsHow에서 별도 시작 타이머와 전투장 화면을 확인했다. 이번에는 해당 기사 재접근이 제한됐다. 07:50은 영상 설명에서 Gun Game과 호두까기 인형을 함께 찾을 챕터 후보다. [승인본이 인용한 타이머 화면 출처](https://allthings.how/snipe-for-animals-christmas-event-guide-frost-machine-and-xmas-part-2/#christmas-event-timers-and-buttons-on-your-screen) · [챕터 후보 07:50](https://www.youtube.com/watch?v=Xx8h7am9WK8&t=470s) | 시작 간격, 입장 창, 진행 시간, 참가·승리·순위 보상과 Gun Game 자체 사탕 지급은 미확인이다. 모드명·타이머·결과 화면·잔액을 연속으로 확인한다. 협동 아레나 시간표는 협동 포털의 근거로만 사용한다. |

![크리스마스 협동 아레나 입장 포털](https://progameguides.com/wp-content/uploads/2026/12/image-showing-the-Arena-Portal-in-Snipe-for-Animals.jpg?resize=1200%2C675)

*승인본의 협동 포털 화면. 평소 사냥을 멈추고 이동할 입장 지점을 확인할 수 있다. 개방 주기와 전투 시간은 정지 화면에서 확인할 수 없다.* [포털 화면 출처](https://progameguides.com/roblox/complete-snipe-for-animals-christmas-update-guide/#how-to-earn-candy-canes-in-snipe-for-animals)

![크리스마스 패스에서 여는 지팡이 사탕 상점](https://progameguides.com/wp-content/uploads/2026/12/image-showing-the-Candy-Cane-Shop-in-Snipe-for-Animals.jpg?resize=1200%2C675)

*승인본의 상점 화면. 사탕을 한정 알에 쓸지 성장 부스트에 쓸지 선택하는 곳이다. 화면이 입증하는 범위는 사용처다. 지급 모드는 플레이와 잔액 기록으로 확인한다.* [상점 화면 출처](https://progameguides.com/roblox/complete-snipe-for-animals-christmas-update-guide/#where-to-spend-candy-canes-in-snipe-for-animals)

![Gun Game 전투장과 선택한 무기가 보이는 화면](https://static.allthings.how/wp-content/uploads/2026/12/snipe-for-animals-explain-christmas-event-including-things-n-7462464320-9.webp)

*전투장 화면에는 사탕 지급 결과가 보이지 않는다. 실제 지급 여부는 결과 화면과 잔액으로 확인한다.* [Gun Game 화면 출처](https://allthings.how/snipe-for-animals-christmas-event-guide-frost-machine-and-xmas-part-2/#christmas-event-timers-and-buttons-on-your-screen)

**원작에서 볼 장면.** 같은 빌드와 서버에서 모드별 시작을 연속 두 번 이상 촬영한다. 서버 표시 시각과 현지 시각, 모드명, 알림 노출과 첫 방향 전환, 입장 개방·마감, 시작·종료, 결과와 재화 잔액, 첫 일반 사격을 한 줄로 연결한다. 관찰한 간격은 다른 서버에서도 대조하고, 누락되거나 서버가 재시작된 구간은 주기 판정에서 제외한다. Gun Game은 패스 보상을 수령하지 않은 상태에서 참가 전·처치 후·결과 직후의 사탕 잔액을 남기고 협동 아레나 기록과 대조한다. 눈보라는 입장 대신 첫 서리나방 조준을, 종료 후 복귀는 첫 일반 표적 조준을 기록한다. 현금·Robux 구매 없이 기록하며, 상점 직접 열기와 자동 구매 제안도 별도 이벤트로 남긴다.

**프로토타입 비교.** 먼저 입장이 필요한 짧은 협동 이벤트에서 서버 단위로 비교한다. 시작 때 기본 사냥 중이던 유저를 대상으로, 보상·난이도·개방 시간을 동일하게 둔다. A는 타이머 중심 알림, B는 같은 알림에 입장 위치와 마감 시각을 보인다. 보상 화면과 복귀 안내는 이 비교에서 동일하게 유지한다. 주 지표는 노출 대상 중 기한 내 참가 후 종료 60초 내 기본 사냥을 재개한 비율이다. 참가율과 참가자 복귀율을 따로 보고, 악화 지표로는 알림 직전 기본 행동의 미완료율과 종료 후 이탈률을 본다. 참가만 늘고 복귀가 떨어지면 종료 화면의 다음 행동을 별도 A/B로 시험한다. 복귀가 늘어도 기본 플레이 중단이 늘면 사냥 결과가 확정된 뒤 안내하거나 알림 노출을 줄이는 안을 비교한다. 사탕 상점은 재화 획득자 중 첫 사용률과 사용 직후 선택한 활동을 후속으로 계측한다. 보상 잔액 증가만으로 수익화 효과를 판단하지 않는다.

---

### A2. 역할별 검증 통합

*요청일 2026-12-14 · 질문: 공간, 밸런스, 연출 담당의 검증을 합치면 무엇부터 만들어야 하나?*

> **핵심 인사이트 · 첫 포획 뒤 유저가 자기 우리를 찾아 동물을 놓고, 그 동물이 돈을 벌어 준다는 것까지 이해하도록 만든다.**

**먼저 만든다.** 포획 결과를 닫으면 내 우리 방향을 알려준다. 도착하면 빈자리와 배치 방법을 보여준다. 첫 배치를 마치는 유저가 늘고, 그 유저들이 잔액이 오른 이유를 이해하는지 확인한다.

**그다음 비교한다.** 남은 사거리를 보여주면 다음 지역에서 첫 포획까지 이어지는지 본다. 이 흐름을 확인한 뒤 순위표와 이벤트 알림을 각각 시험한다. 순위표를 본 뒤 다시 사냥하는 유저가 늘더라도 초보 이탈도 늘면 노출 시점을 늦춘다.

**원작에서 더 확인한다.** 순위 보상, Gun Game의 사탕 지급, 자동 구매 제안은 실제 화면과 잔액을 확인할 때까지 구현 결정을 보류한다. 원작에 관한 설명은 공개 가이드와 영상 분석에 근거한다. 직접 플레이가 필요한 질문은 각 절에 남겼다.

![Snipe For Animals 공식 대표 이미지](https://tr.rbxcdn.com/180DAY-95a28b2e8a156dd1a566bd848e98cb54/500/280/Image/Jpeg/noFilter)

*《Snipe For Animals》 공식 대표 이미지.* [Roblox 공식 페이지](https://www.roblox.com/games/134649509355224/Snipe-For-Animals)

#### 첫 포획을 첫 수입으로 이어 주기

> **핵심 인사이트 · 포획 결과 뒤에는 내 우리까지 가는 길을, 도착한 뒤에는 동물을 놓을 빈자리를 보여준다. 배치 안내의 성공은 첫 수입까지 확인했을 때 판단한다.**

처음 접속한 유저의 목표는 가까운 동물 한 마리를 잡는 것이다. 공식 설명과 공개 가이드를 종합하면, 사격 위치에서 닿는 표적을 고르고 명중시키면 주사위와 알을 거쳐 포획 결과를 얻는다. 포획한 동물은 우리에 놓으면 수입원이 되고, 현금은 더미·총·우리 확장에 쓰인다. 더미는 닿는 표적을 늘리고, 총은 주사위와 행운에, 우리 확장은 동시에 수입을 내는 개체 수에 영향을 준다고 보고됐다. 이 연결을 이해하면 첫 포획 뒤 **한 마리 더 잡기, 더미 훈련하기, 장비를 사기 위해 모으기**가 각각 다른 선택이 된다. [Roblox 공식 설명](https://www.roblox.com/games/134649509355224/Snipe-For-Animals) · [포획과 성장 가이드](https://allthings.how/snipe-for-animals-guide-how-luck-rolls-and-range-training-work/)

| 유저의 행동 | 공개 자료에서 확인할 수 있는 것 | 원작에서 확인할 구간 |
| --- | --- | --- |
| 병아리를 조준해 발사한다. | 챌린지 2차 기록에는 탄환 카메라·주사위·알을 거쳐 Gold Chick과 `$6/s`가 나온다. 이 표시는 개체를 배치할 이유를 주는 사례다. [발사 00:26](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=26s) · [주사위 00:29](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=29s) · [결과 00:39](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=39s) | 발사부터 결과 확정까지와, 닫기 입력부터 이동·시점 조작이 돌아오기까지를 따로 잰다. |
| 결과를 닫고 내 우리로 이동한다. | 2차 기록의 00:40은 배치 **지시** 시점이다. 연출 분석은 주사위의 `CLICK TO SKIP`과 결과의 `CLICK TO CONTINUE`를 구분했고, 공간 분석은 **내 우리 방향 찾기**와 **도착 후 빈 슬롯에 놓기**를 다른 문제로 봤다. [배치 지시 00:40](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=40s) · [포획 카드와 단축 슬롯](https://allthings.how/snipe-for-animals-guide-rarities-sizes-and-mutations/#how-to-catch-an-animal-in-snipe-for-animals) | 결과 닫기 → 첫 이동 방향 → 우리 도착 → 배치 원·슬롯 반응 → 배치 입력 → 같은 개체가 우리에 나타나는 순간을 기록한다. 원 진입만으로 배치되는지와 별도 입력이 필요한지는 미확인이다. |
| 수입을 확인하고 다시 사냥하거나 훈련한다. | BM·밸런스 분석에 따라 생산율, 쓸 수 있는 현금 잔액, 수금·판매 등 별도 유입을 구분한다. 중반의 `EQUIP BEST`는 수입이 높은 동물로 슬롯을 채우는 선택이고, 첫 수동 배치를 이해했는지는 두 번째 포획에서 확인한다. [배치·교체·판매 화면](https://allthings.how/snipe-for-animals-guide-how-luck-rolls-and-range-training-work/#plot-pet-capacity-equip-best-and-selling-animals) | 빈 우리에서 첫 현금 증가와 두 번째 증가를 기록한다. 그 사이 수금 입력·판매·다른 보상 유입을 함께 남긴다. |

![눈 덮인 우리 구역에서 이동하는 아바타와 하단에 선택된 실버 늑대인간](https://static.allthings.how/wp-content/uploads/2026/12/snipe-for-animals-animals-guide-5097215278-4.webp)

*화면 하단에 잡은 동물이 표시된다. 첫 튜토리얼에서도 같은 화면으로 배치할 곳을 알려주는지는 확인이 필요하다.* [AllThingsHow 포획·배치 장면](https://allthings.how/snipe-for-animals-guide-rarities-sizes-and-mutations/#how-to-catch-an-animal-in-snipe-for-animals)

![우리에 배치된 동물과 각 개체 위에 표시된 초당 수입](https://static.allthings.how/wp-content/uploads/2026/12/snipe-for-animals-8374667625-21.webp)

*동물 위에 적힌 숫자는 초당 수입이다. 실제 잔액이 언제 오르는지는 이 사진에서 알 수 없다.* [AllThingsHow 우리·수입 화면](https://allthings.how/snipe-for-animals-guide-how-luck-rolls-and-range-training-work/#plot-pet-capacity-equip-best-and-selling-animals)

**우리 게임에서 확인할 것.** 배치하라는 문구만 본 유저와 내 우리 방향과 빈자리까지 안내받은 유저를 비교한다. 60초 안에 첫 배치를 마치는지, 남의 우리에 잘못 들어가는지, 잔액이 두 번 오른 뒤 그 이유를 설명할 수 있는지 본다. 두 번째 동물은 도움 없이 놓을 수 있는지도 확인한다.

우리까지 잘 찾아가는데 배치에서 막히면 빈자리 표시와 조작 안내를 손본다. 배치는 하는데 수입을 알아차리지 못하면 잔액 표시를 따로 시험한다. 일반 포획의 연출을 줄이는 실험에서는 결과를 이해하면서 더 빨리 다시 조준하는지 확인한다. 원작의 희귀 포획 연출 길이와 효과음은 아직 확인하지 못했다. [일반 포획 후보 02:23](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=143s) · [희귀 공개 후보 06:35](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=395s) · [PlaySurge 연출 기록](https://playsurge.gg/breakdowns/snipe-for-animals#satisfying-moments)

![My Animals 목록과 Equip Best 버튼](https://static.allthings.how/wp-content/uploads/2026/11/snipe-for-animals-starter-guide-7341993570-21.webp)

*보유 동물 목록과 자동 배치 버튼이 보인다. 첫 포획을 마친 유저가 이 화면에 도움 없이 도달하는지 확인한다.* [화면 출처](https://allthings.how/snipe-for-animals-starter-guide-savanna-to-desert/#placing-animals-on-your-plot-with-equip-best)

#### 사거리 목표를 다음 사냥으로 연결하기

> **핵심 인사이트 · 사거리 바를 채운 유저가 새 지역에서 실제로 잡을 때까지 관찰한다. 첫 투자의 가치는 줄어드는 발 수와 구매에 드는 시간을 함께 봐야 판단할 수 있다.**

유저가 다음 지역의 동물을 노리다 범위 경고를 만나면, 지금 잡을 수 있는 표적으로 돌아가거나 더미에서 사거리를 늘린다. PlaySurge는 훈련 HUD의 `RANGE`·`NEXT`와 절벽으로 돌아가 Forest에 닿은 사례를 기록했다. 공간 분석은 HUD에서 다음 지역명을 읽어도 훈련을 나온 뒤 어느 방향으로 가야 할지 다시 판단해야 한다는 점을 짚었다. 연출 분석은 목표 도달, `LEAVE`, 조작 복귀, 첫 유효 명중, 포획 등록을 분리했다. Forest 도달 후보와 범위 밖 경고 후보는 서로 다른 장면이고, Forest의 정확한 문턱·별도 해금 알림·첫 포획 시각은 미확인이다. [훈련 00:47](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=47s) · [Forest 도달 후보 00:57](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=57s) · [범위 경고 01:19](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=79s) · [PlaySurge HUD 기록](https://playsurge.gg/breakdowns/snipe-for-animals#screens)

![훈련 더미를 조준할 때 Savanna까지의 진행도를 표시한 HUD](https://static.allthings.how/wp-content/uploads/2026/11/snipe-for-animals-starter-guide-7341993570-2.webp)

*훈련 화면은 현재 사거리와 Savanna까지의 진행도를 보여준다.* [AllThingsHow Savanna 훈련 화면](https://allthings.how/snipe-for-animals-starter-guide-savanna-to-desert/#dummy-training-range-per-shot-and-upgrade-costs)

![훈련 중 LEAVE 버튼과 2X TRAIN 카운트다운이 표시된 HUD](https://static.allthings.how/wp-content/uploads/2026/12/snipe-for-animals-animals-guide-5097215278-13.webp)

*훈련 종료 버튼과 두 배 훈련의 남은 시간이 함께 보인다. 유저는 여기서 훈련을 계속할지 사냥으로 돌아갈지 결정한다.* [AllThingsHow 훈련 종료·부스트 화면](https://allthings.how/snipe-for-animals-guide-rarities-sizes-and-mutations/#training-range-to-reach-rarer-biomes)

**더미를 살 돈을 기다리는 편이 빠를까?** 목표까지 사거리가 750 남았다면 기본 더미로는 750발이 필요하다. 5,000캐시짜리 돌 더미가 한 발에 2씩 올려 준다는 자료를 따르면 375발, 5씩 올려 준다는 자료를 따르면 150발이다. 돈이 모일 때까지 기다리는 시간도 더해야 지금 훈련하는 편과 비교할 수 있다. 발 수는 선택을 설명하는 예시다. 실제 발당 증가량과 발사 간격은 같은 장비로 확인한다. [11월 공개 가이드의 가격과 증가량](https://allthings.how/snipe-for-animals-starter-guide-savanna-to-desert/#dummy-training-range-per-shot-and-upgrade-costs) · [팬 DB 더미 표](https://snipeforanimalsdb.wiki/dummies)

**유저는 언제 상점을 열까?** 사거리가 모자라거나 우리가 가득 찼을 때 유저가 먼저 상품을 찾는지, 게임이 결제를 권하는지 구분한다. 공개 영상의 04:57에 상점이 나오지만 직전 입력은 확인되지 않았다. 수입을 두 배로 올리는 상품도 자료에 따라 99 또는 149 Robux로 적혀 있어 실제 계정 가격은 상점 화면에서 확인해야 한다. [팬 상점 목록](https://snipeforanimals.app/shop) · [팬 DB 패스 기록](https://snipeforanimalsdb.wiki/updates-and-passes) · [Robux 상점 후보 04:57](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=297s) · [사탕 상점 열기](https://progameguides.com/roblox/complete-snipe-for-animals-christmas-update-guide/#where-to-spend-candy-canes-in-snipe-for-animals)

**우리 게임에서 확인할 것.** 현재 사거리만 보이는 화면과 다음 지역 이름과 남은 거리도 보이는 화면을 비교한다. 훈련을 시작한 지 5분 안에 새 지역에서 첫 포획을 마치는지, 사거리 밖 표적을 다시 쏘거나 중간에 나가는지 본다. 목표치에 빨리 닿는데도 포획이 늘지 않으면 훈련을 마친 뒤 돌아갈 길과 새 표적을 따로 안내한다.

더미 구매 안내는 별도로 비교한다. 현재 잔액과 더미 가격, 지금과 구매 후에 필요한 발 수를 함께 보여준 뒤 첫 지출과 새 지역 포획까지 걸린 시간을 본다.

#### 순위표를 본 뒤 유저는 무엇을 할까

> **핵심 인사이트 · 첫 배치 중에는 보드를 스쳐 지나갈 수 있다. 첫 실험은 배치를 마친 유저를 대상으로 허브 순위표가 보이는 경우와 가려진 경우를 비교한다.**

유저는 우리로 돌아가다가 다른 사람의 포획과 돈을 비교할 수 있다. 공간 분석은 멀리서 보드를 발견하는 것과 가까이서 읽는 것을 나눴고, 연출 분석은 카메라 방향·정지·접근을 보고 실제 열람은 사후 질문으로 확인하자고 했다. BM·밸런스 분석이 찾은 아레나 `Top Waves`는 돈이나 희귀 포획과 다른 목표를 준다. 아레나에서는 동료와 한 웨이브 더 갈지, 보스 보상을 받은 뒤 복귀할지를 볼 수 있다. 공개 자료에서는 허브 순위표, 플레이어 목록, 아레나 기록이 각각 등장한다.

| 비교 화면 | 공개 근거와 의미 | 확인할 반응과 조건 |
| --- | --- | --- |
| **허브 게시판** | 희귀 포획과 돈을 보여준다는 2차 기록이다. 자료의 2분이 갱신·집계·초기화 중 무엇을 뜻하는지와 돈의 정렬 기준은 미확인이다. [게시판 후보 00:42](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=42s) · [PlaySurge 경쟁 기록](https://playsurge.gg/breakdowns/snipe-for-animals#other-players) | 첫 배치 안내와 함께 보이는지, 경로를 바꾸거나 읽기 위해 멈추는지, 이후 사냥·훈련을 재개하는지 기록한다. 잔액과 생산율을 따로 변화시켜 정렬을 확인하고, 두 서버에서 표시 이름을 비교해 서버·친구·전체 집계 범위를 확인한다. |
| **플레이어 목록·희귀 포획 배너** | 목록에는 사거리와 수입이, 배너에는 다른 유저의 희귀 포획이 표시됐다고 보고됐다. [목록 후보 06:01](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=361s) · [배너 후보 05:07](https://www.youtube.com/watch?v=Gwx6PQn4qyk&t=307s) | 목록을 연 계기, 배너 직전의 행동, 닫은 뒤 훈련·이웃 우리 방문·표적 변경을 기록한다. |
| **협동 아레나 `Top Waves`** | 팬 DB에 최고 도달 웨이브 기록이 있다. 팀·개인 귀속, 집계 기간, 순위 전용 보상은 미확인이다. [팬 DB 아레나 기록](https://snipeforanimalsdb.wiki/christmas-update) | 최고 기록을 넘긴 판과 못 넘긴 판을 비교한다. 보스 격파와 기록 확정의 시각, 생존자와 탈락자의 결과·잔액을 각각 본다. |

한 제작자는 순위에 오르려고 좋은 동물을 모으는 과정을 영상 주제로 삼았다. 일반 유저도 순위표를 보고 사냥 방식이나 목표를 바꾸는지는 확인하지 못했다. [순위 도전 영상 설명](https://www.youtube.com/watch?v=RwHgzf_Q010)

**우리 게임에서 확인할 것.** 첫 배치를 마친 유저가 같은 장소를 지나간 뒤 60초 안에 사냥이나 훈련을 다시 시작하는 비율을 비교한다. 인원과 성장 정도가 비슷한 서버끼리 순위표를 보여주는 경우와 가려 둔 경우를 나눈다. 순위표를 실제로 본 사람의 행동도 살펴보되, 도입 여부는 두 그룹 전체를 비교해 결정한다.

쳐다보는 사람만 늘면 구현 우선순위를 낮춘다. 사냥 재개와 초보 이탈이 함께 늘면 첫 지역을 연 뒤에 보여주거나 원하는 유저가 직접 열게 한다.

![서버 1위를 목표로 한 Snipe For Animals 영상 썸네일](https://i.ytimg.com/vi/ZzTnGF_-0bk/hqdefault.jpg)

*제작자가 서버 1위를 목표로 내건 영상. 실제 게임 내 순위표 화면은 별도 확인이 필요하다.* [제작자 영상](https://www.youtube.com/watch?v=ZzTnGF_-0bk)

#### 이벤트에서 다시 사냥으로 돌아오기까지

> **핵심 인사이트 · 눈보라는 표적을 바꾸고, 협동 아레나는 장소를 바꾼다. Gun Game의 주기와 사탕은 별도 판의 타이머·결과·잔액이 연결될 때까지 보류한다.**

알림이 뜨면 유저는 지금 노리던 표적을 마저 쏠지, 이벤트에 갈지 고른다. 포털을 알아보고 제시간에 도착하는지도 중요하다. 전투가 끝난 뒤에는 평소 사냥으로 돌아오는지 본다. 사탕은 보스와 패스에서 모두 들어올 수 있으므로 잔액이 늘어난 순간을 따로 기록해야 지급 원인을 알 수 있다.

##### 눈보라

`BLIZZARD IN` 뒤 배너와 눈이 나타나면, 일반 표적을 계속 노리거나 서리나방으로 바꾼다. 조각은 냉동 장치의 보유 동물 변이 시도에 쓰인다. 팬 자료의 시작 시각은 `:00/:30`과 `:15/:45`로 갈린다. 약 5분과 협동 아레나와의 교대 여부도 미확인이다. [눈보라와 변이](https://allthings.how/snipe-for-animals-guide-rarities-sizes-and-mutations/#freezing-animals-at-the-frost-machine) · [교대 시간표 후보](https://snipeforanimalsroblox.wiki/christmas-update) · [상충하는 시간표](https://snipeforanimalsgame.wiki/guides/gun-tier-list-and-dummy-order)

![화면 상단에 BLIZZARD FROST SHARDS를 띄운 날씨 이벤트 배너](https://static.allthings.how/wp-content/uploads/2026/12/snipe-for-animals-animals-guide-5097215278-2.webp)

*눈보라가 시작되면 화면 상단에 서리 조각 안내가 뜬다. 조준 중에도 같은 위치에 뜨는지는 확인이 필요하다.* [AllThingsHow 눈보라 시작 화면](https://allthings.how/snipe-for-animals-guide-rarities-sizes-and-mutations/#freezing-animals-at-the-frost-machine)

**플레이에서 확인할 것.** 배너·날씨 시작과 종료, 조준 유지, 첫 나방 포획과 조각 변화, 종료 후 첫 일반 명중을 기록한다. 냉동 장치의 시즌 마감은 별도로 기록한다.

##### 크리스마스 협동 아레나

사탕을 얻으려 우리 구역의 포털로 가서 웨이브 전투에 입장한다. 12월 12일 가이드는 매시 `:15/:45`의 **5분간 입장 가능**과 일반 적 처치 보상, 매 5번째 웨이브의 보스 격파 보너스 500개를 보고한다. 보스까지 한 웨이브 더 갈 이유가 생기며, 전투 시간과 보상을 받는 사람의 범위은 미확인이다. [Pro Game Guides 아레나·보상](https://progameguides.com/roblox/complete-snipe-for-animals-christmas-update-guide/#how-to-earn-candy-canes-in-snipe-for-animals)

![우리 구역에서 크리스마스 협동 아레나로 들어가는 포털](https://progameguides.com/wp-content/uploads/2026/12/image-showing-the-Arena-Portal-in-Snipe-for-Animals.jpg?resize=1200%2C675)

*협동 아레나 입구는 우리 구역에 있다. 입장할 수 있는 시간과 전투 시간은 따로 기록한다.* [Pro Game Guides 협동 포털](https://progameguides.com/roblox/complete-snipe-for-animals-christmas-update-guide/#how-to-earn-candy-canes-in-snipe-for-animals)

**플레이에서 확인할 것.** 포털 개방·마감과 전투 시작·종료를 따로 잰다. 직접 처치·동료 처치·웨이브 완료·보스 격파·결과 직후 두 플레이어의 잔액을 대조한다.

##### Gun Game

이전 보고서와 역할 분석에 별도 `GUN GAME IN` 타이머와 전투장 기록이 있다. 제작자가 07:50 챕터에 Gun Game과 호두까기 인형을 함께 적었다. 시작 간격·입장 방식·진행 시간·참가·처치·승리·순위 보상과 사탕 지급은 미확인이다. [이전 보고서의 HUD·전투장 출처](https://allthings.how/snipe-for-animals-christmas-event-guide-frost-machine-and-xmas-part-2/#christmas-event-timers-and-buttons-on-your-screen) · [제작자 챕터 후보 07:50](https://www.youtube.com/watch?v=Xx8h7am9WK8&t=470s)

![Gun Game 전투장과 선택한 무기](https://static.allthings.how/wp-content/uploads/2026/12/snipe-for-animals-explain-christmas-event-including-things-n-7462464320-9.webp)

*이 화면은 Gun Game의 전투장이다. 사탕 지급 여부는 결과 화면과 잔액을 대조해야 한다.* [화면 출처](https://allthings.how/snipe-for-animals-christmas-event-guide-frost-machine-and-xmas-part-2/#christmas-event-timers-and-buttons-on-your-screen)

**플레이에서 확인할 것.** 타이머가 0이 되기 전부터 모드명·입장·결과까지 연속 기록한다. 패스 보상 수령을 미루고 입장 직전, 첫 처치, 승리·패배 결과, 복귀 직후의 사탕 잔액을 비교한다.

##### 크리스마스 패스

시간별·일일 퀘스트의 XP가 티어를 열고, 가이드상 유저가 사탕 등 티어 보상을 수령한다. 무료·프리미엄 트랙이 보고됐다. 사탕 상점에서 유저는 한정 알, 훈련·수입 부스트 또는 패스 XP를 고를 수 있다. [패스와 퀘스트](https://techwiser.com/snipe-for-animals-christmas-event-guide/) · [사탕 교환표](https://progameguides.com/roblox/complete-snipe-for-animals-christmas-update-guide/#where-to-spend-candy-canes-in-snipe-for-animals)

![크리스마스 패스의 지팡이 사탕 상점에서 알과 성장 부스트를 고르는 화면](https://progameguides.com/wp-content/uploads/2026/12/image-showing-the-Candy-Cane-Shop-in-Snipe-for-Animals.jpg?resize=1200%2C675)

*가이드 기준 사탕 3,000개로 한정 알 한 개나 10분짜리 두 배 훈련권 세 개를 살 수 있다.* [Pro Game Guides 사탕 상점과 교환표](https://progameguides.com/roblox/complete-snipe-for-animals-christmas-update-guide/#where-to-spend-candy-canes-in-snipe-for-animals)

**플레이에서 확인할 것.** 퀘스트 완료, XP 반영, 티어 해금, 보상 수령을 각각 기록한다. 사탕으로 XP를 교환한 뒤 새 티어에서 들어온 사탕을 따로 집계한다. 시간별·일일 갱신 기준 시각은 미확인이다.

**우리 게임에서 확인할 것.** 조준 중 바로 알리는 방식과 사격이나 포획이 끝난 뒤 알리는 방식을 비교한다. 입장 경로와 보상은 같게 두고 마감이 임박하면 양쪽 모두 즉시 알린다. 제시간에 참여하고 종료 후 60초 안에 일반 표적을 다시 쏜 유저의 비율을 본다. 알림을 보고 하던 일을 중단하거나, 이벤트 뒤 사냥에 돌아오지 않은 사람도 따로 센다.

참가만 늘고 복귀가 줄면 종료 화면에서 다음 목적지를 안내해 본다. 원작에서는 같은 서버에서 모드별 시작 시각을 두 번 이상 적고 다른 서버와 비교한다. 사탕은 시작 잔액에 확인한 보상을 더하고 지출을 빼서 종료 잔액과 맞춘다.

---

### A3. 유저 연령대와 커뮤니티 운영

*요청일 2027-01-02 · 질문: 미조사로 남은 유저 연령대, 커뮤니티 운영 부분도 분석해*

> **핵심 인사이트 · 이 질문의 결론** [해석] 가장 배울 만한 장면은 **게임이 내려간 날의 공지**다. 삭제가 아니라는 사실, 기록이 안전하다는 점, 복귀 시각은 모른다는 점, 나중에 줄 보상을 나눠 적었다. 평소 운영에서는 반대의 문제가 있다. 코드가 금방 닫히는데 언제 닫히는지가 밖으로 잘 전해지지 않는다.

#### 유저 연령대는 어디까지 알 수 있나

[확인] Roblox가 공개하는 나이 비율은 **플랫폼 전체** 값뿐이다. 게임별 비율은 제작자만 볼 수 있다.

| 연령대 | 비율 | 세대로 보면 |
|---|---:|---|
| 13세 미만 | 34% | 모두 알파세대 |
| 13~17세 | 37% | 13세는 알파세대, 14세부터 Z세대 |
| 18세 이상 | 29% | 30세까지 Z세대 |

[확인] 2026년 9월 30일까지 7일 동안 나이를 확인한 일일 이용자를 나눈 [회사 추정치](https://s27.q4cdn.com/984876518/files/content_files/Q3-2026-Earnings-Shareholder-Letter.pdf)다. 나이를 확인한 사람은 전체의 64%다. 세대는 2027년 1월의 나이로 나눴다. 이 비율을 이 게임의 비율로 옮겨 쓰면 안 된다.

[확인] 콘텐츠 등급은 Mild라 등급만 보면 5세부터 이용할 수 있다. 이 게임의 유저 나이를 직접 밝힌 자료는 찾지 못했다. [해석] 총으로 동물을 잡는 소재라 부모의 눈에는 등급보다 거칠게 보일 수 있다. 섬네일과 설명에서 포획한 동물을 키운다는 점을 먼저 보여 주는 안을 시험한다.

#### 소식이 닿는 곳

| 채널 | 규모 | 맡은 역할 |
|---|---:|---|
| [Roblox 그룹](https://www.roblox.com/communities/943135088/Marde-Studios) | 20,780,154명 | 공지 2건이 모두 12월 10일 접속 중단 대응이다. |
| 공식 이벤트 | 12월 19일 이후 4건 | 업데이트와 관리자 행사 알림을 신청받는다. |
| [공식으로 안내되는 Discord](https://discord.gg/snipe4animals) | 58,267명 | 코드와 평소 소식을 맡는 것으로 보인다. |
| [이름이 비슷한 Discord](https://discord.com/servers/1495367638820454480) | 5,085명 | 예측·알림 서버다. Dexerto가 공식으로 안내했다. |

[확인] 2026년 6월 30일부터 [외부 소셜 링크는 나이를 확인한 16세 이상에게만 보인다](https://devforum.roblox.com/t/roblox-kids-and-select-global-launch-upcoming-updates-to-eligibility-ads-manager-and-expedited-review/4685717). [해석] 그룹 회원이 2천만 명인데 코드는 Discord로 나간다. 어린 유저는 매체가 옮긴 늦은 목록에 기대게 된다.

#### 업데이트를 알리는 리듬

| 시작(한국 시각) | 행사 | 등록 시점 | 알림 신청 |
|---|---|---:|---:|
| 12월 19일(토) 22:00 | XMAS Part 2 + New Zone! | 7일 전 | 3,450,975 |
| 12월 25일(금) 22:00 | CHRISTMAS DAY! | 6일 전 | 2,592,260 |
| 12월 27일(일) 22:00 | Golden Week + AA! | 4일 전 | 860,914 |
| 1월 2일(토) 22:00 예정 | Old Year + New Zone! | 6일 전 | 1,579,335 |

[확인] 2026년 7월 이후 시작하는 [공식 이벤트 4건](https://apis.roblox.com/virtual-events/v1/universes/10776692342/virtual-events)을 조회했다. 시작일 간격의 중앙값은 6일, 등록 시점의 중앙값은 6일 전이다. 알림 신청은 1월 2일 오후 2시 무렵의 누적 값이며 실제 참여 인원이 아니다. [전체 기록](explorer.html#file-community-ops)

[확인] 네 행사 모두 한국 시각 밤 10시에 시작하도록 등록했다. 예고는 4~7일 전이었다. 1월 2일 행사는 조회한 시각에 아직 시작 전이라 신청이 더 늘 수 있다.

#### 코드와 보상

[관찰] 11월 30일부터 확인한 코드는 돈·훈련 2배 5분이나 뽑기 1회처럼 가볍다. 새해 코드 NEWYEAR는 [24시간만 열렸다고 전해지는데](https://timesaver.gg/blog/snipe-for-animals-codes), 매체 두 곳은 끝난 뒤에도 쓸 수 있다고 적었다. 그룹 가입과 좋아요를 마치면 10분 동안 돈과 사거리가 2배가 된다는 [안내](https://www.gamsgo.com/blog/snipe-for-animals-codes)도 있다. 가입 보상이 다시 접속하게 하는지는 확인할 자료가 없다.

#### 문제가 생겼을 때

| 시점 | 일어난 일과 대응 | 배울 점 |
|---|---|---|
| 12월 11일 02:32 | [그룹 공지](https://www.roblox.com/communities/943135088/Marde-Studios)로 Roblox 심사 때문에 내려갔으며 삭제가 아니고 기록은 남아 있다고 알렸다. 복귀 시각은 모른다고 적었다. | 아는 것, 모르는 것, 보상 계획을 나눈다. |
| 12월 11일 04:36 | 복귀를 알리면서 약속한 관리자 행사를 바로 열었다. | 사과 대신 약속을 지킨 행동을 보여 줬다. |

두 시각은 한국 시각이다. 2시간 4분은 두 공지 사이의 간격이며 전체 중단 시간이 아니다. 동접 기록으로 본 중단 범위는 [A4. 동접 추이와 접속 중단, 숏폼 확산](#a4-동접-추이와-접속-중단-숏폼-확산)에 있다.

#### 우리 게임에 적용한다면

| 결정 | 만들 것과 판단 기준 |
|---|---|
| 먼저 만들 것 | 장애 공지 틀. 상황, 기록 보존 여부, 모르는 것, 다음 안내 시각을 채운다. 복귀 첫날 돌아온 기존 유저 비율을 본다. |
| 비교 실험할 것 | 코드를 Discord에만 올릴 때와 그룹·게임 안에도 올릴 때. 나이 확인 여부별 사용률을 비교한다. |
| 보류할 것 | 24시간짜리 코드. 게임 안에 남은 시간을 보여 줄 수 있을 때 쓴다. |

---

### A4. 동접 추이와 접속 중단, 숏폼 확산

*요청일 2027-01-02 · 질문: 지금 미조사 있음으로 나오는 것들 모두 전수조사 별도 세션으로 시작해*

> **핵심 인사이트 · 이 질문의 결론** [해석] 밤 10시 행사는 열릴 때마다 사람을 평소의 네 배쯤 불러 모은다. 하지만 두 시간이면 대부분 돌아간다. **12월 말에 줄어든 것은 행사의 힘보다 평소에 머무는 사람 수다.** 숏폼에서는 희귀 동물이 공개되는 순간이 퍼졌고, 조회수가 가장 높은 네 편은 꾸며 낸 것으로 보이는 이야기였다.

#### 평소 인원과 행사 인원

| 기간(UTC) | 평균 동접 |
|---|---:|
| 11월 28일~12월 4일 | 60,834 |
| 12월 5일~11일 | 173,133 |
| 12월 12일~18일 | 197,390 |
| 12월 19일~25일 | 187,080 |
| 12월 26일~1월 1일 | 108,502 |

[관찰] [Maven](https://rblxmaven.com/games/10776692342)의 30분 표본을 6시간 간격으로 골라 평균을 냈다. 마지막 주는 직전 주보다 42% 적다. 관측 기간 최고는 12월 12일 22시 30분(한국 시각)의 **1,165,050명**이다. [월·주·일별 기록](explorer.html#file-player-trend)

| 행사 시작(한국 시각 22:00) | 시작 전 | 30분 뒤 | 배수 | 2시간 뒤 |
|---|---:|---:|---:|---:|
| 12월 5일 | 231,484 | 862,283 | 3.7 | 219,419 |
| 12월 12일 | 284,129 | 1,165,050 | 4.1 | 289,117 |
| 12월 19일 | 241,779 | 1,118,522 | 4.6 | 306,427 |
| 12월 25일 | 144,011 | 554,226 | 3.8 | 159,336 |
| 12월 27일 | 129,305 | 524,876 | 4.1 | 168,303 |

[관찰] 시작 전은 행사 3시간 전부터 1시간 전까지의 평균이다. 행사마다 관리자 행사나 새 지역이 함께 열려 어느 쪽이 사람을 불렀는지는 나눌 수 없다. [날짜별 업데이트](explorer.html#file-update-log)

[해석] 시작 시각에 맞춰 들어올 이유는 충분하다. 행사가 끝난 뒤 이어서 할 일이 약하다. 행사에서 얻은 동물을 키우거나 다음 지역을 여는 목표를 바로 이어 주고, 두 시간 뒤에도 남아 있는 비율을 본다.

#### 12월 10일 접속 중단

| 한국 시각 | 확인한 일 |
|---|---|
| 12월 10일 19:00 | [관찰] 마지막 정상 표본. 168,843명 |
| 12월 11일 02:32 | [확인] 첫 공지. Roblox 심사로 잠시 내려갔으며 업데이트, 사냥과 동물 소재, 저작권 때문은 아니라고 밝혔다. |
| 12월 11일 04:30 | [관찰] 다시 잡힌 첫 표본. 43,524명 |
| 12월 11일 04:36 | [확인] 복귀 공지. 관리자 행사를 바로 열었다. |
| 12월 11일 05:00 | [관찰] 114,078명 |

[관찰] 두 표본 사이가 9시간 30분이므로 중단은 **이보다 길지 않았다.** [Rolimon’s](https://www.rolimons.com/game/134649509355224)에도 같은 시간대 표본이 비어 있다. 정확히 내려간 시각은 [미확인]이다. [그룹 공지](https://groups.roblox.com/v1/groups/943135088/announcements)

[해석] 이유를 말할 수 없더라도 소문이 될 만한 원인을 하나씩 부정한 점이 좋다. 유저가 걱정하는 것은 위반 항목보다 게임이 사라지는지, 기록이 남는지다.

#### 코드와 부정행위 안내

[관찰] 공식 Discord 공지는 [KodeGG가 요약해 옮긴 기록](https://kodegg.com/en/roblox/snipe-for-animals/)으로 확인했다. NEWYEAR는 Mystery Egg 1개를 주고 1월 2일 01시 15분(한국 시각)까지 24시간만 열렸다. 100KCCU는 한 시간 만에 닫혔다. TIMELESS, GOLDENWEEK와 CANDYCANES에는 종료 시각이 적혀 있지 않았다.

[관찰] 12월 16일에는 스크립트를 쓰면 [24시간에서 1주까지 차단한다고 알렸다](https://kodegg.com/en/roblox/snipe-for-animals/updates/). 매크로와 자동 클릭은 계속 허용했다. [해석] 훈련이 반복 클릭이라 허용선을 함께 적은 점이 중요하다. 금지하는 것만 알리면 자동 클릭을 쓰던 유저까지 불안해진다.

#### 숏폼에서 퍼진 장면

| 장면 | 영상 | 조회 합계 | 판단 |
|---|---:|---:|---|
| 비밀 터널 이야기 | 4편 | 3,264,556 | 게임 화면에 꾸민 장면을 섞은 것으로 보인다. |
| 희귀 동물 공개와 새 공략 | 8편 | 1,019,423 | 실제 플레이 장면이다. |

[관찰] YouTube 영어 검색 상위 25건에서 조회수가 높은 12편의 정지 화면을 읽었다. 터널 이야기는 평범한 사냥으로 시작한다. 며칠 뒤라는 카드가 나오고, 다른 캐릭터가 특정한 말을 채팅에 치면 벽이 열린다. 따라 한 주인공은 통로를 지나 희귀 동물을 잡는다. [조회수 1위](https://www.youtube.com/shorts/u1zZxgNd450) · [같은 형식](https://www.youtube.com/shorts/7lpzxVnGnWg)

[추정] 세 편이 같은 순서를 밟고, 네 편의 설명글은 모두 다른 게임을 소개하는 같은 문구다. 공식 설명과 업데이트 기록에도 이런 터널이 없다. 실제 기능으로 세지 않는다.

[관찰] 실제 플레이 영상은 대부분 순서가 같다. 총을 허공에 겨누고, 주사위로 행운 배수가 뜨고, 알이 몇 단계로 커진 뒤 이름과 수입이 나온다. 가장 많이 본 [33초 영상](https://www.youtube.com/shorts/39Rfr9hSLQg)은 39만 회다. [영상별 기록](explorer.html#file-shorts)

[해석] 크기가 한 단계씩 커지는 동안은 결과를 몰라 계속 보게 된다. 소리를 꺼도 무엇이 좋아졌는지 읽힌다. 터널 이야기가 퍼진 것은 숨은 장소를 찾고 싶은 마음이 크다는 신호로만 본다.

#### 우리 게임에 적용한다면

| 결정 | 만들 것과 판단 기준 |
|---|---|
| 먼저 만들 것 | 결과가 몇 단계로 커지며 공개되는 연출. 30초 안에 시작과 결과가 모두 담기는지, 본 사람이 한 번 더 뽑는지 본다. |
| 비교 실험할 것 | 행사 끝에 다음 목표를 바로 주는 경우와 그냥 끝내는 경우. 시작 두 시간 뒤 남은 비율을 비교한다. |
| 보류할 것 | 숨은 통로. 영상에서 인기가 있다는 이유만으로 만들지 않는다. 기존 지역에 작은 비밀 하나를 두고 찾는 사람이 있는지 먼저 본다. |

---

## Reference

- **범위.** 2026년 12월 14일 기준 공개 게임 설명, 팬 위키, 가이드의 게재 화면, 공개 영상 설명과 2차 장면 분석을 대조했다. 원작 클라이언트에서 플레이하거나 영상 원본을 연속 재생해 확인하지는 못했다. 링크에 붙인 시각은 해당 장면을 찾아볼 위치다. [Roblox 공식 게임](https://www.roblox.com/games/134649509355224/Snipe-For-Animals) · [PlaySurge 분석 방법](https://playsurge.gg/breakdowns/snipe-for-animals#how-this-breakdown-was-made)
- **겨울과 크리스마스.** 눈보라와 서리 조각은 겨울 콘텐츠, 아레나와 사탕 상점은 크리스마스 콘텐츠다. 팬 자료는 눈보라와 냉동 장치 기간을 12월 19일까지, 크리스마스 패스를 12월 27일까지로 안내한다. 이벤트별 종료 범위와 정확한 서버 시각은 인게임 타이머로 확인한다. [겨울 업데이트](https://snipeforanimals.app/updates) · [크리스마스 업데이트](https://snipeforanimalsdb.wiki/christmas-update)
- **수치가 갈리는 곳.** Forest는 가이드의 사거리 25와 영상 분석의 약 100 도달 사례가 섞여 있다. 하나의 해금 조건으로 합치기 전에 같은 위치에서 사거리 경고·명중·동물 등록을 따로 찍는다. 기본 더미 비용, 총기와 유료 상품 가격, 서리 변이 배율도 자료가 엇갈려 확정값으로 쓰지 않았다. [초반 지역 가이드](https://newgame.co.jp/metaverse/en/roblox/134649509355224/snipe-for-animals/guide/) · [진행 장면 분석](https://playsurge.gg/breakdowns/snipe-for-animals#progression) · [서리 변이 자료 비교](https://www.snipeforanimals.net/winter-update)
- **이미지.** 본문의 스크린샷은 각 캡션에 적은 공개 가이드에서 연결했다. 출처마다 촬영 시점과 장비가 다를 수 있다. 원본 3D 파일과 순위표의 검증된 스냅샷은 확보하지 못했다.

![우리 근처 Frost Machine과 판매대](https://static.allthings.how/wp-content/uploads/2026/12/snipe-for-animals-explain-christmas-event-including-things-n-7462464320.webp)

*겨울 업데이트에서 추가된 냉동 장치. 서리 조각으로 보유 동물의 변이를 시도하는 곳이다.* [화면 출처](https://allthings.how/snipe-for-animals-christmas-event-guide-frost-machine-and-xmas-part-2/#how-to-freeze-animals-with-the-frost-machine)

### 근거와 범위

- **[관측] 공개 문서 직접 확인.** Roblox 페이지에서 Marde Studios와 사냥·우리 수입·총기 구매·더미 훈련·새 지역 도달의 기능 설명을 확인했다. 실제 게임 플레이의 직접 관측은 확보하지 못했다. 이번 웹 응답의 실행 중인 경험 없음 문구만으로 서비스 상태를 판정할 수 없다. [Roblox 공식 페이지](https://www.roblox.com/games/134649509355224/Snipe-For-Animals)
- **[2차] 영상 분석·가이드·팬 데이터.** PM의 공통 후보는 MicoSoup의 25분 10초 영상이다. 원본 재생에 접근할 수 없어 잠정 기준으로 유지했다. 첫 접속 포함 여부, 초반 연속성·편집·배속, 유료 효과와 게임 원음은 미확인이다. MicoSoup의 **00:50**은 팬 가이드가 인용한 우리 옆 표지의 탐색 지점이다. 나머지 표의 시각은 별도 Robux 챌린지에 대한 PlaySurge의 12월 4일 AI 기반 기록이다. 초반 유료 효과 적용 여부가 불명확해 무구매 진행 시간 산정에서 제외했다. 두 영상은 독립된 시간축을 갖는다. [MicoSoup 00:50](https://www.youtube.com/watch?v=kicP2V-zU-A&t=50s) · [초반 가이드](https://snipeforanimals.org/how-to-play/) · [챌린지 원본](https://www.youtube.com/watch?v=Gwx6PQn4qyk) · [PlaySurge 방법](https://playsurge.gg/breakdowns/snipe-for-animals#how-this-breakdown-was-made)
- **[추론]** 아래의 공간 배치 의도, 연출 효과, 성장 병목과 구매 동기는 설계 해석이다. **[미확인]** 표시된 항목에는 원본 프레임·실측·계정별 상점 등 판정에 필요한 근거가 없다. 12월 2일 가이드, 4일 분석, 10일 팬 상점, 12일 Christmas Update 반영 팬 DB는 시점이 다르다. 촬영 빌드, 플랫폼, 계정 지역, 이벤트 및 활성 효과를 맞춘 비교가 남아 있다. [화면 가이드](https://allthings.how/snipe-for-animals-guide-how-luck-rolls-and-range-training-work/) · [팬 상점](https://snipeforanimals.app/shop) · [팬 DB 업데이트 기록](https://snipeforanimalsdb.wiki/updates-and-passes)
- Discord는 공개 초대 링크 범위에 한정했고 내부 채널을 열람하지 못했다. Reddit 글은 접속·복원 실험의 재현 후보로만 사용했다. Adopt Me 위키는 다른 게임을 다루므로 이번 근거에 포함하지 않았다. 이 절을 조사한 12월 14일에는 쇼츠·틱톡에서 채택한 장면이 없었고, 쇼츠는 A4에서 다시 조사했다. [Discord 공개 초대](https://discord.com/invite/sS3RrxhbMz) · [Reddit 제보](https://www.reddit.com/r/roblox/comments/1yhftxp/snipe_for_animals_gone/)

### 내부 인계 자료

대시보드의 product-teardown-lab 작업 보드에서 PM 범위 보고와 각 역할의 결과를 확인할 수 있다. 비주얼·공간 디자이너의 후속 작업에서 찾은 사격로, 부화, Savanna 훈련 HUD, 상점 카운터 화면을 본문에 반영했다. 원본 3D 파일에서 검증한 스냅샷은 확보하지 못했다.

### A1의 근거

- **문서 범위.** 승인 보고서 `reports/pm-488a3438-371b-49b7-b879-c03ab6a580f9.md`를 (1)로 두고 6절 네 실험을 보강했다. `prompts/01-executive-report-standard.md`와 `prompts/02-role-instructions.md`를 적용했다. 새 문서는 장면 링크와 비교표를 함께 검토할 수 있도록 Markdown으로 제출한다. 작업 환경의 저장소는 읽기 전용이어서 승인본은 수정하지 않았으며, 새 파일을 저장소 경로에 직접 쓰는 대신 워크스페이스의 구조화된 Markdown 저장 형식으로 제출한다.
- **공개 근거 범위 · 2026년 12월 14일.** 이번 조사에서 확인한 것은 공개 분석·가이드 본문과 게재 이미지 참조다. 원작 클라이언트 실측과 영상 원본 연속 재생은 수행하지 못했다. 공통 풀플레이 후보의 편집, 원음, 초반 연속성, 유료 사용 여부도 미확인이다. 초반 시각은 구매가 포함된 별도 챌린지의 2차 탐색 지점이다. 영상 음악과 게임 소리를 구별할 수 있는 근거가 확보되기 전에는 소리 연출을 판단에 쓰지 않는다. [공식 게임](https://www.roblox.com/games/134649509355224/Snipe-For-Animals) · [공통 풀플레이 후보](https://www.youtube.com/watch?v=kicP2V-zU-A) · [PlaySurge 분석 방법](https://playsurge.gg/breakdowns/snipe-for-animals#how-this-breakdown-was-made)
- **버전·표본 한계.** 12월 초 챌린지와 12월 크리스마스 자료는 시점이 다르다. 원작 녹화마다 날짜·서버·업데이트 표시·플랫폼·지역·계정 상태·장비·부스트 여부를 기록한다. 이번 자료로는 Forest 임계값, 첫 잔액 증가 시점, 순위 갱신 주기, Gun Game 사탕 지급 및 시작 간격, 일반 유저 반응을 확정할 수 없다. 구매 가격·확률·전환·매출을 추정하지 않았다. [공개 업데이트 기록](https://snipeforanimalsdb.wiki/updates-and-passes) · [크리스마스 가이드](https://progameguides.com/roblox/complete-snipe-for-animals-christmas-update-guide/)
- **이미지 검토.** 승인본의 관련 이미지 네 장을 원래 HTTPS 주소와 캡션 근거로 직접 삽입했다. Pro Game Guides의 포털·상점은 이번에 원문에서 이미지 참조를 다시 확인했다. AllThingsHow의 우리·훈련 이미지 두 장은 승인본에서 계승했으며 CDN 원본 재조회와 대시보드 렌더링은 확인하지 못했다. 나머지 승인본 이미지는 (1)에 두었다. 후속 판단에 필요한 장면 중 조준·훈련 전환은 타임코드, 순위와 이벤트 차이는 비교표로 보완했다. [우리 화면 출처](https://allthings.how/snipe-for-animals-guide-how-luck-rolls-and-range-training-work/) · [훈련 화면 출처](https://allthings.how/snipe-for-animals-starter-guide-savanna-to-desert/) · [포털·상점 화면 출처](https://progameguides.com/roblox/complete-snipe-for-animals-christmas-update-guide/)

### A2의 근거

- **조사 범위.** (1)에서 제시한 네 가지 질문을 비주얼·공간, BM·밸런스, 게임 연출 관점에서 다시 살폈다. 각 역할의 원문은 대시보드 작업 결과에서 볼 수 있다. 60초와 5분은 우리 게임에서 비교하기 위해 정한 기준이다.
- **공통 영상 판정 · 2026년 12월 14일.** 공통 후보는 원본 연속 재생에 접근하지 못해 초반 연속성·편집·유료 사용·원음을 확인할 수 없었다. 기준 풀플레이 지정은 보류했다. 00:26~06:35의 인용 시각은 유료 구매가 포함된 챌린지에 대한 PlaySurge의 AI 기반 2차 분석을 장면 탐색에 사용한 것이다. 07:50은 제작자 챕터다. 게임 카메라와 편집 컷·줌, 게임 음향과 제작자 음악·효과음 구분이 미확인이다. [공통 풀플레이 후보](https://www.youtube.com/watch?v=kicP2V-zU-A) · [공개 챌린지](https://www.youtube.com/watch?v=Gwx6PQn4qyk) · [PlaySurge 분석 방법](https://playsurge.gg/breakdowns/snipe-for-animals#how-this-breakdown-was-made) · [시즌 챕터](https://www.youtube.com/watch?v=Xx8h7am9WK8&t=470s)
- **화면 근거.** 기존 (2)의 스크린샷 5장에 비주얼·연출 분석의 단축 슬롯, 훈련 종료 버튼, 눈보라 배너를 추가했다. 정지 화면은 각 가이드의 캡션과 함께 해석했다. 검증된 원본 3D 스냅샷은 확보하지 못했다. [신규 화면 출처](https://allthings.how/snipe-for-animals-guide-rarities-sizes-and-mutations/) · [시즌 이미지 출처](https://progameguides.com/roblox/complete-snipe-for-animals-christmas-update-guide/)
- **원작 실측과 자료 범위.** 공식 웹에서 작품·제작자·기본 루프를 확인했다. 클라이언트 신규 세션과 시즌 연속 실측은 확보되지 않았다. 웹 가용성 표시와 Reddit 문의의 원인은 미확인이다. Discord 검토 범위는 공개 초대 페이지이며, Adopt Me! 위키는 별도 작품 자료다. 11월 가이드·12월 초 챌린지·12월 시즌 스크린샷의 빌드와 계정 진행도가 다를 수 있다. 플랫폼·지역·계정별 UI와 실제 가격, 확률 분포, 구매 전환율·매출은 확정할 수 없다. 다음 원작 세션은 빌드·서버·UTC와 현지 시각·기기와 입력 방식·계정 진행도·장비·부스트를 남기고, 초반은 기본 장비와 빈 우리에서 시작한다. [Roblox 공식 게임](https://www.roblox.com/games/134649509355224/Snipe-For-Animals) · [Marde Studios](https://www.roblox.com/communities/943135088/Marde-Studios) · [팬 DB 업데이트](https://snipeforanimalsdb.wiki/updates-and-passes) · [Discord 공개 초대](https://discord.com/invite/sS3RrxhbMz) · [Reddit 공개 스레드](https://www.reddit.com/r/roblox/comments/1yhftxp/snipe_for_animals_gone/)

![우리 근처 Frost Machine과 판매대](https://static.allthings.how/wp-content/uploads/2026/12/snipe-for-animals-explain-christmas-event-including-things-n-7462464320.webp)

*판매대 옆 냉동 장치에서 눈보라 때 모은 서리 조각을 쓴다.* [화면 출처](https://allthings.how/snipe-for-animals-christmas-event-guide-frost-machine-and-xmas-part-2/#how-to-freeze-animals-with-the-frost-machine)

**추가 분석 A3**의 조사일은 2027년 1월 2일이다. 그룹 회원과 행사는 오후 2시 무렵 Roblox 공개 API에서, Discord 인원은 초대 정보에서 읽었다. 서버에 들어가거나 코드를 입력하지는 않았다. X 게시물과 로그인이 필요한 공식 링크는 확인하지 못했다. 항목별 출처와 한계는 [연령대와 커뮤니티 운영 자료](explorer.html#file-community-ops)에 있다.

**추가 분석 A4**의 조사일은 2027년 1월 2일이다. 동접과 방문, 평가는 Roblox 공개 API에서, 추이는 Maven의 30분 표본에서 읽고 Rolimon’s, RoCensus와 대조했다. Maven 기록은 11월 28일부터 있어 출시 첫 2주의 동접은 빠져 있다. 쇼츠는 검색 상위 25건 중 12편을 약 1초 간격의 정지 화면으로 읽었다. 소리는 듣지 않았고 검색 순서는 지역과 시점에 따라 달라진다. Discord 공지는 중계 사이트의 요약이며 서버에는 들어가지 않았다.
