"""Render this report and its evidence browser with pages/requirements.txt.

Run python reports/speed-keyboard-escape/render.py before the regular Pages build.
Tables are UTF-8 CSV. Each tables.txt entry specifies a label, a section, the
visible data columns (index zero, the ID, is always shown), and a reading note.
"""

import csv
import json
import re
import sys
from collections import Counter
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

from lxml import etree, html
from markdown_it import MarkdownIt
from PIL import Image

HOME = Path(__file__).resolve().parent
sys.path.insert(0, str(HOME.parents[1] / 'pages'))
import standard  # noqa: E402

NAME = '+1 Speed Keyboard Escape'
SECTIONS = [
    ('overview', '핵심 결론'), ('market', '시장 등급과 동접'), ('history', '최초 확산과 정점'),
    ('decline', '행사 전후의 변화'), ('loop', '핵심 루프'), ('choices', '정산과 전진'),
    ('first', '첫 60초부터 30분'), ('feedback', '보상 주기와 감정'), ('keyboard', '키의 눌림과 복귀'),
    ('audio', '타건과 음향'), ('hud', 'PC와 터치 화면'), ('worlds', '월드와 공간'),
    ('motion', '이동과 +1의 의미'), ('levels', '레벨과 지급 공식'), ('simulation', '성장 계산기'),
    ('reset', '실패와 초기화'), ('wallet', '승리 잔고 계산기'), ('equipment', '후반 장비와 배율'),
    ('pricing', '판매와 무료 선택'), ('shorts', '숏폼 장면 10선'), ('social', '소셜과 재방문'),
    ('live', '관리자 행사'), ('peers', '비교작 17개'), ('vehicle', 'Vehicle Evolve'),
    ('minimum', '핵심 기능 20%'), ('risks', '성공과 위험 요인'), ('experiments', '가설과 검증 지표'),
    ('questions', '핵심 질문 40개'), ('ops', 'A1 유저 연령대와 커뮤니티 운영'),
    ('reference', 'Reference'), ('qa', 'QA 결과와 한계')
]
# The shared table of contents (pages/standard.py) by the position of its first chapter.
PARTS = dict(zip([1, 4, 6, 8, 12, 18, 19, 20, 21, 22, 24], standard.NUMBERED, strict=True))
PARTS[28] = standard.EXTRA
REFERENCE = [key for key, _ in SECTIONS].index('reference')


def pack(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(',', ':')).replace('<', r'\u003c').replace('&', r'\u0026')


def markup(node):
    return html.tostring(node, encoding='unicode', with_tail=False)


def fragment(node):
    return (escape(node.text) if node.text else '') + ''.join(
        html.tostring(c, encoding='unicode') for c in node
    )


def load_data():
    tables = {}
    for line in (HOME / 'tables.txt').read_text('utf-8').splitlines():
        if line.startswith('# '):
            group = line[2:]
            continue
        if not line.strip():
            continue
        name, title, chapter, fields, note = line.split('|')
        with (HOME / 'data' / (name + '.csv')).open(encoding='utf-8-sig', newline='') as file:
            headers, *rows = csv.reader(file)
        cols = [0] + list(map(int, fields.split()))
        assert name not in tables and rows and max(cols) < len(headers), name
        assert len(set(headers)) == len(headers), name
        assert all(len(row) == len(headers) and row[0] for row in rows), name
        assert len(rows) == len({row[0] for row in rows}), name
        assert not any(re.search(r'\{[a-z_]+|%[a-z_]+:|@[a-zA-Z]+:\d', s) for row in rows for s in row), name
        assert all(not t.startswith(('file:', '/', 'javascript:')) for row in rows for t in row), name
        states = [i for i, h in enumerate(headers) if '검증 상태' in h or '평가 상태' in h]
        assert states, name
        tables[name] = dict(title=title, group=group, section=SECTIONS[int(chapter)], cols=cols,
                            note=note, headers=headers, rows=rows, states=states)
    assert set(tables) == {p.stem for p in (HOME / 'data').glob('*.csv')}
    return tables


def page(content, section, description, script='', data=None):
    is_report = section == '웹 보고서'
    switch = ('explorer.html', '데이터 탐색기') if is_report else ('report.html', '웹 보고서')
    menu = '<button class="flat" type="button" id="menu" aria-controls="nav" aria-expanded="false">목차</button>' if is_report else ''
    progress = '<div class="progress" id="progress"></div>' if is_report else ''
    return f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="theme-color" content="#102639">
<title>{NAME} · {section} | Product Teardown Lab</title>
<meta name="description" content="{escape(description)}">
<link rel="stylesheet" href="assets/site.css">
</head>
<body class="{'reader' if is_report else 'explore'}" id="top">
<a class="skip" href="#main">본문으로</a>
<header class="bar"><div class="wrap">
<a href="../../" class="brand" aria-label="Product Teardown Lab 전체 보고서"><span class="logo" aria-hidden="true"></span>Product Teardown Lab</a>
<span class="where">{section}</span>
<nav aria-label="화면 이동">{menu}<a class="flat home" href="../../">전체 보고서</a><a class="switch" href="{switch[0]}">{switch[1]} <span aria-hidden="true">↗</span></a></nav>
</div>{progress}</header>
{content}
<dialog id="lightbox" aria-label="이미지 크게 보기"><form method="dialog"><button aria-label="닫기" class="close">닫기 ×</button></form><figure><div class="pan"></div><figcaption></figcaption></figure></dialog>
<script type="application/json" id="records">{pack(data)}</script>
<script src="assets/shared.js"></script>
<script src="assets/{script}.js"></script>
</body>
</html>
'''


def load_report(tables):
    src = (HOME / 'report.md').read_text('utf-8')
    assert not re.search(r'\{[a-z]|%[a-z_]+:|@[a-zA-Z]+\:\d', src), 'unresolved links'
    doc = html.fragment_fromstring(MarkdownIt('commonmark', {'html': False}).enable('table').render(src),
                                   create_parent='article')
    assert doc[0].text == NAME
    standard.validate(doc, NAME)
    for a in doc.xpath('.//a'):
        path = a.get('href')
        url = urlsplit(path)
        if url.scheme:
            assert url.scheme == 'https', path
            a.set('target', '_blank')
            a.set('rel', 'noopener noreferrer')
            if url.hostname == 'www.youtube.com':
                a.set('class', 'video')
        elif not url.path:
            assert url.fragment in dict(SECTIONS), path
        elif url.path == 'explorer.html' and url.fragment:
            key, _, row = url.fragment.partition('/')
            assert key in tables and (not row or any(r[0] == row for r in tables[key]['rows'])), path
            a.set('class', 'evidence')
            a.set('title', tables[key]['title'] + (f' · {row}' if row else ''))
        else:
            assert (HOME / url.path).is_file() or url.path == 'explorer.html', path
    for tbl in doc.xpath('.//table'):
        cols = len(tbl.xpath('./thead/tr/th'))
        assert all(len(row) == cols for row in tbl.xpath('./tbody/tr'))
        for th in tbl.xpath('./thead/tr/th'):
            th.set('scope', 'col')
        title = ' · '.join(th.text_content() for th in tbl.xpath('./thead/tr/th')[:3])
        outer = html.Element('div', {'class': 'table', 'aria-label': title, 'role': 'region', 'tabindex': '0'})
        tbl.getparent().replace(tbl, outer)
        outer.append(tbl)
        tbl.set('class', f'cols-{cols}')
    for p in doc.xpath('./p'):
        if p.text:
            prefix = re.match(r'^\[(공식 자료|영상 관찰|계산|외부 통계|외부 자료|분석 가설|미확인)\] ', p.text)
            if prefix:
                tag = html.Element('span', {'class': 'tag', 'data-type': prefix[1]})
                tag.text = prefix[1]
                tag.tail = ' ' + p.text[prefix.end():]
                p.text = None
                p.insert(0, tag)
    pics = {r[6]: r[0] for r in tables['screens']['rows']}
    locations = {}
    for i, img in enumerate(doc.xpath('.//img')):
        p = img.getparent()
        caption = p.getnext()
        assert caption is not None and caption[0].tag == 'em'
        src_path = img.get('src')
        actual = src_path.endswith('.jpg')
        name = Path(src_path).name
        uid = pics[name] if actual else 'plot-' + Path(src_path).stem
        locations[name] = uid
        with Image.open(HOME / src_path) as im:
            img.set('width', str(im.width))
            img.set('height', str(im.height))
            im.verify()
        if i:
            img.set('loading', 'lazy')
        else:
            img.set('fetchpriority', 'high')
        img.set('decoding', 'async')
        frame = html.Element('figure', {'class': 'scene' if actual else 'plot', 'id': uid})
        btn = etree.SubElement(frame, 'button', {'class': 'magnify', 'type': 'button',
                                                'aria-label': '확대 · ' + img.get('alt')})
        btn.append(img)
        cap = etree.SubElement(frame, 'figcaption')
        caption[0].tag = 'span'
        cap.append(caption[0])
        if actual:
            link = etree.SubElement(cap, 'a', {'class': 'picref', 'href': f'explorer.html#screens/{uid}'})
            link.text = uid
        doc.remove(caption)
        doc.replace(p, frame)
    chunks = [[]]
    for el in doc:
        if el.tag == 'hr' or el.tag == 'h2' and el.text != standard.REFERENCE:
            continue  # report() adds the shared section headings
        if el.tag in ('h2', 'h3'):
            chunks.append([])
        chunks[-1].append(el)
    assert len(chunks) == len(SECTIONS) and chunks[REFERENCE][0].text == standard.REFERENCE
    return chunks, locations


def menu():
    out = ['<a href="#overview" class="overview-link">핵심 결론</a>']
    for i, (key, name) in enumerate(SECTIONS[1:], 1):
        if i in PARTS:
            out.append(f'<div class="group">{PARTS[i]}</div>')
        if i == REFERENCE:
            out.append('<div class="group">출처와 검증</div>')
        out.append(f'<a href="#{key}"><small>{i:02}</small>{name}</a>')
    return '<aside id="nav"><nav aria-label="보고서 목차">' + '\n'.join(out) + '</nav></aside>'


def intro(ch):
    heading, lead, quote, steps, key, picture, label, added, by = ch
    short = [
        '반응하는 길과 성장, 정산 선택, 실패 뒤 재출발',
        '키 눌림과 소리, 복귀 거리, 장비 구매 후 획득량 안내',
        '다단계 초월, 장비 종류 확대와 대형 행사'
    ]
    decisions = ''.join(f'<li><b>{label}</b><span>{s}</span></li>' for label, s in
                        zip(['먼저 만들 것', '비교 실험할 것', '보류할 것'], short))
    return f'''<section class="intro" id="overview"><div class="wrap">
<div class="hero">
<div class="opening"><div class="overline">ROBLOX <i></i> SECRETVERSE STUDIO <i></i> 2026.12.31</div>
{markup(heading)}{markup(lead)}{markup(quote)}</div>
<div class="visual">{markup(picture)}
<div class="kpis"><a href="#market"><small>30일 평균 동접 · S</small><b>17,154<span>명</span></b></a>
<a href="explorer.html#refresh/CK10"><small>최근 7일 전주비</small><b>−10.83<span>%</span></b></a>
<a href="#reset"><small>실패 후 재출발 · K</small><b>1.87<span>영상초</span></b></a></div></div>
</div>
<ol class="decisions">{decisions}</ol>
<div class="key">{markup(key)}</div>
<div class="key">{markup(label)}{markup(added)}</div>
</div></section>
<div class="wrap context"><details><summary>판단 근거와 조사 범위</summary>{markup(steps)}{markup(by)}
<p>독립 시험 계정 없이 공개 화면과 자료를 분석했다. 표본 시각은 원영상 기준이며 플레이 시간, 이탈률과 실제 구매액은 확인하지 못했다.</p></details>
<div class="quick"><a href="#first">첫 60초</a><a href="#simulation">성장 계산기</a><a href="#wallet">장비 손익</a><a href="#questions">질문 40개</a><a href="#reference">근거</a></div></div>'''



MARKET = '''
<div class="lab" id="hourly" data-interactive hidden>
<div class="lab-head"><h3>두 출처에서 같은 720시간 비교하기</h3>
<select id="window" aria-label="집계창"><option value="refresh_hours">14시 마감 · 최신</option><option value="market_hours">11시 마감 · 행사 분석</option></select></div>
<div class="legend"><span>Bloxdex 정시</span><span>Rolimon’s 시간 내 평균</span></div>
<div class="chart" id="hour-chart" aria-hidden="true"></div>
<label class="range"><span id="date"></span><input type="range" id="hour" min="0" max="719" aria-label="선택한 시각"></label>
<div id="reading" class="reading" aria-live="polite"></div>
<div class="minor"><button type="button" id="peak">정시 최고점</button><button type="button" id="latest">가장 최근</button><label><input type="checkbox" id="zoom-y"> 5만 명 이하 확대</label>
<a id="hour-link">선택 시각의 원자료</a></div>
<p class="foot">한국 시각 기준. 그래프를 짚거나 슬라이더에서 방향키로 한 시간씩 옮길 수 있다. 12월 31일 14시 마감은 13시까지, 11시 마감은 10시까지 포함한다. 확대하면 상한을 넘는 구간은 잘려 보인다.</p></div>'''

TIMELINE = '''
<div class="lab" id="sequence" data-interactive hidden>
<div class="lab-head"><h3>첫 화면을 기준으로 장면 11개 넘겨 보기</h3><a href="explorer.html#timeline">시각과 판독표</a></div>
<div class="strip" role="group" id="steps" aria-label="관찰 구간 선택"></div>
<figure id="still" class="scene"></figure>
<div class="minor"><button type="button" id="back">← 앞 장면</button>
<b id="clock"></b><button type="button" id="forward">다음 장면 →</button></div>
<div class="descript" aria-live="polite" id="observation"></div>
<p class="foot">Ktarus Roblox의 영상 K에서 00:01을 경과 0초로 잡았다. 버튼은 대표 구간의 시작을 나타낸다. 구간의 길이는 다르며 뒤쪽일수록 컷과 배율 변화가 섞인다.</p></div>'''

SIMULATION = '''
<div class="lab" id="growth" data-interactive hidden>
<div class="lab-head"><h3>같은 10분을 어떻게 쓸까</h3><a href="explorer.html#scenario">가정과 대조값</a></div>
<div id="profiles" class="strip" role="group" aria-label="성장 조건"></div>
<div class="controls">
<label>경과 시간 <output id="minutes-out" for="minutes"></output><input type="range" id="minutes" min="1" max="10" value="10"></label>
<label>활동 비율 <output id="active-out" for="active"></output><input type="range" id="active" min="0" max="100" value="65"></label>
<label>활동초당 지급 <output id="rate-out" for="rate"></output><input type="range" id="rate" min="1" max="10" step="0.25" value="4"></label>
<label>회당 배율 <output id="mult-out" for="mult"></output><input type="range" id="mult" min="1" max="100" value="1"></label></div>
<div class="readout" id="growth-out" aria-live="polite"></div>
<div class="legend"><span>설정값의 레벨</span><span>일반 무과금 가정</span></div>
<div class="chart" id="growth-chart" aria-hidden="true"></div>
<p class="foot" id="level-progress"></p>
<p class="foot">모형의 첫 월드는 1레벨·0승에서 시작한다. 활동 비율과 지급 횟수, 배율을 고정했다. 레벨마다 요구량을 반올림하며 승리 정산·환생·이동 효율 변화는 반영하지 않았다. 10분 이후는 표본 부족으로 계산하지 않는다.</p></div>'''

WALLET = '''
<div class="lab" id="spending" data-interactive hidden>
<div class="lab-head"><h3>500승짜리 ×1.5 장비를 언제 살까</h3><a href="explorer.html#bm-scenes/BM-S53">D의 구매 장면</a></div>
<div class="minor"><button type="button" data-balance="478">정산 전 478승</button><button type="button" data-balance="643">정산 직후 643승</button>
<button type="button" data-balance="1000">가정 1,000승</button><button type="button" data-balance="2500">가정 2,500승</button></div>
<label class="field">구매 전 승리 잔고 <input type="number" inputmode="numeric" id="wins" value="643" min="0" max="99999" step="1"> 승</label>
<div class="readout" id="payment" aria-live="polite"></div>
<p id="reason"></p>
<p class="foot">D의 장면에서 환생 ×2와 친구 ×1.2를 고정하고 기본 지급량에 곱했다. 잔고에서 500을 빼고 장비를 처음 끼는 경우다. 다음 정산까지 거리와 필요한 시간은 빠져 있다. <a href="explorer.html#upgrades/UP05">잔액별 표지</a></p></div>'''

# Insertions come after the first N source blocks, excluding the section heading.
PANELS = {'market': (2, MARKET), 'first': (2, TIMELINE), 'simulation': (3, SIMULATION), 'wallet': (9, WALLET)}


def questions(nodes, tables):
    assert len(nodes) == 122
    out = [''.join(map(markup, nodes[:2])), '''
<div class="q-tools" data-interactive hidden>
<input id="find-question" type="search" aria-label="질문과 답 검색" placeholder="질문과 답 검색">
<span id="q-count" role="status"></span><button type="button" id="toggle">모두 열기</button></div>''']
    for i, row in enumerate(tables['questions']['rows']):
        q, answer, limit = nodes[2+3*i:5+3*i]
        uid, sep, question = q.text_content().partition(' · ')
        assert sep and uid == row[0] and question == row[2]
        out.append(f'''<details class="qa" id="{uid}"><summary><b>{uid}</b> {escape(question)}</summary>
{markup(answer)}{markup(limit)}<a class="evidence" href="explorer.html#questions/{uid}">판단 근거와 검증 방법 ↗</a></details>''')
    return '\n'.join(out)


def body_blocks(nodes, key, tables):
    if key == 'questions':
        return questions(nodes, tables)
    after, panel = PANELS.get(key, (0, ''))
    blocks = []
    j = 0
    while j < len(nodes):
        el = nodes[j]
        if (el.get('class') == 'scene' and j+1 < len(nodes) and
                nodes[j+1].get('class') == 'scene' and j+1 != after):
            blocks.append('<div class="pair">' + markup(el) + markup(nodes[j+1]) + '</div>')
            j += 2
        else:
            blocks.append(markup(el))
            j += 1
        if j == after:
            blocks.append(panel)
    return '\n'.join(blocks)


def report(tables):
    chunks, anchors = load_report(tables)
    data = {'timeline': tables['timeline']['rows'],
            'thresholds': [[int(r[5]), int(r[4])] for r in tables['upgrades']['rows'][:8]],
            'profiles': [[r[1].replace(' 가정', ''), float(r[4])*100, float(r[3]), float(r[5])]
                         for r in tables['scenario']['rows'] if r[2] == '1']}
    for key, col in [('market_hours', 8), ('refresh_hours', 3)]:
        data[key] = [[r[0], r[1][5:], int(r[2]), float(r[col])] for r in tables[key]['rows']]
        assert len(data[key]) == 720
    assert len(data['profiles']) == 5 and len(data['timeline']) == 11
    assert all((HOME/'images'/r[8]).is_file() for r in data['timeline'])
    content = ['<main id="main">', intro(chunks[0]), '<div class="wrap layout">', menu(), '<article>']
    for i, chunk in enumerate(chunks[1:], 1):
        key = SECTIONS[i][0]
        if i in PARTS:
            group = PARTS[i]
            anchor = re.sub(r'[^\w -]', '', group).replace(' ', '-')
            content.append(f'<h2 class="part" id="{anchor}">{group}</h2>')
        elif i == REFERENCE:
            group = '출처와 검증'
        content.append(f'''<section id="{key}" class="chapter">
<div class="kicker"><a href="#{key}" aria-label="{i}절 링크">{i:02}</a> {group}</div>
{markup(chunk[0])}
{body_blocks(chunk[1:], key, tables)}
</section>''')
    content.append('''</article></div></main><footer><div class="wrap"><a href="#top">맨 위로 ↑</a>
<a href="explorer.html">전체 데이터 탐색기 ↗</a></div></footer>''')
    result = page('\n'.join(content), '웹 보고서', chunks[0][1].text_content(), 'reader', data)
    assert len(anchors) == len(tables['screens']['rows']) + 20
    return result



def explorer(tables):
    size = sum(len(a['rows']) for a in tables.values())
    groups = {}
    for key, a in tables.items():
        groups.setdefault(a['group'], []).append(
            f'<option value="{key}">{escape(a["title"])} · {len(a["rows"]):,}</option>')
    options = ''.join(f'<optgroup label="{group}">{"".join(items)}</optgroup>'
                      for group, items in groups.items())
    fast = [('refresh_hours', '시간별 동접'), ('timeline', '첫 60초'), ('levels', '레벨 요구량'),
            ('design_save', '초기화'), ('products', '상품'), ('peers', '경쟁작'),
            ('questions', '질문 40개'), ('screens', '장면'), ('link_status', '출처')]
    shortcuts = ''.join(f'<a href="#{key}">{title}</a>' for key, title in fast)
    content = f'''<main id="main">
<section class="mast"><div class="wrap">
<div class="overline">ROBLOX <i></i> 2026.12.31 <i></i> {len(tables)}개 자료 · {size:,}행</div>
<h1>{NAME} <span>데이터 탐색기</span></h1>
<nav aria-label="자주 찾는 자료" class="shortcuts">{shortcuts}</nav></div></section>
<div class="wrap board">
<noscript>검색과 정렬에는 자바스크립트가 필요합니다. <a href="report.html">웹 보고서</a>에서 주요 표를 읽을 수 있습니다.</noscript>
<div class="filters">
<label>자료 선택<select id="dataset">{options}</select></label>
<label>현재 자료 검색<input type="search" id="query" placeholder="ID, 내용, 출처 전체 열 검색" autocomplete="off"></label>
<label>검증 상태<select id="state"><option value="">모든 상태</option></select></label>
<button type="button" class="flat" id="clear">초기화</button></div>
<details class="all-search"><summary>전체 {len(tables)}개 자료에서 찾기</summary>
<div class="search-line"><input type="search" id="all" aria-label="모든 자료에서 검색" placeholder="예시로 타건음, Rebirth, 04:22 등을 검색해 보세요">
<span role="status" id="total"></span></div><div id="matches"></div></details>
<div class="headrow"><div><div id="group"></div><h2 id="title"></h2></div>
<nav><a class="flat" id="chapter" href="report.html">본문 이동</a><a class="switch" id="csv" download>CSV 내려받기 ↓</a></nav></div>
<p id="note"></p>
<div class="grid">
<section class="records" id="list" aria-label="검색 결과">
<div class="list-header"><strong id="result" role="status"></strong>
<label>정렬<select id="order" aria-label="정렬 기준"></select></label>
<button type="button" id="direction">오름차순</button></div>
<div class="table" role="region" aria-label="기록 목록. 좌우로 스크롤할 수 있습니다." tabindex="0">
<table><thead id="head"></thead><tbody id="rows"></tbody></table></div>
<div id="empty" hidden>일치하는 행이 없습니다. 검색어를 줄이거나 검증 상태를 바꿔 보세요.</div>
<div class="pagination"><button id="prev" type="button">← 이전</button><span id="pages"></span><button id="next" type="button">다음 →</button></div>
</section>
<aside id="detail" aria-label="선택한 행의 전체 정보"></aside>
</div></div></main>
<footer><div class="wrap"><a href="#top" id="return">맨 위로 ↑</a><a href="report.html#reference">보고서 Reference ↗</a></div></footer>'''
    return page(content, '데이터 탐색기', '핵심 질문부터 시간별 동접과 원영상까지 출처와 수치를 검색하고 비교합니다.',
                'explorer', tables)


def build():
    tables = load_data()
    for target, render in [('report', report), ('explorer', explorer)]:
        result = render(tables)
        doc = html.document_fromstring(result, parser=html.HTMLParser(huge_tree=True))
        ids = Counter(doc.xpath('//@id'))
        assert max(ids.values()) == 1, [k for k, n in ids.items() if n > 1]
        for link in doc.xpath('//a[@href]/@href'):
            url = urlsplit(link)
            if url.path == 'explorer.html' and url.fragment:
                key, _, uid = url.fragment.partition('/')
                assert key in tables and (not uid or any(row[0] == uid for row in tables[key]['rows'])), link
            elif url.path == '' and url.fragment:
                assert url.fragment in ids or (target == 'explorer' and url.fragment in tables), link
        dest = HOME / (target + '.html')
        dest.write_text('\n'.join(s.rstrip() for s in result.splitlines()) + '\n', encoding='utf-8')
        print(f'{dest.name} · {dest.stat().st_size:,} bytes · {len(ids)} unique IDs')


if __name__ == '__main__':
    build()
