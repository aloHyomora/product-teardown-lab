"""The shared table of contents for Markdown reports, and the checks that keep it shared."""
import re
from html import escape

from lxml import html

SECTIONS = [
    '게임 개요와 시장 성과', '핵심 재미와 반복 루프', '첫 플레이', '화면·공간·연출', '성장과 경제',
    '수익화', '유저 이해', '소셜과 커뮤니티 운영', '라이브 운영', '경쟁작과 포지션', '제작 시사점',
]
NUMBERED = [f'{i}. {name}' for i, name in enumerate(SECTIONS, 1)]
EXTRA, REFERENCE = '추가 분석', 'Reference'
GAP = '미조사'
# The builder places audience observations at the end of section 7, just before this heading.
AFTER_AUDIENCE = '8-소셜과-커뮤니티-운영'


def plain(tag):
    return ' '.join(tag.text_content().split())


def body(h2):
    """Elements between a section heading and the next one."""
    for el in h2.itersiblings('*'):
        if el.tag == 'h2':
            return
        yield el


def slug(text):
    return re.sub(r'[^\w -]', '', text.lower()).replace(' ', '-')


def heading_ids(tree):
    """Give every heading an address. Addresses set by a report's render.py stay."""
    headings = tree.xpath('.//h1|.//h2|.//h3|.//h4|.//h5')
    seen = set(tree.xpath('.//@id'))
    for i, h in enumerate(headings, 1):
        if h.get('id'):
            continue
        base = key = slug(plain(h)) or f's{i}'
        n = 1
        while key in seen:
            key = f'{base}-{n}'
            n += 1
        seen.add(key)
        h.set('id', key)


def validate(tree, name):
    """Raise one error that lists every departure from the standard."""
    problems = []
    headings = tree.xpath('./h2')
    titles = [plain(h) for h in headings]
    expected = NUMBERED + ([EXTRA] if EXTRA in titles else []) + [REFERENCE]
    missing = [t for t in expected if t not in titles]
    unknown = [t for t in titles if t not in expected]
    if missing:
        problems.append('빠진 절: '+', '.join(missing))
    if unknown:
        problems.append('표준에 없는 절: '+', '.join(unknown))
    if not missing and not unknown and titles != expected:
        problems.append('절의 순서나 개수가 표준과 다름')
    for h in headings:
        if not any(el.tag != 'hr' and (plain(el) or el.xpath('.//img')) for el in body(h)):
            problems.append(f'내용이 없는 절: {plain(h)} (조사하지 않았다면 "> **{GAP}** · 항목"을 적는다)')

    intro = []
    for el in tree.iterchildren('*'):
        if el.tag == 'h2':
            break
        intro.append(el)
    if not any(el.tag == 'blockquote' and '핵심 인사이트' in plain(el) for el in intro):
        problems.append('첫 화면에 핵심 인사이트가 없음')
    text = ' '.join(plain(el) for el in intro)
    for word in ['먼저 만들 것', '비교 실험할 것', '보류할 것']:
        if word not in text:
            problems.append(f'첫 화면에 "{word}"이 없음')

    extra = next((h for h in headings if plain(h) == EXTRA), None)
    if extra is not None:
        additions = [el for el in body(extra) if el.tag == 'h3']
        if not additions:
            problems.append('추가 분석에 소제목이 없음')
        for i, h in enumerate(additions, 1):
            title = plain(h)
            if not title.startswith(f'A{i}. '):
                problems.append(f'추가 분석 번호가 A{i}이 아님: {title}')
            if h.getprevious().tag != 'hr':
                problems.append(f'추가 분석 앞에 구분선(---)이 없음: {title}')
            first = h.getnext()
            if first is None or first.tag != 'p' or not ('요청일' in plain(first) and '질문' in plain(first)):
                problems.append(f'추가 분석에 요청일과 질문이 없음: {title}')
    if problems:
        raise ValueError(f'{name}: 표준 목차와 다릅니다 (prompts/03-report-template.md)\n- '+'\n- '.join(problems))


def check_page(path):
    """Every published reader uses the shared page and shows the same section headings in order."""
    tree = html.parse(str(path), parser=html.HTMLParser(encoding='utf-8', huge_tree=True))
    if not tree.xpath('//main[@class="reader"]/aside[@class="rail"]//a[@class="part"]'):
        raise ValueError(f'{path.parent.name}: 공통 보고서 화면이 아닙니다. report.html 대신 report.md를 쓰고, '
                         '전용 기능은 render.py의 article()에 둡니다 (pages/README.md)')
    titles = [plain(h) for h in tree.xpath('//main//h2')]
    expected = NUMBERED + ([EXTRA] if EXTRA in titles else []) + [REFERENCE]
    if titles != expected:
        raise ValueError(f'{path.parent.name}: 웹 보고서의 목차가 표준과 다릅니다\n- '+'\n- '.join(titles))


def navigation(tree):
    """Sections with their subheadings below, the way every report lists them."""
    def link(h, kind, note=''):
        return f'<a class="{kind}" href="#{escape(h.get("id"))}">{escape(plain(h))}{note}</a>'
    top = tree.find('h1')
    out = [f'<a class="part" href="#{escape(top.get("id"))}">핵심 결론</a>']
    for el in tree.iterchildren('h2', 'h3'):
        if el.tag == 'h3':
            out.append(link(el, 'sub'))
            continue
        gap = any(b.tag == 'blockquote' and plain(b).startswith(GAP) for b in body(el))
        out.append(link(el, 'part', f' <small>{GAP} 있음</small>' if gap else ''))
    return ''.join(out)


def dataset_key(path, root):
    """Name a CSV by its file, so adding a table to the text never moves existing links."""
    key = 'file-'+path.relative_to(root).with_suffix('').as_posix().removeprefix('data/').replace('/', '-')
    if not re.fullmatch(r'[\w-]+', key):
        raise ValueError(f'CSV 파일 이름에는 문자, 숫자, 하이픈만 쓴다: {path}')
    return key


def check_dataset_links(tree, tables, name):
    known = {'all', 'community', 'sample', *tables}
    for href in tree.xpath('.//a/@href'):
        if href.startswith('explorer.html#'):
            key = href.split('#', 1)[1].split('?')[0]
            if key not in known:
                raise ValueError(f'{name}: 데이터 탐색기에 없는 자료로 연결됨: {href}')
