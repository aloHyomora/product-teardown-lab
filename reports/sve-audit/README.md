# +1 Speed Vehicle Evolve 조사 자료

[보고서 열기](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/sve-audit/report.html) · [PM 원문](../pm-5e6201ea-8bd2-44b1-97a7-107a1b2896da.md) · [검증 기록](QA.md) · [사진으로 보는 탈것](https://xreal-mafia-tbd.github.io/product-teardown-lab/reports/sve-audit/vehicles.html)

2026년 12월 30일 KST 기준이다. PM 원문을 고치면 배포할 때 웹 보고서가 공통 화면으로 다시 만들어진다. 예전 주소는 [render.py](render.py)가 유지한다.

## 화면과 계산

- [R](read-R.csv) · [F](read-F.csv) · [S](read-S.csv) · [D](read-D.csv)는 영상별 재판독 기록이다. 재생 초를 같은 영상 안의 식별자로 쓴다. 구간을 건너뛰는 편집이 있어 재생 초 간격을 실제 플레이 시간으로 사용할 수 없다. 링크에서 표시되는 프레임은 재생 환경에 따라 조금 달라질 수 있다.
- [선행 시점 76개 비교](delta-76.csv)와 [주장별 재판정](prior-review.csv)은 표시 차이와 결론 수정을 구분한다. [본문 이미지 원장](images.csv)은 로컬 경로·크기·화면 출처를 제공한다. 사진 원본은 각 영상 제작자에게 귀속된다. [외부 링크 상태](links.csv)는 당시 응답이다.
- [속도 설정 잔차](walk.csv)와 [레벨별 분모](levels.csv)를 나눴다. RF는 두 영상에 공통으로 맞는 구간, S2는 S 10분 46초부터 다시 나눈 구간이다. D의 상한으로 추정한 환생수는 (상한−25)/15다. RF의 0은 기준식의 가정이다. 빈 관찰값과 모형값을 구분한다. MAX는 다른 화면의 상한과 대조한 추정치다. D910·D920은 원장 외 보충 장면이다. K와 M은 천과 백만 단위이며 축약 표기의 잔차는 서버 원값의 오차를 뜻하지 않는다.
- [탈것 13종](vehicles.csv) · [온보딩](onboarding.csv) · [보존 행렬](reset.csv) · [성장 구조](ABC.csv) · [개발 평가](systems.csv) · [비교 실험](experiments.csv)은 본문 표에서 추출했다. 영상 시각은 본문의 링크로 확인할 수 있다.

## 공식 자료와 담당자 기록

[80제품 대조](bm-audit.csv) · [대상과 비교작 14종](market-peers.csv) · [공식 응답 및 제작자 사이트 발췌](raw/)

raw의 bm-passes와 bm-products는 판매 목록이다. bm-icons와 bm-sve는 공식 이미지 자료다. market-games와 market-extra는 게임 정보, market-votes와 market-extra-votes는 투표, market-group은 그룹, market-portfolio는 제작자 사이트에서 조사한 값이다. badges는 공식 배지 목록이다. CSV의 복수 시점 열은 같은 시점의 값끼리 비교한다.

독립 작업 기록은 [기획](game.md), [공간](visual.md), [연출](direction.md), [BM](bm.md), [시장](market.md), [QA](qa-independent.md)에서 볼 수 있다. game-levels.csv, game-states.csv, bm-checks.csv와 초기 담당자 메모에는 선행 전사를 전제로 계산한 내용이 남아 있다. 충돌하는 경우 최종 보고서와 재판독 원장, QA의 수정 기록을 우선한다. 선행 원본을 참조하는 일부 메모는 기존 저장소의 speed-vehicle-evolve-20261230 폴더를 이용한다.

## 검토 화면

[저장 결과](dashboard.json) · [브라우저 검사](view-check.json) · [파란 카드](review-card.png) · [본문](review-view.png)

[로컬 대시보드](http://127.0.0.1:4174/)는 이 PC에서 프로세스가 실행되는 동안 이용할 수 있다. 임시 폴더의 별도 작업 공간이 삭제되면 대시보드 기록이 사라질 수 있다. 저장소의 보고서와 이 폴더는 독립적으로 읽을 수 있다. 대시보드 소스는 [Codex-Multi-Agent-Workspace](https://github.com/aloHyomora/Codex-Multi-Agent-Workspace/tree/bfd8907d88d034040be64e1fba4d681c4d5e05db)다.

브라우저를 닫은 뒤에도 서버가 실행 중이면 같은 주소를 다시 열 수 있다. 프로세스가 종료됐고 임시 설치 폴더와 상태가 남아 있으면 다음 PowerShell 명령으로 이 검토 화면을 다시 시작할 수 있다.

```powershell
$workspace = Join-Path $env:LOCALAPPDATA 'Temp\sve-review-workspace'
$node = Join-Path $workspace 'node_modules\node-win-x64\bin\node.exe'
if ((Test-Path -LiteralPath (Join-Path $workspace '.workspace-state')) -and
    (Test-Path -LiteralPath $node) -and
    -not (Get-NetTCPConnection -LocalPort 4174 -State Listen -ErrorAction SilentlyContinue)) {
    $env:WORKSPACE_STATE = Join-Path $workspace '.workspace-state'
    $env:WORKSPACE_PORT = '4174'
    Start-Process -WindowStyle Hidden -WorkingDirectory $workspace -FilePath $node -ArgumentList 'src/dashboard.ts'
}
```
