# 역기획 완료와 GitHub Pages 배포

이 저장소에서 새 역기획이나 기존 보고서 개정을 완료하면 **원본과 관련 자료를 GitHub `main`에 반영하고 GitHub Pages 자동 배포까지 확인한다.** 어느 PC에서 작업하든 동일하게 적용한다. 사용자가 초안, 로컬 작업 또는 공개 보류를 요청한 경우에는 그 범위를 따른다.

## 작업 시작

- `git status -sb`, `git remote -v`, `git fetch origin main`으로 작업 트리와 [원격 저장소](https://github.com/aloHyomora/product-teardown-lab)를 확인한다. 다른 PC에서 반영한 변경을 먼저 통합한다. 로컬 변경이나 미추적 원고를 덮어쓰지 않는다.
- [보고서 기준](prompts/01-executive-report-standard.md)과 [역할별 조사 및 QA 절차](prompts/02-role-instructions.md)를 참고한다. 기존 게임을 개정할 때는 원래의 경로와 공개 주소를 유지한다.

## 자동 등록 형식

- 새 게임은 `reports/<게임명>/report.md`에 `# 게임 이름`으로 시작하는 원고를 둔다. 폴더 이름에는 공백 대신 하이픈을 쓴다. 사진은 `images/`, 머리글과 열 수가 일치하는 UTF-8 CSV는 `data/`에 두고 상대 경로로 연결한다.
- 완성된 웹 보고서는 같은 폴더의 `report.html`을 사용한다. HTML과 Markdown이 함께 있으면 HTML이 우선하므로 수정 내용을 두 파일에 반영한다. `explorer.html`이 있으면 함께 갱신한다. 없으면 빌드가 본문과 표, 출처, CSV에서 탐색기를 생성한다.
- 기존 PM 단일 원고는 `reports/pm-<id>.md`의 첫 줄에 `# 제목`을 쓴다. 같은 보고서를 두 형식으로 중복 등록하지 않는다. 기존 세 게임의 맞춤 처리와 파일 규칙은 [배포 안내](pages/README.md)를 따른다.
- 새 초안은 게임 폴더에 `.draft`를 두거나 PM 원고 제목에 `초안`을 표시한다. 완료 시 해당 표시를 제거한다. 이 표시는 Pages 목록에서만 제외한다. 공개 저장소에 비공개 자료, 인증 정보, 개인 PC 경로나 미완성 메모를 올리지 않는다.

## GitHub 반영과 완료 확인

1. [로컬 검증 절차](pages/README.md#로컬에서-확인하기)에 따라 테스트와 빌드를 실행한다. 생성된 목록에서 해당 게임이 한 번만 표시되는지, 본문과 이미지, 탐색기 검색 및 연결 자료가 열리는지 확인한다.
2. 이번 작업의 원고와 필요한 파일만 경로를 지정해 스테이징한다. `git diff --cached --stat`과 `git diff --cached --check`로 누락과 무관한 변경을 점검한다. 임시 빌드 폴더와 다른 작업의 파일은 제외한다.
3. 커밋을 `origin/main`에 푸시하거나 저장소의 PR 절차로 병합한다. 다른 PC에서 먼저 푸시했다면 최신 변경을 통합하고 다시 검증한다. 강제 푸시는 하지 않는다.
4. `main` 갱신으로 [Pages 워크플로](.github/workflows/pages.yml)가 자동 실행된다. 별도 배포 요청을 기다리거나 `gh-pages`에 직접 푸시하지 않는다. [Actions 실행 기록](https://github.com/aloHyomora/product-teardown-lab/actions/workflows/pages.yml)에서 빌드와 배포 결과를 확인한다. 실패하면 원인을 수정하고 다시 검증한다.
5. [공개 커밋](https://alohyomora.github.io/product-teardown-lab/revision.txt)이 해당 변경을 포함한 최신 `main`과 일치하는지 대조한다. [공개 목록](https://alohyomora.github.io/product-teardown-lab/)에서 로그인과 다운로드 없이 웹 보고서와 데이터 탐색기가 열리는지 확인한다.
6. 사용자에게 공개 보고서와 탐색기 주소, 반영 커밋 및 배포 확인 결과를 전달한다. 권한이나 실행 오류로 막혔다면 GitHub 반영과 실제 공개 중 어디까지 완료됐는지 구분해 알린다.
