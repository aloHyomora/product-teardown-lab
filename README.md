# product-teardown-lab

Roblox 게임을 역기획해 웹 보고서와 검색할 수 있는 데이터로 모으는 저장소입니다. 비공개라서 권한을 받은 사람만 볼 수 있습니다.

## 보고서 읽기

저장소를 받은 폴더에서 아래 명령을 실행하고 <http://127.0.0.1:8000/>을 엽니다. 전체 게임의 보고서와 데이터 탐색기를 내 PC에서 볼 수 있습니다. Windows에서는 `python3` 대신 `py`를 씁니다.

```sh
python3 pages/check.py --serve
```

원고만 읽으려면 GitHub에서 [`reports/`](reports/)의 `report.md`를 엽니다.

## 역기획 시작하기

Claude Code나 Codex에서 이 저장소를 열고 게임 링크를 보내면 됩니다.

**1. 저장소를 받습니다.** 저장소 권한이 있는 GitHub 계정으로 로그인해야 합니다.

```sh
git clone https://github.com/XREAL-Mafia-TBD/product-teardown-lab.git
```

**2. 받은 폴더를 Claude Code나 Codex에서 엽니다.** 역기획 Skill이 저장소에 들어 있어 따로 설치하지 않습니다.

**3. 게임 링크를 보냅니다.**

| 도구 | 입력 |
|---|---|
| Claude Code | `/teardown https://www.roblox.com/games/게임번호` |
| Codex | `$teardown https://www.roblox.com/games/게임번호` |
| 둘 다 | 게임 링크만 보내도 시작합니다. |

조사, 근거 확인, 원고 작성, 저장소 반영까지 한 번에 진행합니다. **완성된 보고서는 `main`에 바로 올라가 모두가 받게 됩니다.** 먼저 검토하고 싶다면 "초안까지만"이라고 덧붙이세요.

### 미리 필요한 것

- Git과 [Python 3.12 이상](https://www.python.org/downloads/). 필요한 패키지는 첫 검사 때 저장소의 `.venv`에 자동으로 설치됩니다.
- 완성본을 올리려면 이 저장소의 쓰기 권한이 필요합니다. 없으면 저장소 관리자에게 요청하세요. 읽기 권한만 있어도 초안은 내 PC에서 만들 수 있습니다.
- 웹 검색을 쓸 수 있어야 합니다. 영상 장면까지 확인하려면 브라우저 도구도 켭니다.

## 이렇게 요청하세요

| 하고 싶은 일 | 요청 예시 |
|---|---|
| 기본 보고서 만들기 | `/teardown <링크>` |
| 토큰을 적게 쓰고 훑어보기 | `/teardown <링크> 간단히` |
| 영상을 더 많이 보고 깊게 조사하기 | `/teardown <링크> 심층` |
| 올리지 않고 원고만 받기 | `/teardown <링크> 초안까지만` |
| 있는 보고서에 질문 더하기 | `/teardown Fisch 무과금으로 마지막 섬까지 얼마나 걸리는지도 분석해` |

Codex에서는 `/teardown` 대신 `$teardown`을 씁니다. 후속 질문의 답은 새 보고서를 만들지 않고 그 게임의 `추가 분석`에 쌓입니다.

### 토큰을 아끼려면

- 먼저 **간단히**로 훑고, 궁금한 부분만 후속 질문으로 더합니다. 조사하지 않은 항목은 목차에 `미조사 있음`으로 표시됩니다.
- 2027년 1월 2일 시험에서 **간단히** 한 편은 Claude Code로 약 4분, 14만 5천 토큰이 들었습니다. 영상은 보지 않은 초안 기준입니다. 표준과 심층은 여러 에이전트가 나눠 조사하므로 더 듭니다.
- 게임마다 새 대화를 엽니다. 앞 게임의 조사 내용을 계속 들고 가지 않습니다.
- 공식 수치, 상품, 이벤트, 배지, 일별 동접은 스크립트가 모읍니다. AI는 요약만 읽고 해석에 집중합니다.

## 보고서에서 볼 수 있는 것

모든 보고서는 [같은 목차](prompts/03-report-template.md)를 씁니다. 시장 성과, 반복 루프, 첫 플레이, 화면과 연출, 성장과 경제, 수익화, 유저, 커뮤니티, 라이브 운영, 경쟁작, 제작 시사점 순서입니다. 첫 화면에는 먼저 만들 것, 비교 실험할 것, 보류할 것이 나옵니다.

본문의 `[확인]`, `[관찰]`, `[추정]`, `[해석]`, `[미확인]`은 [근거의 종류](prompts/01-executive-report-standard.md#근거)입니다. 매출이나 리텐션처럼 밖에서 볼 수 없는 값은 `[미확인]`으로 둡니다.

## 저장소 안내

| 위치 | 내용 |
|---|---|
| `reports/<게임명>/` | 원고 `report.md`, 표 `data/`, 그림 `images/` |
| [`.agents/skills/teardown/`](.agents/skills/teardown/SKILL.md) | 역기획 절차와 자료 수집 스크립트. Claude Code용 `.claude/skills/teardown/`도 이 절차를 읽습니다. |
| [`prompts/`](prompts/) | 표준 목차, 쓰기 기준, 역할별 지시 |
| [`pages/`](pages/README.md) | 웹 화면 빌드와 검사 방법 |

직접 쓴 원고도 `reports/<게임명>/report.md`에 넣으면 자동으로 등록됩니다. 올리기 전에 검사를 실행하세요.

```sh
python3 pages/check.py --serve
```

통과하면 로컬 주소에서 완성된 화면을 볼 수 있습니다. `main`에 올린 뒤에는 같은 검사가 GitHub에서도 돕니다. 실패하면 [검사 기록](https://github.com/XREAL-Mafia-TBD/product-teardown-lab/actions/workflows/pages.yml)에서 원인을 확인합니다.
