# 웹 보고서 배포

[전체 보고서](https://alohyomora.github.io/product-teardown-lab/)는 정적 사이트다. GitHub Pages가 `gh-pages` 브랜치 루트의 파일을 그대로 제공한다. `main`에는 원본과 생성 코드가 있다. 두 브랜치가 분리돼 있어 원고를 편집한 뒤 배포본을 별도로 갱신한다.

## 구성

- Road to Area 51은 원본 HTML에서 사진과 도식 95개를 바이트 단위로 대조해 별도 파일로 연결한다. 오프라인 HTML과 PDF 원본은 유지한다.
- +1 Speed Vehicle Evolve는 보고서와 탈것 사진, QA, 담당자별 근거 자료를 연결한다. 표 21개의 CSV를 탐색기에 넣는다. 저장소에 없는 선행 조사 파일은 본문에 미포함으로 표시한다.
- Snipe For Animals는 `build.py`의 `editions`에 지정한 네 원고를 변환한다. 표와 문단, 인용 링크는 같은 원고에서 추출한다. 외부 이미지가 열리지 않으면 원본 링크를 표시한다.
- 새 분석을 추가할 때는 `index.html`의 목록과 건수, `build.py`의 입력과 출력, 저장소 README의 바로가기를 함께 수정한다.

## 로컬 검증

저장소 루트에서 Python 3.12와 새 가상환경을 사용한 예시다. 출력은 비어 있는 디렉터리를 지정한다.

```sh
work=$(mktemp -d)
python3 -m venv "$work/venv"
"$work/venv/bin/python" -m pip install -r pages/requirements.txt
"$work/venv/bin/python" pages/build.py "$work/site"
"$work/venv/bin/python" -m http.server 8000 --bind 127.0.0.1 --directory "$work/site"
```

브라우저에서 [로컬 사이트](http://127.0.0.1:8000/)를 열어 표 검색, 원문 이동, 모바일 화면을 확인한 뒤 서버를 종료한다. 빌드가 실패하면 새 출력 디렉터리로 다시 실행한다.

## 배포본 갱신

아래는 위에서 검사한 `$work/site`만 별도 Git 인덱스에 담는 방법이다. 저장소 루트에서 같은 셸로 실행한다. 배포할 원본 변경은 먼저 `main`에 반영한다.

```sh
git fetch origin gh-pages
gitdir=$(git rev-parse --absolute-git-dir)
(
  set -eu
  cd "$work/site"
  test -f index.html && test -f .nojekyll || exit 1
  export GIT_DIR="$gitdir" GIT_WORK_TREE="$PWD" GIT_INDEX_FILE="$work/pages-index"
  git read-tree --empty
  git add -f -- .
  git diff --cached --stat origin/gh-pages
  git write-tree > "$work/pages-tree"
)
```

변경 목록과 배포할 파일을 확인하고, 직전 배포를 부모로 둔 커밋을 올린다.

```sh
revision=$(git commit-tree "$(cat "$work/pages-tree")" -p origin/gh-pages -m "Refresh web reports")
git push origin "${revision}:refs/heads/gh-pages"
```

[Pages 빌드 상태](https://github.com/aloHyomora/product-teardown-lab/actions)와 공개 주소에서 새 버전을 확인한다.
