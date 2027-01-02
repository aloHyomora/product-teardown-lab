"""Turn the PM manuscript into the body of this report. pages/build.py adds the shared page around it."""
import re
import sys
from pathlib import Path

from lxml import html
from markdown_it import MarkdownIt

HOME = Path(__file__).resolve().parent
sys.path.insert(0, str(HOME.parents[1] / 'pages'))
import standard  # noqa: E402

SOURCE, = HOME.parent.glob('pm-5e6201ea-*.md')
# Addresses published before the shared table of contents.
ANCHORS = {
    '같은 코스를 다시 쓰는 세 가지 이유': 's2', '첫 1분에 두 가지 튜토리얼이 겹친다': 's3',
    'Speed는 쌓이고, 이동 설정은 레벨 경계에서 바뀐다': 's4', '발걸음 한 번의 가치와 레벨 한 칸의 비용': 's5',
    '스케이트보드 다음에는 무엇을 타는가': 's6', '승리 50개를 쓰기 전에 먼저 할 일': 's7',
    '실패와 환생이 되돌리는 것': 's8', '허브에서는 옆을 보고 도로에서는 앞을 본다': 's9',
    '마지막 길까지 가면 무엇이 남는가': 's10', '무엇을 팔고 어느 기다림을 줄이는가': 's11',
    '혼자 달리는 중에 다른 사람이 개입하는 방법': 's12', '성장 구조를 바꾸면 왜 돌아오는지도 바뀐다': 's13',
    '유사작 14개에서 찾은 차이': 's14', '시장 규모와 공개 지표': 's15', '시스템별 가치와 제작 부담': 's16',
    '선행 PDF의 어떤 판단을 바꿨는가': 's17', '핵심 질문 01–10 · 무엇이 재미를 만드는가': 's18',
    '핵심 질문 11–20 · 무엇이 재도전을 만드는가': 's19', '핵심 질문 21–30 · 무엇을 남길 가치가 있는가': 's20',
    '결론을 바꿀 수 있는 비교 실험': 's21', 'Reference': 's22',
}


def article():
    """Body, extra head markup and extra markup at the end of the page."""
    body = MarkdownIt('commonmark', {'html': False}).enable('table').render(SOURCE.read_text(encoding='utf-8'))
    body = body.replace('src="images/', 'src="../images/').replace('href="sve-audit/"', 'href="README.md"')
    body = body.replace('href="sve-audit/', 'href="').replace('href="QA.md"', 'href="QA.html"')
    tree = html.fragment_fromstring(body, create_parent='div')
    standard.validate(tree, SOURCE.name)
    tree.find('h1').set('id', 's1')  # the opening was chapter 1
    for h in tree.iter('h2', 'h3'):
        if standard.plain(h) in ANCHORS:
            h.set('id', ANCHORS[standard.plain(h)])
    standard.heading_ids(tree)
    return tree, '', ''
