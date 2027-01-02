# 역기획 보고서 자동 배포

[전체 보고서](https://xreal-mafia-tbd.github.io/product-teardown-lab/)는 `main`에 푸시하거나 PR을 병합하면 [GitHub Actions](https://github.com/XREAL-Mafia-TBD/product-teardown-lab/actions/workflows/pages.yml)가 갱신한다. [배포된 커밋](https://xreal-mafia-tbd.github.io/product-teardown-lab/revision.txt)은 공개 사이트에서 확인할 수 있다.

## 새 게임 추가

AI로 조사부터 시작한다면 [역기획 Skill](../.agents/skills/teardown/SKILL.md)을 쓴다. 폴더와 원고 뼈대, 공식 수치 CSV까지 만들어 준다. 아래는 원고를 직접 올릴 때의 규칙이다.

`reports/<게임명>/report.md`에 제목과 본문을 작성해서 `main`에 올린다. 폴더 이름은 주소가 되므로 공백 대신 하이픈을 권장한다. 빌드가 게임 목록, 보고서 수와 탐색기 링크를 갱신한다. 별도 목록 편집이나 배포 명령은 필요 없다.

```text
reports/my-game/
  report.md
  data/
    items.csv
  images/
    first-play.webp
```

- **목차는 [보고서 표준 양식](../prompts/03-report-template.md)을 따른다.** [검사](standard.py)가 빠진 절, 순서, 추가 분석의 구분선과 요청일을 확인하고 어긋나면 배포를 멈춘다. 모든 웹 보고서가 같은 화면과 같은 절 제목을 쓰는지 마지막에 한 번 더 대조한다.
- Markdown은 첫 줄에 `# 게임 이름`을 쓰고 본문에 `![첫 플레이](images/first-play.webp)`처럼 상대 경로로 이미지를 연결한다. 첫 문단과 `cover.jpg` 등 표지 이미지 또는 첫 로컬 이미지를 목록에 사용한다.
- 기존 PM 형식인 `reports/pm-<id>.md`도 첫 줄이 `# 제목`이면 자동으로 추가한다. 공용 이미지는 `images/파일명`으로 연결한다. 같은 보고서를 두 형식에 중복 등록하지 않는다.
- **화면은 모든 보고서가 같다.** 왼쪽 목차에는 절마다 `###` 소제목이 번호 없이 이어지고, 본문 디자인은 [공통 스타일](lab.css)과 [공통 스크립트](reader.js)가 맡는다. 원본 폴더에 `report.html`을 두면 빌드가 멈춘다.
- 그래프나 계산기 같은 전용 기능은 같은 폴더의 `render.py`에 `article()` 함수로 둔다. 본문 트리, `<head>`에 더할 태그, 페이지 끝에 더할 태그를 차례로 돌려주면 빌더가 공통 화면 안에 넣는다. [One Armed Drivers](../reports/one-armed-drivers/render.py)를 참고한다. 전용 스타일은 그 기능에만 적용한다.
- 웹 전용 파일은 같은 폴더와 `assets`, `data`, `images`, `figures`, `output`, `css`, `js`, `fonts` 아래에 둔다. 브라우저에서 직접 열 수 있는 상대 경로를 쓴다.
- `explorer.html`이 있으면 그대로 게시한다. 없으면 보고서의 표, 문단, 외부 출처 및 게임 폴더 바로 아래와 `data/`의 UTF-8 CSV에서 검색·정렬 가능한 탐색기를 만든다. CSV에 머리글을 넣고 열 수를 맞춘다. 본문에서는 `explorer.html#file-<CSV 파일 이름>`으로 연결한다.
- 작업 중에는 게임 폴더에 `.draft` 파일을 두거나 폴더 이름을 `_`로 시작한다. PM 단일 원고는 제목에 `초안`을 넣는다. 이 표시는 Pages 목록에서만 제외하며 공개 저장소에 푸시한 파일은 GitHub에서 볼 수 있다.

Road to Area 51, +1 Speed Vehicle Evolve, +1 Speed Keyboard Escape, One Armed Drivers는 각 폴더의 `render.py`로 전용 기능과 예전 주소를 더한다. 원고를 고치면 웹 보고서는 배포할 때 자동으로 갱신된다. 전용 `explorer.html`은 저장소에 있는 파일을 그대로 쓰므로 자료를 바꿨다면 함께 갱신한다. Keyboard Escape와 One Armed Drivers는 `render.py`를 실행하고, Road to Area 51은 파일 안의 자료를 직접 고친다.

Snipe For Animals는 `reports/snipe-for-animals/report.md` 한 편으로 합쳤다. 이전 주소 `integrated.html`, `followup.html`, `final.html`은 해당 부분으로 이동시킨다. 합치기 전의 `pm-*.md` 네 편은 기록으로 남기며 사이트에는 싣지 않는다.

## 오류 확인과 재배포

[워크플로](../.github/workflows/pages.yml)는 테스트와 내부 링크 검사를 통과한 결과물만 배포한다. 실패하면 직전 공개본이 유지된다. Actions의 실패 단계에서 파일명과 원인을 확인해 수정한 뒤 다시 푸시한다. 일시적인 실행 장애는 Actions에서 `Run workflow`로 `main`을 선택해 재시도할 수 있다. 이전 커밋의 작업이 늦게 끝나면 최신 `main`을 확인한 뒤 배포를 건너뛴다.

저장소를 비공개로 바꾸면 사이트가 내려가고, 워크플로는 검사만 한다. 다시 공개한 뒤에는 저장소 관리자가 Settings의 Pages에서 Source를 GitHub Actions로 골라야 한다. 그다음 푸시나 `Run workflow`부터 다시 배포한다.

## Cloudflare로 배포하기

저장소를 비공개로 두고도 조직 사람에게 사이트를 보여 주기 위한 설정이다. 아래를 마치기 전에는 Cloudflare로 아무것도 올라가지 않는다. 1~4번은 저장소와 Cloudflare 계정의 관리자가 한다.

1. Cloudflare에서 `Edit Cloudflare Workers` 권한의 토큰을 만든다. GitHub 저장소의 Settings > Secrets and variables > Actions에 토큰을 `CLOUDFLARE_API_TOKEN`, 계정 ID를 `CLOUDFLARE_ACCOUNT_ID`라는 Secret으로 넣는다.
2. GitHub의 Actions > `Check and publish reports` > `Run workflow`에서 **빈 페이지만 올리는 칸**을 켜고 실행한다.
3. Cloudflare의 Workers & Pages > `product-teardown-lab` > Access에서 `Protect this Worker behind Access`를 켜고 **All traffic**을 고른다. 볼 수 있는 사람의 이메일을 정책에 넣는다.
4. GitHub의 같은 화면에서 Variables에 `CLOUDFLARE_URL`을 만들고 `https://product-teardown-lab.<계정이름>.workers.dev`를 넣는다.
5. `Run workflow`를 한 번 더 실행한다. 이번에는 빈 페이지 칸을 켜지 않는다. 이후로는 `main`에 푸시할 때마다 갱신된다.

업로드할 때마다 [잠금 확인](cloudflare.py)이 로그인하지 않은 상태로 네 주소를 연다. 하나라도 로그인 화면으로 이어지지 않으면 올리지 않는다. 파일 하나는 25 MiB, 사이트는 20,000개까지이며 빌드가 먼저 확인한다. 설정은 [wrangler.jsonc](wrangler.jsonc)에 있다.

## 로컬에서 확인하기

저장소 루트에서 Python 3.12 이상으로 실행한다. Windows에서는 `python3` 대신 `py`를 쓴다.

```sh
python3 pages/check.py
python3 pages/check.py --serve
```

[검사 명령](check.py)은 배포 때와 같은 테스트와 사이트 빌드를 실행하고, 전용 기능이 있는 게임의 `verify.py`도 함께 확인한다. 첫 실행에서 [필요한 패키지](requirements.txt)를 `.venv`에 설치한다. 실패하면 원인만 짧게 출력한다. `.draft`가 있는 폴더는 공개할 때처럼 빠지므로 원고를 검사하려면 먼저 지운다.

`--serve`를 붙이면 통과한 사이트를 [로컬 주소](http://127.0.0.1:8000/)에서 볼 수 있다. 새 카드, 보고서의 목차와 그림, 탐색기 검색을 PC와 모바일 폭에서 확인한다.
