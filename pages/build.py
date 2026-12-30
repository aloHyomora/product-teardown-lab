"""Build a curated GitHub Pages tree into an empty output directory."""
import base64
import csv
import json
import re
import shutil
import sys
from html import escape
from pathlib import Path
from urllib.parse import urlsplit
from lxml import html, etree
from markdown_it import MarkdownIt

HERE = Path(__file__).resolve().parent
REPORTS = HERE.parent / 'reports'
OUT = Path(sys.argv[1]).resolve()
WEB = OUT / 'reports'
REPO = 'https://github.com/aloHyomora/product-teardown-lab'
ROAD = 'road-to-area-51'
SVE = 'sve-audit'
SNIPE = 'snipe-for-animals'
md = MarkdownIt('commonmark', {'html': False}).enable('table').enable('strikethrough')
editions = [
    ('report', '경영진용 역기획', '488a3438', ['첫 버전의 결정', '실험 판정 기준']),
    ('integrated', '후속 검증 통합', '759fe574', ['포획 후 행동', '비교 화면과 반응']),
    ('followup', '후속 검증', '938ead75', ['채택 기준', '공개 장면 검증', '시즌 활동']),
    ('final', '최종 역기획', '59922590', ['구현 순서', '영상 시각', '지출 사례', '기록 범위', '검증 우선순위', '역할별 가설'])
]
sve_labels = {
    'vehicles':'탈것 13종', 'onboarding':'첫 플레이', 'reset':'초기화와 보존', 'levels':'레벨별 성장 비용',
    'walk':'속도 설정 잔차', 'ABC':'성장 구조 비교', 'systems':'시스템 평가', 'experiments':'비교 실험',
    'bm-audit':'판매 상품', 'market-peers':'시장과 비교 게임',
    **{'read-'+k:'영상 '+k+' 재판독' for k in 'RFSD'},
    'delta-76':'재판독 차이', 'prior-review':'선행 주장 검증', 'images':'본문 이미지', 'links':'외부 링크 점검',
    'game-levels':'선행 자료 · 레벨', 'game-states':'선행 자료 · 상태', 'bm-checks':'선행 자료 · 승리'
}

def markdown(s):
    # Closing punctuation immediately before a Korean suffix can prevent emphasis.
    return re.sub(r'\*\*([^*<>\n]{1,100})\*\*',r'<strong>\1</strong>',md.render(s))

def put(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding='utf-8')

def render(tag):
    return html.tostring(tag, encoding='unicode')

def plain(tag):
    return ' '.join(tag.text_content().split())

def frame(title, content, tools, script=''):
    return f'''<!doctype html><html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="referrer" content="no-referrer">
<title>{escape(title)} · Product Teardown Lab</title><link rel="stylesheet" href="../../lab.css"></head>
<body><header class="mast"><div class="bar"><a class="brand" href="../../" aria-label="전체 보고서 목록"><span class="mark"></span>Product Teardown Lab</a>
<nav class="tools"><a href="../../">전체 보고서</a>{tools}</nav></div></header>{content}{script}</body></html>'''

def explorer(folder, title, tables, note):
    data = json.dumps(tables, ensure_ascii=False, separators=(',',':')).replace('<', r'\u003c')
    content = f'''<main class="desk">
<div class="label">데이터 탐색기</div><h1>{title}</h1><p class="note">{note}</p>
<div class="filters"><label>자료 선택<select id="source"></select></label>
<label>검색<input type="search" id="query" placeholder="모든 열에서 검색" autocomplete="off"></label>
<button id="reset">초기화</button></div>
<div class="counts"><strong id="total" role="status"></strong><span id="sourceLink"></span></div>
<div class="grid" role="region" tabindex="0" aria-label="검색 결과"><table><thead id="head"></thead><tbody id="rows"></tbody></table></div>
<div class="pager"><button id="back">이전</button><span id="page"></span><button id="next">다음</button></div>
</main>'''
    script = f'<script id="records" type="application/json">{data}</script><script src="../../explorer.js"></script>'
    put(WEB/folder/'explorer.html', frame(title+' · 데이터 탐색기', content, '<a href="report.html">웹 보고서</a>', script))
    print(folder, len(tables), 'datasets',sum(len(t['rows']) for t in tables.values()),'rows')

def document(folder, stem, title, tree, toc='', subtitle=''):
    for table in tree.xpath('.//table'):
        wrapper = html.Element('div', {'class':'scroll', 'tabindex':'0'})
        table.addnext(wrapper)
        wrapper.append(table)
    nav = ''
    for i, h in enumerate(tree.xpath('.//h2'), 1):
        h.set('id',f's{i}')
        nav += f'<a href="#s{i}">{escape(plain(h))}</a>'
    content = f'''<main class="reader"><aside class="rail">{toc}<details open><summary>이 문서의 목차</summary>{nav}</details></aside>
<article class="prose">{subtitle}{render(tree)}<a href="#" class="up">맨 위로 ↑</a></article></main>'''
    tools = ('<a href="report.html">웹 보고서</a>' if stem!='report' else '')+'<a href="explorer.html">데이터 탐색기</a>'
    put(WEB/folder/(stem+'.html'), frame(title, content, tools, '<script src="../../reader.js"></script>'))

def snipe():
    tables = {}
    sources, passages = [], []
    for stem, edition, prefix, labels in editions:
        path, = REPORTS.glob('pm-'+prefix+'*.md')
        tree = html.fragment_fromstring(markdown(path.read_text()), create_parent='div')
        title = plain(tree.find('h1'))
        toc = '<strong>Snipe For Animals</strong>'+''.join(
            f'<a href="{slug}.html"'+(' aria-current="page"' if slug==stem else '')+f'>{name}</a>'
            for slug, name, *_ in editions)
        section = ''
        for i, el in enumerate(list(tree),1):
            if el.tag=='h2':
                section = plain(el)
                continue
            if el.tag=='h1':
                continue
            el.set('id', f'p{i}')
            goto = f'{stem}.html#p{i}'
            if plain(el) and el.tag!='table':
                passages.append([edition, section, plain(el), goto])
            for a in el.xpath('.//a[@href]'):
                sources.append([edition, section, plain(a), a.get('href'), goto])
        for i, (table,label) in enumerate(zip(tree.xpath('.//table'), labels, strict=True),1):
            key = f'{stem}-{i}'
            header = [plain(c) for c in table.xpath('.//th')]
            rows = [[plain(c) for c in tr.xpath('./td')]+[f"{stem}.html#{table.get('id')}"] for tr in table.xpath('.//tbody/tr')]
            tables[key] = dict(label=label+' · '+edition, headers=header+['본문'], rows=rows)
            link = html.Element('a', {'href':'explorer.html#'+key,'class':'tableLink'})
            link.text = '이 표 탐색하기 →'
            table.addnext(link)
        for image in tree.xpath('.//img'):
            src = image.get('src')
            image.set('loading','lazy')
            if src.startswith('images/'):
                image.set('src', '../'+src)
            else:
                assert src.startswith('https://')
        document(SNIPE, stem, title, tree, toc, '<div class="label">SNIPE FOR ANIMALS &nbsp; / &nbsp; '+edition+'</div>')
    tables['sources'] = dict(label='인용 출처',headers=['보고서','절','인용 내용','외부 출처','본문'],rows=sources)
    tables['text'] = dict(label='본문 문단',headers=['보고서','절','본문 내용','위치'],rows=passages)
    explorer(SNIPE,'Snipe For Animals',tables,'보고서 4편의 표 13개와 인용 출처, 본문 문단을 검색합니다. 같은 근거가 여러 보고서에서 인용될 수 있습니다.')

def speed_links(s):
    def replace(m):
        href = m[1]
        if href.startswith('../speed-vehicle-evolve-20261230/'):
            return 'title="선행 원본은 현재 자료에 포함되지 않음"'
        if href.startswith('../pm-'):
            href = 'report.html'
        elif href.endswith('.csv'):
            assert href[:-4] in sve_labels
            href = 'explorer.html#'+href[:-4]
        elif href.endswith('.md'):
            href = href[:-3]+'.html'
        elif href.startswith('raw/') or href.endswith(('.png','.json')):
            href = REPO+('/tree/' if href.endswith('/') else '/blob/')+'main/reports/sve-audit/'+href
        return f'href="{href}"'
    return re.sub(r'href="(?!http|#)([^"]+)"', replace, s)

def speed():
    src, dst = REPORTS/SVE, WEB/SVE
    dst.mkdir(parents=True)
    for photo in src.glob('review-*.png'):
        shutil.copyfile(photo,dst/photo.name)
    for path in src.glob('*.html'):
        page = path.read_text().replace('<nav><strong>PRODUCT TEARDOWN LAB</strong>',
            '<nav><strong><a href="../../">← 전체 보고서</a></strong><a style="font-weight:750;color:#006658" href="explorer.html">데이터 탐색기 ↗</a>')
        put(dst/path.name, speed_links(page))
    for stem in ['README','game','bm','direction','visual','market','qa-independent']:
        s = (src/(stem+'.md')).read_text()
        if stem=='README':
            s = s.split('## 검토 화면')[0]
            s = re.sub(r'압축본을.*?인터넷 연결이 필요하다\.', '표 링크를 누르면 데이터 탐색기에서 해당 자료가 열린다.', s)
        tree = html.fragment_fromstring(speed_links(markdown(s)), create_parent='div')
        document(SVE, stem, plain(tree.find('h1')), tree, '<strong>+1 Speed Vehicle Evolve</strong><a href="README.html">근거 자료 색인</a><a href="QA.html">검증 기록</a>')
    tables = {}
    assert {f.stem for f in src.glob('*.csv')}==set(sve_labels)
    for key, label in sve_labels.items():
        with (src/(key+'.csv')).open(encoding='utf-8-sig',newline='') as f:
            header, *rows = csv.reader(f)
        assert all(len(row)==len(header) for row in rows)
        tables[key] = dict(label=label, headers=header, rows=rows)
    explorer(SVE,'+1 Speed Vehicle Evolve',tables,'영상의 재생 시각과 실제 플레이 시간은 다릅니다. 선행 자료와 재판독 결과가 다르면 재판독 결과를 우선합니다. <a href="README.html">자료 안내</a>')

def road():
    src, dst = REPORTS/ROAD, WEB/ROAD
    for name in ['figures','data','output/pdf']:
        shutil.copytree(src/name,dst/name)
    imgs = {p.read_bytes():p for p in (src/'figures').iterdir() if p.suffix in ('.jpg','.svg')}
    def external(m):
        p = imgs[base64.b64decode(m[1])]
        if p.suffix=='.jpg':
            key = p.stem
            w,h = dims[key]
        else:
            w,h = etree.parse(str(p)).getroot().get('viewBox').split()[-2:]
        return f'<img loading="lazy" width="{w}" height="{h}" src="figures/{p.name}"'
    import PIL.Image
    dims={}
    for p in imgs.values():
        if p.suffix=='.jpg':
            with PIL.Image.open(p) as image:
                dims[p.stem]=image.size
    home = '<a href="../../" style="font-size:14px;font-weight:650">← 전체 보고서</a>'
    page = (src/'report.html').read_text()
    page, count = re.subn(r'<img src="data:image/[^;]+;base64,([^"]+)"', external, page)
    assert count==95
    page = page.replace('loading="lazy"', 'fetchpriority="high"', 1)
    page = page.replace('<aside class="shell">','<aside class="shell">'+home)
    put(dst/'report.html',page)
    page = (src/'explorer.html').read_text()
    page = page.replace('<aside id="side">','<aside id="side"><div style="padding:12px 18px 0;color:white">'+home.replace('style="','style="color:inherit;')+'</div>')
    put(dst/'explorer.html',page)
    shutil.copyfile(src/'report.md',dst/'report.md')

def check():
    ids={}
    links=[]
    for path in OUT.rglob('*.html'):
        tree=html.parse(str(path), parser=html.HTMLParser(encoding='utf-8',huge_tree=True))
        ids[path]=set(tree.xpath('//*[@id]/@id'))
        for href in tree.xpath('//@href|//@src'):
            prop=urlsplit(href)
            if prop.scheme:
                assert prop.scheme in ('http','https','data') and prop.hostname not in ['localhost','127.0.0.1'],href
            elif href:
                dest=(path.parent/prop.path).resolve() if prop.path else path
                if dest.is_dir():
                    dest=dest/'index.html'
                assert dest.is_relative_to(OUT) and dest.is_file(), (path,href)
                if prop.fragment and dest.name!='explorer.html':
                    links.append((dest,prop.fragment))
    for dest,frag in links:
        assert frag in ids[dest],(dest,frag)
    print('Checked',len(ids),'pages and',len(links),'static anchors')

if __name__=='__main__':
    OUT.mkdir(exist_ok=True,parents=True)
    if any(OUT.iterdir()):
        sys.exit('Choose an empty output directory')
    put(OUT/'.nojekyll','')
    for name in ['lab.css','index.html','explorer.js','reader.js']:
        shutil.copyfile(HERE/name,OUT/name)
    (WEB/'images').mkdir(parents=True)
    for image in (REPORTS/'images').iterdir():
        if image.name.startswith(('sve-','snipe-')) and image.suffix in {'.jpg','.webp','.png'}:
            shutil.copyfile(image,WEB/'images'/image.name)
    snipe()
    speed()
    road()
    check()
