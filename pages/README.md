# 역기획 보고서 자동 배포

[전체 보고서](https://xreal-mafia-tbd.github.io/product-teardown-lab/)는 `main`에 푸시하거나 PR을 병합하면 [GitHub Actions](https://github.com/XREAL-Mafia-TBD/product-teardown-lab/actions/workflows/pages.yml)가 갱신한다. [배포된 커밋](https://xreal-mafia-tbd.github.io/product-teardown-lab/revision.txt)은 공개 사이트에서 확인할 수 있다.

## 새 게임 추가

`reports/<게임명>/report.md`에 제목과 본문을 작성해서 `main`에 올린다. 폴더 이름은 주소가 되므로 공백 대신 하이픈을 권장한다. 빌드가 게임 목록, 보고서 수와 탐색기 링크를 갱신한다. 별도 목록 편집이나 배포 명령은 필요 없다.

```text
reports/my-game/
  report.md
  data/
    items.csv
  images/
    first-play.webp
```

- **목차는 [보고서 표준 양식](../prompts/03-report-template.md)을 따른다.** [검사](standard.py)가 빠진 절, 순서, 추가 분석의 구분선과 요청일을 확인하고 어긋나면 배포를 멈춘다. 맞춤 HTML을 포함한 모든 웹 보고서의 `h2` 목차를 마지막에 한 번 더 대조한다.
- Markdown은 첫 줄에 `# 게임 이름`을 쓰고 본문에 `![첫 플레이](images/first-play.webp)`처럼 상대 경로로 이미지를 연결한다. 첫 문단과 `cover.jpg` 등 표지 이미지 또는 첫 로컬 이미지를 목록에 사용한다.
- 기존 PM 형식인 `reports/pm-<id>.md`도 첫 줄이 `# 제목`이면 자동으로 추가한다. 공용 이미지는 `images/파일명`으로 연결한다. 같은 보고서를 두 형식에 중복 등록하지 않는다.
- 웹 보고서가 이미 있다면 `report.html`을 올린다. 같은 폴더에 Markdown도 있으면 HTML을 우선한다. 웹 전용 파일은 같은 폴더와 `assets`, `data`, `images`, `figures`, `output`, `css`, `js`, `fonts` 아래에 둔다. 브라우저에서 직접 열 수 있는 상대 경로를 쓴다.
- `explorer.html`이 있으면 그대로 게시한다. 없으면 보고서의 표, 문단, 외부 출처 및 게임 폴더 바로 아래와 `data/`의 UTF-8 CSV에서 검색·정렬 가능한 탐색기를 만든다. CSV에 머리글을 넣고 열 수를 맞춘다. 본문에서는 `explorer.html#file-<CSV 파일 이름>`으로 연결한다.
- 작업 중에는 게임 폴더에 `.draft` 파일을 두거나 폴더 이름을 `_`로 시작한다. PM 단일 원고는 제목에 `초안`을 넣는다. 이 표시는 Pages 목록에서만 제외하며 공개 저장소에 푸시한 파일은 GitHub에서 볼 수 있다.

Road to Area 51, +1 Speed Vehicle Evolve, +1 Speed Keyboard Escape, One Armed Drivers는 맞춤 화면을 유지하면서 공통 목차를 쓴다. 원고를 고치면 HTML도 함께 갱신한다. Vehicle Evolve는 `reports/sve-audit/render.py`, Keyboard Escape와 One Armed Drivers는 각 폴더의 `render.py`를 실행한다. Road to Area 51의 `report.html`은 직접 고친다.

Snipe For Animals는 `reports/snipe-for-animals/report.md` 한 편으로 합쳤다. 이전 주소 `integrated.html`, `followup.html`, `final.html`은 해당 부분으로 이동시킨다. 합치기 전의 `pm-*.md` 네 편은 기록으로 남기며 사이트에는 싣지 않는다.

## 오류 확인과 재배포

[워크플로](../.github/workflows/pages.yml)는 테스트와 내부 링크 검사를 통과한 결과물만 배포한다. 실패하면 직전 공개본이 유지된다. Actions의 실패 단계에서 파일명과 원인을 확인해 수정한 뒤 다시 푸시한다. 일시적인 실행 장애는 Actions에서 `Run workflow`로 `main`을 선택해 재시도할 수 있다. 이전 커밋의 작업이 늦게 끝나면 최신 `main`을 확인한 뒤 배포를 건너뛴다.

## 로컬에서 확인하기

저장소 루트에서 Python 3.12를 사용한 예시다. 출력은 비어 있는 디렉터리를 지정한다.

```sh
work=$(mktemp -d)
python3 -m venv "$work/venv"
"$work/venv/bin/python" -m pip install -r pages/requirements.txt
"$work/venv/bin/python" -m unittest discover -s pages -p 'test_*.py' -v
"$work/venv/bin/python" pages/build.py "$work/site"
"$work/venv/bin/python" -m http.server 8000 --bind 127.0.0.1 --directory "$work/site"
```

[로컬 사이트](http://127.0.0.1:8000/)에서 새 카드와 탐색기 검색을 확인할 수 있다.
