"""Render this report and the offline-capable explorer from report.md and data/*.csv."""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter
from datetime import datetime
from html import escape as esc
from pathlib import Path

from lxml import etree, html
from markdown_it import MarkdownIt
from PIL import Image

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parents[1] / 'pages'))
import standard  # noqa: E402

TITLE = 'One Armed Drivers [ALPHA]'
HOME = '../../'
GUIDE = {
    'verdict': '핵심 판단',
    'market': '동시 접속 추이',
    'choice': '한 손의 선택',
    'damage': '사고와 수리',
    'retry': '정산과 재도전',
    'start': '첫 출발',
    'controls': '운전석과 시야',
    'cash': '지폐와 연료',
    'parts': '도로 정비소',
    'shop': '해금과 결제',
    'audience': '이용자 반응',
    'crew': '동승과 역할 교대',
    'goals': '기록과 배지',
    'live': '공지와 도로 사건',
    'peers': '비교작',
    'test': '개발 순서와 실험',
    'ops': 'A1 유저 연령대와 커뮤니티 운영',
    'reference': 'Reference',
}
# The shared table of contents (pages/standard.py) and the first chapter of each section.
PARTS = dict(zip(['market', 'choice', 'start', 'controls', 'cash', 'shop', 'audience', 'crew', 'live', 'peers', 'test'],
                 standard.NUMBERED, strict=True)) | {'ops': standard.EXTRA}  # the first requested addition
# Columns selected for the compact table. All other columns are in the detail pane.
SECTIONS = {
    '주행과 행동': [
        ('timeline', '플레이 타임라인', '시각|거리(m)|단계|화면 판독', 'ID의 첫 글자는 영상 A~G, 뒤의 숫자는 재생 초다. 거리와 현금, 연료의 빈칸은 0과 다르다.'),
        ('systems', '시스템과 행동', '시스템|상황|행동|화면 변화', '같은 조작도 앞뒤 상황에 따라 어떤 결과로 이어지는지 비교한다.'),
        ('samples', '손 위치 표본', '시각|손 위치 분류|거리(m)|화면 근거', 'B 영상 00:15부터 30초 간격으로 잡은 장면이다. 위치와 실제 입력을 구분한다.'),
        ('counts', '손 위치 집계', '분할|합계|운전대|페달|운전대와 페달 비율(%)', '각 행은 같은 37장을 다르게 나눈 결과다. 분할끼리 합산하지 않는다.'),
        ('ledger', '현금과 연료 변화', '행동|시각|순변화($)|순변화(%p)', '시작과 끝에서 읽은 표시값의 차이다. 구간이 겹치는 항목은 더하지 않는다.'),
        ('finishes', '주행 종료 8건', '영상|거리(m)|원인|표시 티켓|글자색', '다섯 영상의 마지막 정산 표시다. 글자색에 따른 비율은 지급 공식을 뜻하지 않는다.'),
    ],
    '성장과 경제': [
        ('workshop', '도로 정비소', '품목·행동|거래 단계|정비소 표시가 $|보유 $', 'B와 C에서 읽은 차량 부품의 현금 가격이다. 미리보기와 장착을 구분한다.'),
        ('prerun', '출발 전 상점과 정산', '시각|구분|대상|노출·변화', '티켓 차감과 Robux 제안이 바뀌는 시점, 정산 애니메이션의 중간 표시를 구분했다.'),
        ('upgrades', '차고와 티켓 가격', '품목|노출 위치|표시 가격|단위·상태', '가이드의 로비 해금·출발 전 장착·꾸미기 가격을 영상과 대조했다.'),
        ('economy', '비용과 계산 조건', '판단 지점|조건|수량|단위', '가이드 사례와 조건을 가정한 산술 비교다. 결과마다 적용 범위가 다르다.'),
        ('products', 'Robux 상품', '상품명|가격 Robux|유형|제공 내용과 조건', '공식 패스 2개와 개발자 상품 9개. 목록가와 영상에 보인 가격은 다를 수 있다.'),
        ('badges', '배지와 거리 목표', '배지명|한 판 목표 m|누적 수여 건|BA01 누적 대비 %', '2027년 1월 1일 11:20 UTC. 각 누적 건수를 Alpha Release 수여 건수와 비교한다.'),
    ],
    '시장과 이용자': [
        ('facts', '게임 기본 정보', '항목|기록|단위|판독 범위', '게임 식별자, 최초 조회 수치와 집계 단위. 일시와 통계는 UTC 기준이다.'),
        ('peers', '비교 게임', '게임|성공 목표|동시접속자 수', 'Roblox 세 작품의 수치는 동일 요청 기준이다. 개발자가 밝힌 참고작을 함께 넣었다.'),
        ('events', '공식 일정', '이름|시작 UTC|공개 공지 창(분)', '제작자 일정의 시작과 종료다. 도로에서 발생하는 사건의 반복 시간과 구별한다.'),
        ('publish', '게시 이력', '시각 UTC|검증 상태', 'Maven이 기록한 게시 시각이다. 각 시각에 바뀐 코드나 내용은 확인하지 못했다.'),
        ('ccu', '동시 접속 · 30분', '표본 시각 UTC|동시접속자 수', 'Maven의 30분 간격 수집값이다. 시각은 초와 소수점 아래까지 보존했다.'),
        ('rolimons', '동시 접속 · 10분', '표본 시각 UTC|동시접속자 수|누적 방문', 'Rolimon’s의 10분 간격 수집값이다. 누적 방문의 변화와 동시 접속을 구분한다.'),
        ('overlap', '두 집계처 대조', '시각 UTC|Maven|Rolimon’s|절대 차이율(%)', 'UTC 시·분이 같은 표본을 짝지었다. 절대 차이를 Maven 측정값으로 나눴다.'),
        ('ccu_compare', '전일 같은 시각 비교', '비교일 UTC|대응 표본 수|증가 쌍 수|전일 동시각 증감률 중앙값(%)', '전날 같은 30분 구간과 비교한 증감률의 중앙값이다. 1월 1일은 11시까지다.'),
        ('reactions', '이용자 반응', '주제|댓글 요지|표집', '원댓글을 익명으로 요약했다. 발췌 빈도를 전체 만족도에 적용하지 않는다.'),
        ('sampling', '댓글 표본', '영상 채널|표집|원댓글 수|발췌 건수', '기본 4편과 보충 2편. 첫 응답에서 답글을 제외한 원댓글만 셌다.'),
    ],
    '판단과 출처': [
        ('community-ops', '연령대와 커뮤니티 운영', '구분|날짜|항목|내용', '추가 분석 A1의 근거다. 그룹, 행사, 공지, 코드와 연령 자료의 측정 시각과 한계를 함께 적었다.'),
        ('experiments', '개발 실험', '우선순위|과제|주지표', '검증 전 제안이다. 분모, 함께 볼 값, 변경을 중단할 조건을 제시한다.'),
        ('videos', '플레이 영상', '영상|채널|표시 길이|채택 장면 수', '공개 영상의 특정 구간을 직접 판독했다. 게시 날짜로 촬영 시점은 알 수 없다.'),
        ('screens', '가이드와 홍보 사진', '구간|대체 텍스트|검증 상태', '가이드 18장, 비공식 위키의 소개 그림 1장, 공식 홍보 이미지 4장을 대조했다.'),
        ('sources', '공식·외부 출처', '출처|확인 내용|검증 상태', '주요 원자료와 확인 범위다. 영상 시각과 개별 상품·댓글 URL은 각 표에도 있다.'),
    ],
}


def datasets():
    tables = {}
    for group, entries in SECTIONS.items():
        for key, name, cols, note in entries:
            with (ROOT / 'data' / (key+'.csv')).open(encoding='utf-8-sig', newline='') as file:
                fields, *records = csv.reader(file)
            tables[key] = dict(name=name, note=note, group=group, columns=cols.split('|'),
                               fields=fields, records=records)
    return tables


def records(data, name):
    t = data[name]
    return [dict(zip(t['fields'], row, strict=True)) for row in t['records']]


def pack(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(',', ':')).replace('<', r'\u003c')


def write_html(element):
    return html.tostring(element, encoding='unicode', method='html', with_tail=False)


def clean(el):
    return ' '.join(el.text_content().split())


def head(kind, description):
    return f'''<!doctype html>
<html lang="ko"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#0a2938">
<title>One Armed Drivers · {kind} | Product Teardown Lab</title>
<meta name="description" content="{esc(description)}">
<link rel="stylesheet" href="assets/base.css">
'''


def header(current):
    def page(href, name):
        active = ' aria-current="page"' if href == current else ''
        return f'<a href="{href}.html"{active}>{name}</a>'
    return f'''<a class="skip" href="#main">본문 바로가기</a>
<header class="mast">
<div class="mast-inner">
<a class="home" href="{HOME}" aria-label="전체 보고서로 돌아가기">
<svg width="28" height="28" viewBox="0 0 32 32" aria-hidden="true">
<rect width="32" height="32" rx="7" fill="#0c3442"/><path d="M7 25 13 7M25 25 19 7" stroke="white" stroke-width="2.4"/>
<path d="M16 25V6" stroke="#ffd063" stroke-width="2" stroke-dasharray="5 3 4 2 3"/></svg>
<span>Product Teardown Lab</span><b>전체 목록</b></a>
<nav class="switch" aria-label="화면 선택">{page("report", "웹 보고서")}{page("explorer", "데이터 탐색기")}</nav>
</div><div id="progress"></div></header>'''


def dialog():
    return '''<dialog class="viewer" id="viewer" aria-labelledby="view-caption">
<div class="viewer-top"><span id="view-count"></span><div>
<button id="prev-pic" type="button" aria-label="이전 이미지">←</button>
<button id="next-pic" type="button" aria-label="다음 이미지">→</button>
<button id="zoom" type="button" aria-pressed="false">확대</button>
<button id="close-pic" type="button" autofocus>닫기 ×</button></div></div>
<div class="viewer-stage"><img id="view-picture" alt=""></div>
<div id="view-caption"></div></dialog>'''


def still(img, caption):
    src = img.get('src')
    alt = esc(img.get('alt'))
    if src.endswith('.svg'):
        doc = etree.parse(str(ROOT / src))
        w,h = (doc.getroot().get(i) for i in ('width','height'))
    else:
        with Image.open(ROOT / src) as pic:
            w, h = pic.size
    classes = ['photo']
    if src.endswith('.svg'):
        classes.append('sketch')
    elif int(w) < 300:
        classes.append('crop')
    elif int(w) / int(h) < 1.1:
        classes.append('square')
    path = esc(src)
    loading = 'fetchpriority="high"' if 'official-' in src else 'loading="lazy" decoding="async"'
    credit = write_html(caption).removeprefix('<em>').removesuffix('</em>')
    return f'''<figure class="{' '.join(classes)}">
<button type="button" class="magnify" aria-label="{alt} 크게 보기">
<img src="{path}" alt="{alt}" width="{w}" height="{h}" {loading}>
<span aria-hidden="true">⤢</span></button>
<figcaption>{credit}</figcaption></figure>'''


def figures(items):
    out = []
    for i in range(0, len(items), 2):
        part = items[i:i+2]
        out.append('<div class="pair">' + ''.join(part) + '</div>' if len(part) == 2 else part[0])
    return '\n'.join(out)


def transform(tree):
    for a in tree.xpath('.//a[@href]'):
        href = a.get('href')
        if href.startswith('https://'):
            a.set('target','_blank')
            a.set('rel','noopener noreferrer')
            if 'youtube.com/watch' in href and '&t=' in href:
                a.set('class','time-link')
        if href.startswith('explorer.html'):
            a.set('class','record-link')
    for table in tree.xpath('.//table'):
        titles = [clean(el) for el in table.xpath('thead/tr/th')]
        for th in table.xpath('thead/tr/th'):
            th.set('scope','col')
        for tr in table.xpath('tbody/tr'):
            for cell, label in zip(tr, titles, strict=True):
                cell.set('data-col',label)
        table.set('class','cols'+str(len(titles)))
    return tree


def md_tree(s):
    parser = MarkdownIt('commonmark', {'html': True}).enable('table')
    return transform(html.fragment_fromstring(parser.render(s),create_parent='div'))


def tag_labels(text):
    labels = ['확인','관찰','추정','해석','미확인']
    return re.sub(r'\[(확인|관찰|추정|해석|미확인)\]',
                  lambda m: f'<span class="label label-{labels.index(m[1])}">{m[0]}</span>',text)


def nav_markup():
    links = []
    for n,(key,name) in enumerate(GUIDE.items()):
        if key in PARTS:
            links.append(f'<b class="group">{PARTS[key]}</b>')
        links.append(f'<a href="#{key}"><span>{n:02d}</span>{name}</a>')
    return '<nav class="chapter-links" aria-label="목차">' + ''.join(links) + '</nav>'


def opening(md):
    tree = md_tree(md)
    title = clean(tree.find('h1'))
    assert title == TITLE
    intro = clean(tree.find('p'))
    call = clean(tree.find('blockquote')[1]).replace('[해석] ','')
    image = still(tree.xpath('p/img')[0],tree.xpath('p/em')[0])
    lists = tree.findall('ul')
    picks = []
    for i,(li, to) in enumerate(zip(lists[0].findall('li'),('damage','test','shop'),strict=True),1):
        marker = li.find('.//strong')
        picks.append(f'''<li><a href="#{to}"><strong><i>{i:02d}</i>{clean(marker)} <span>↘</span></strong>
<span>{esc(marker.tail.strip())}</span></a></li>''')
    added = ''.join('<p>' + esc(li.text or '') + ''.join(write_html(el) + esc(el.tail or '') for el in li) + '</p>'
                    for li in (lists[1] if len(lists) > 1 else []))
    if added:
        added = f'<div class="take"><b>추가 분석에서 더해진 판단</b><div>{added}</div></div>'
    return f'''<section id="verdict" class="opening">
<div class="hero"><div class="wrap hero-inner">
<div class="hero-copy">
<div class="eyebrow"><span>ROBLOX</span><b> / </b>VEHICLE SIM<b> / </b>2027. 01. 01</div>
<h1>One Armed Drivers <small>[ALPHA]</small></h1>
<p>{esc(intro)}</p>
<div class="stats"><a href="#reference">플레이 영상 7편</a><a href="explorer.html#timeline">판독 장면 343개</a><a href="#test">실험 제안 9개</a></div>
</div>{image}</div></div>
<div class="wrap decisions">
<div class="take"><b>핵심 인사이트 · 결론</b><span>{esc(call)}</span></div>
<ul>{''.join(picks)}</ul>{added}</div></section>'''


def hands(data):
    rows = records(data,'samples')
    names = ['운전대','페달','눈','정비','주유','기타','미확인']
    values = Counter(r['손 위치 분류'] for r in rows)
    buttons = []
    for r in rows:
        group = r['손 위치 분류']
        text = esc(f'{r["시각"]} · {group} · {int(r["거리(m)"]):,}m')
        buttons.append(f'<a class="hand h{names.index(group)}" href="explorer.html#samples/{r["ID"]}" '
                       f'title="{text}" aria-label="{text}">{group[0]}</a>')
    key = ''.join(f'<span><i class="h{n}"></i>{name} <b>{values[name]}</b></span>'
                  for n,name in enumerate(names))
    return f'''<div class="widget hand-strip">
<div class="widget-head"><b>B · 30초 간격으로 본 손 위치</b><a href="explorer.html#samples">표본 37개 ↗</a></div>
<div class="hand-grid">{''.join(buttons)}</div>
<div class="hand-axis"><span>00:15</span><span>09:15</span><span>18:15</span></div>
<div class="key">{key}</div>
<p>왼쪽부터 재생 순서다. 칸을 선택하면 해당 장면의 근거가 열린다.</p>
</div>'''


def budget(data):
    parts = {r['ID']: r for r in records(data, 'workshop')}
    ids = ['WS11','WS14','WS16','WS09','WS25','WS26','WS17']
    options = ''.join(f'<option value="{i}" data-price="{parts[i]["정비소 표시가 $"]}">'
                      f'{esc(parts[i]["품목·행동"])} · &#36;{parts[i]["정비소 표시가 $"]}</option>' for i in ids)
    return f'''<div class="widget calculator" id="budget">
<div class="widget-head"><b>정비소 예산 계산기</b><span class="tiny">게임 내 달러</span></div>
<p>장면을 고른 뒤 금액이나 부품을 바꿔 보세요. 각 선택에서 지갑에 남는 돈을 계산합니다.</p>
<div class="presets" role="group" aria-label="거래 사례">
<button type="button" data-case="4,0,1,WS11" aria-pressed="true">B · 주유 후</button>
<button type="button" data-case="2,5,0,WS26" aria-pressed="false">C · 지폐 정리 후</button>
<button type="button" data-case="6,0,0,WS16" aria-pressed="false">C · 와이퍼 선택</button></div>
<div class="cash-fields"><label>처음 지갑 ($)<input id="purse" type="number" min="0" max="9999" step="1" inputmode="numeric" value="4"></label>
<label>추가 입금 ($)<input id="added" type="number" min="0" max="9999" step="1" inputmode="numeric" value="0"></label>
<label>주유 지출 ($)<input id="spent" type="number" min="0" max="9999" step="1" inputmode="numeric" value="1"></label>
<label>부품과 표시 가격<select id="part">{options}</select></label></div>
<div class="cash-result" role="status" aria-live="polite" aria-atomic="true"><span id="balance">$4 + $0 − $1 = $3</span>
<strong id="outcome">$1 부족</strong></div>
<div class="widget-foot"><span id="assumption">B의 주유와 구매 시도</span>
<a id="part-source" href="explorer.html#workshop/WS11">가격 근거 ↗</a></div>
<p>실제 거래를 바탕으로 한 산술 비교다. 주유량이나 부품의 효과까지 예측하지 않는다.</p>
</div>'''


def badge_map(data):
    targets = [(int(r['한 판 목표 m']),r['ID']) for r in records(data,'badges') if r['한 판 목표 m']]
    dots = ''.join(f'<a aria-label="{m:,}m 배지" href="explorer.html#badges/{i}" '
                   f'style="left:{m / 250:.1f}%" title="{m:,}m"></a>' for m,i in targets)
    return f'''<div class="widget badge-map" data-targets="{esc(pack(targets))}">
<div class="widget-head"><b>다음 거리 배지까지</b><a id="next-badge" href="explorer.html#badges/BA08">10,000m 배지 ↗</a></div>
<div class="range-values"><label for="distance">한 판 주행 거리 <output id="d-value">9,239m</output></label>
<span id="remaining" role="status">761m 남음</span></div>
<div class="mile-track"><div id="miles" style="width:36.956%"></div>{dots}</div>
<input type="range" min="0" max="25000" step="1" value="9239" id="distance" aria-label="한 판 주행 거리(m)">
<div class="mile-scale"><span>0</span><span>5천</span><span>1만</span><span>1.5만</span><span>2만</span><span>2.5만 m</span></div>
<div class="presets" role="group" aria-label="거리 사례">
<button data-m="941" aria-pressed="false">눈길 · 941m</button>
<button data-m="3595" aria-pressed="false">G · 3,595m</button>
<button data-m="9239" aria-pressed="true">C · 9,239m</button>
<button data-m="10000" aria-pressed="false">10,000m</button></div>
<p>눈금의 점은 배지 조건이다. 거리를 바꿔도 실제 획득 여부나 순위는 알 수 없다.</p></div>'''


def market(data):
    rows = records(data,'ccu')
    values = [int(r['동시접속자 수']) for r in rows]
    dates = [datetime.fromisoformat(r['표본 시각 UTC']) for r in rows]
    peak = values.index(max(values))
    def x(idx):
        return round(66 + idx*702/(len(rows)-1),2)
    def y(v):
        return round(229 - v*195/45000,2)
    coords = ' '.join(f'{x(i)},{y(v)}' for i,v in enumerate(values))
    lines = []
    for v in range(0,45000,10000):
        lines.append(f'<path d="M66 {y(v)}H768"/><text x="55" y="{y(v)+5}" text-anchor="end">{v//10000}{"만" if v else ""}</text>')
    for i,d in enumerate(dates):
        if d.hour == 11 and d.minute == 0:
            lines.append(f'<text x="{x(i)}" y="257" text-anchor="middle">{d.month}/{d.day}</text>')
    v=values[peak]
    stream = [[r['ID'],d.strftime('%m/%d %H:%M'),v] for r,d,v in zip(rows,dates,values)]
    return f'''<div id="history" class="widget history">
<div class="widget-head"><b>동시 접속자 추이</b><span class="tiny">Maven · 30분 간격 · UTC</span></div>
<svg viewBox="0 0 802 270" aria-labelledby="chart-title chart-desc" role="img" id="plot">
<title id="chart-title">2026년 12월 27일~2027년 1월 1일 동시 접속자 수</title>
<desc id="chart-desc">12월 30일 오후 6시 최고 40,802명, 다음 날 신규 도로 사건 공식 일정 시작 부근 36,181명, 마지막 1월 1일 11시 28,660명.</desc>
<defs><linearGradient id="shade" x1="0" x2="0" y1="0" y2="1"><stop stop-color="#149888" stop-opacity=".25"/><stop offset="1" stop-color="#149888" stop-opacity=".02"/></linearGradient></defs>
<g class="grid">{''.join(lines)}</g>
<polygon points="66,229 {coords} 768,229" fill="url(#shade)"/>
<polyline points="{coords}" fill="none" stroke="#087467" stroke-width="3" stroke-linejoin="round"/>
<path d="M{x(210)} 30V229" stroke="#bf611a" stroke-dasharray="5 4" stroke-width="2"/>
<text class="event-note" x="{x(210)-5}" y="23" text-anchor="end">신규 도로 사건 일정</text>
<circle cx="{x(peak)}" cy="{y(v)}" r="4" fill="#075849"/>
<text class="peak-label" x="{x(peak)-9}" y="{y(v)-10}" text-anchor="end">40,802</text>
<g id="cursor" transform="translate({x(peak)} {y(v)})"><line y2="{229-y(v)}" stroke="#102e3c" stroke-dasharray="2 3"/><circle r="6" fill="#fff" stroke="#102e3c" stroke-width="3"/></g></svg>
<div class="chart-actions"><button type="button" id="chart-prev" aria-label="한 표본 전">←</button>
<div role="status"><span id="chart-day">12/30 18:00</span><strong id="chart-value">40,802명</strong></div>
<button id="chart-next" type="button" aria-label="한 표본 후">→</button>
<a id="chart-link" href="explorer.html#ccu/{rows[peak]['ID']}">표본 보기 ↗</a></div>
<input type="range" min="0" max="{len(rows)-1}" value="{peak}" id="chart-index" aria-label="동시 접속 표본 시각">
<div class="presets" role="group" aria-label="관측 시점">
<button data-point="{peak}" aria-pressed="true">구간 최고</button>
<button data-point="210" aria-pressed="false">일정 시작 부근</button>
<button data-point="212" aria-pressed="false">종료 부근</button>
<button data-point="242" aria-pressed="false">마지막 표본</button></div>
<p>날짜 눈금은 각 날짜 11시다. 점을 선택하거나 슬라이더를 옮겨 해당 시각의 수치를 확인할 수 있다.</p>
<script type="application/json" id="points">{pack(stream)}</script></div>'''


def chapter(key, n, markup, data):
    tree = md_tree(markup)
    first = tree[0]
    level = 'h2' if key == 'reference' else 'h3'
    assert first.tag == level
    title = clean(first)
    widgets = {'hands': hands, 'badges': badge_map, 'market':market, 'budget':budget}
    body = []
    pictures = []
    idx = 1
    while idx < len(tree):
        el = tree[idx]
        idx += 1
        if el.tag == 'p' and el.find('img') is not None:
            pictures.append(still(el.find('img'), tree[idx].find('em')))
            idx += 1
            continue
        if pictures:
            body.append(figures(pictures))
            pictures = []
        if el.tag is etree.Comment:
            token = el.text.strip()
            if token.startswith('widget:'):
                body.append(widgets[token.split(':')[1]](data))
        elif el.tag == 'table':
            body.append(f'<div class="table-wrap">{write_html(el)}</div>')
        else:
            if el.tag == 'p' and len(el) == 1 and el[0].tag == 'em':
                el.set('class','footnote')
            body.append(write_html(el))
    body.append(figures(pictures))
    prose = tag_labels('\n'.join(body))
    part = ''
    if key in PARTS:
        anchor = re.sub(r'[^\w -]', '', PARTS[key]).replace(' ', '-')
        part = f'<h2 class="part" id="{anchor}">{PARTS[key]}</h2>\n'
    return f'''{part}<section id="{key}" class="chapter">
<div class="chapter-index"><span>{n:02d}</span>{GUIDE[key] if key != "reference" else "조사 방법과 출처"}</div>
<{level} class="title">{esc(title)}</{level}>
{prose}</section>'''


def report(data):
    source = (ROOT/'report.md').read_text(encoding='utf-8')
    intro, rest = re.split(r'<!-- contents -->.*?<!-- /contents -->',source,flags=re.S)
    standard.validate(md_tree(re.sub(r'(?m)^<a id=.*\n','',source)), 'one-armed-drivers')
    parts = re.split(r'<a id="([a-z]+)"></a>\s*',re.sub(rf'(?m)^(## (\d.*|{standard.EXTRA})|---)\n','',rest))[1:]
    assert parts[::2] == list(GUIDE)[1:]
    chapters = [chapter(key,n,markup,data) for n,(key,markup)
                in enumerate(zip(parts[::2],parts[1::2],strict=True),1)]
    description = source.splitlines()[2]
    return head('웹 보고서',description) + f'''<link rel="stylesheet" href="assets/reader.css">
<script defer src="assets/reader.js"></script><script defer src="assets/lightbox.js"></script></head>
<body class="reader">{header('report')}
<main id="main">{opening(intro)}
<div class="wrap essay">
<aside class="contents" aria-label="보고서 탐색"><div class="toc-wrap">
<button class="toggle" id="toc-toggle" aria-controls="toc" aria-expanded="false">
<span>목차</span><b id="current-section">핵심 판단</b><i aria-hidden="true">⌄</i></button>
<div class="toc" id="toc"><div class="toc-heading">보고서 목차</div>
{nav_markup()}<a class="toc-action" href="explorer.html">데이터 탐색기 <span>↗</span></a></div></div></aside>
<article>{''.join(chapters)}
<footer class="end"><a href="#verdict">↑ 처음으로</a><a href="explorer.html">데이터 탐색기 →</a></footer></article>
</div></main>
{dialog()}</body></html>
'''


def explorer(data):
    count = sum(len(t['records']) for t in data.values())
    options = []
    menu = []
    downloads = []
    for group, entries in SECTIONS.items():
        menu.append(f'<h3>{group}</h3>')
        options.append(f'<optgroup label="{group}">')
        for key, title, _, __ in entries:
            size = len(data[key]['records'])
            menu.append(f'<a href="#{key}" data-set="{key}"><span>{title}</span><small>{size}</small></a>')
            downloads.append(f'<a href="data/{key}.csv">{title}</a>')
            options.append(f'<option value="{key}">{title} ({size}행)</option>')
        options.append('</optgroup>')
    desc = f'One Armed Drivers의 플레이, 정산, 상품과 출처를 {len(data)}개 표에서 검색합니다.'
    return head('데이터 탐색기',desc) + f'''<link rel="stylesheet" href="assets/explorer.css">
<script defer src="assets/explorer.js"></script><script defer src="assets/lightbox.js"></script></head>
<body class="explorer">{header('explorer')}
<main id="main" class="space">
<div class="intro">
<div><h1>One Armed Drivers <span>데이터 탐색기</span></h1>
<p>2027. 01. 01 기준 &nbsp;·&nbsp; 표 {len(data)}개 &nbsp;·&nbsp; {count:,}행</p></div>
<div class="shortcuts" aria-label="추천 장면"><span>바로 보기</span>
<a href="#timeline/B0923">$1 부족</a><a href="#finishes/FN02">9,239m</a><a href="#prerun/PS08">19 Robux</a></div>
</div>
<noscript>검색하려면 JavaScript가 필요합니다. 자료별 원본 CSV를 열 수도 있습니다.<div class="nojs">{' · '.join(downloads)}</div></noscript>
<div class="layout">
<aside class="data-nav"><div class="side-head"><h2>자료 목록</h2><span>{len(data)}</span></div>
<nav aria-label="자료별 표">{''.join(menu)}</nav></aside>
<section class="desk" aria-labelledby="dataset">
<label class="which">자료 선택<select id="picker">{''.join(options)}</select></label>
<div class="desk-head">
<div><h2 id="dataset">플레이 타임라인</h2><span id="total"></span></div>
<a id="csv" href="data/timeline.csv" download>원본 CSV ↓</a></div>
<p id="explain"></p>
<div class="tools">
<div class="searchbox">
<svg aria-hidden="true" viewBox="0 0 24 24"><circle cx="10" cy="10" r="6.5"/><path d="m15 15 6 6"/></svg>
<input id="query" type="search" aria-label="자료 검색" placeholder="ID, 거리, 부품 또는 설명 검색" autocomplete="off" enterkeyhint="search">
<button type="button" id="clear" aria-label="검색어 지우기" hidden>×</button></div>
<label class="all"><input id="global" type="checkbox">전체 표에서 검색</label>
<label class="status"><span class="sr">검증 상태</span><select id="tag">
<option value="">모든 상태</option><option>확인</option><option>관찰</option><option>추정</option>
<option>해석</option><option>미확인</option></select></label></div>
<div class="sort-row"><div id="matches" role="status" aria-live="polite" aria-atomic="true"></div>
<div class="sort-controls">
<select id="sort-field" aria-label="정렬 기준"></select>
<button id="order" type="button">오름차순 ↑</button>
<button id="reset" type="button">초기화</button></div></div>
<div class="split">
<div class="list">
<div class="rows" id="rows">
<table><caption class="sr" id="grid-title">검색 결과</caption>
<thead id="fields"></thead><tbody id="results"></tbody></table>
<div id="empty" hidden><strong>일치하는 기록이 없습니다.</strong>
<p>검색어를 줄이거나 다른 자료를 선택하세요.</p>
<button id="clear-filters">필터 초기화</button></div></div>
<div class="pages"><button id="back-page" type="button" aria-label="이전 페이지">← 이전</button>
<span id="page-state"></span><button type="button" id="next-page" aria-label="다음 페이지">다음 →</button>
<button type="button" id="download">검색 결과 CSV ↓</button></div>
<p class="help">ID나 행을 선택하면 전체 열과 출처를 볼 수 있습니다. 여러 단어를 띄어 쓰면 모두 포함한 행을 찾습니다. 빈칸은 —로 표시합니다.</p>
</div>
<aside id="detail" aria-label="선택 기록" tabindex="-1">
<div class="detail-bar"><b id="chosen"></b><button type="button" id="copy-link">링크 복사</button>
<button id="close-detail" type="button" aria-label="상세 보기 닫기">닫기 ×</button></div>
<div id="share-status" role="status"></div><div id="record"></div></aside>
</div></section></div></main>
<dialog id="drawer" aria-label="선택한 기록"></dialog>
{dialog()}<script id="tables" type="application/json">{pack(data)}</script>
</body></html>
'''


def build():
    data = datasets()
    return {'report.html': report(data), 'explorer.html': explorer(data)}


if __name__ == '__main__':
    for name, markup in build().items():
        (ROOT/name).write_text(markup, encoding='utf-8')
        print(name, len(markup.encode('utf-8')), 'bytes')
