"""Build a curated GitHub Pages tree into an empty output directory."""
import base64
import csv
import json
import re
import shutil
import sys
from html import escape
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit
from lxml import html, etree
from markdown_it import MarkdownIt
import community

HERE = Path(__file__).resolve().parent
REPORTS = HERE.parent / 'reports'
OUT = Path(sys.argv[1]).resolve() if __name__ == '__main__' else HERE / '_site'
WEB = OUT / 'reports'
REPO = 'https://github.com/aloHyomora/product-teardown-lab'
ROAD = 'road-to-area-51'
SVE = 'sve-audit'
SNIPE = 'snipe-for-animals'
reactions = community.read_rows(community.SOURCE)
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
    if folder in reactions:
        tables['community'] = community.dataset(reactions[folder])
        tables['sample'] = community.study.dataset(community.samples[folder])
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
        if not h.get('id'):
            h.set('id', f's{i}')
        nav += f"""<a href="#{escape(h.get('id'))}">{escape(plain(h))}</a>"""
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
        for i, table in enumerate(tree.xpath('.//table'),1):
            label = labels[i-1] if i<=len(labels) else f'표 {i}'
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
    explorer(SNIPE,'Snipe For Animals',tables,f'보고서 {len(editions)}편의 표 {len(tables)-2}개와 인용 출처, 본문 문단을 검색합니다. 같은 근거가 여러 보고서에서 인용될 수 있습니다.')

def speed_links(s):
    def replace(m):
        href = m[1]
        if href.startswith('../speed-vehicle-evolve-20261230/'):
            return 'title="선행 원본은 현재 자료에 포함되지 않음"'
        if href.startswith('../pm-'):
            href = 'report.html'
        elif href.endswith('.csv'):
            assert (REPORTS/SVE/href).is_file()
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
    names = sorted(f.stem for f in src.glob('*.csv'))
    for key in dict.fromkeys([*sve_labels, *names]):
        label = sve_labels.get(key, key)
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
    assert count>0, "No Road to Area 51 images found"
    page = page.replace('loading="lazy"', 'fetchpriority="high"', 1)
    page = page.replace('<aside class="shell">','<aside class="shell">'+home)
    put(dst/'report.html',page)
    page = (src/'explorer.html').read_text()
    page = page.replace('<aside id="side">','<aside id="side"><div style="padding:12px 18px 0;color:white">'+home.replace('style="','style="color:inherit;')+'</div>')
    put(dst/'explorer.html',page)
    shutil.copyfile(src/'report.md',dst/'report.md')

# Folder reports and PM submissions share the same reader and data explorer.
ASSETS = {'.jpg','.jpeg','.webp','.png','.gif','.svg','.avif','.pdf','.css',
          '.js','.json','.csv','.woff','.woff2','.mp4','.webm'}
RESERVED = {ROAD, SVE, SNIPE, 'images'}
LEGACY_PM = [x[2] for x in editions] + ['5e6201ea']

def discover():
    for folder in sorted(REPORTS.iterdir()):
        if not folder.is_dir() or folder.name in RESERVED or folder.name.startswith(('.', '_')):
            continue
        if (folder/'.draft').exists():
            continue
        for file in ['report.html', 'report.md']:
            path = folder/file
            if path.is_file():
                yield folder.name, path
                break
    for path in sorted(REPORTS.glob('pm-*.md')):
        if any(path.stem.startswith('pm-'+key) for key in LEGACY_PM):
            continue
        raw = path.read_text(encoding='utf-8-sig').lstrip()
        if not raw.startswith('# ') or re.search(r'(?i)초안|미완성|\bdraft\b', raw.splitlines()[0]+' '+path.stem):
            continue
        yield path.stem, path

def copy_asset(path, target):
    if not path.resolve().is_relative_to(REPORTS.resolve()) or not target.resolve().is_relative_to(WEB.resolve()):
        raise ValueError(f'Asset outside reports: {path}')
    target.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(path, target)

def package_files(folder):
    src = REPORTS/folder
    for path in sorted(src.rglob('*')):
        rel = path.relative_to(src)
        if not path.is_file() or any(part.startswith('.') for part in rel.parts):
            continue
        if path.suffix.lower() in ASSETS and (len(rel.parts)==1 or rel.parts[0] in
                {'data','assets','figures','images','output','css','js','fonts'}):
            copy_asset(path, WEB/folder/rel)
    if (src/'explorer.html').is_file():
        copy_asset(src/'explorer.html', WEB/folder/'explorer.html')

def attach_files(tree, path):
    for el in tree.xpath('.//*[@src or @href]'):
        attr = 'src' if el.get('src') is not None else 'href'
        url = urlsplit(el.get(attr))
        if url.scheme or url.netloc or not url.path:
            continue
        file = (path.parent/unquote(url.path)).resolve()
        if not file.is_relative_to(REPORTS.resolve()):
            raise ValueError(f'{path.name} links outside reports: {url.path}')
        if file==path:
            el.set(attr, 'report.html'+('#'+url.fragment if url.fragment else ''))
        elif file.suffix.lower() in ASSETS:
            relative = file.relative_to(REPORTS.resolve())
            copy_asset(file, WEB/relative)
            if path.parent==REPORTS:
                el.set(attr,'../'+el.get(attr))
        elif file.suffix=='.md' and file.is_file():
            el.set(attr, REPO+'/blob/main/reports/'+quote(file.relative_to(REPORTS).as_posix())+('#'+url.fragment if url.fragment else ''))

def collect(tree, folder, md_source):
    tables, text, sources = {}, [], []
    section = ''
    for i, node in enumerate(tree.xpath('.//h2|.//h3|.//p|.//li[not(p)]|.//table'), 1):
        if node.tag in ('h2','h3'):
            section = plain(node)
            continue
        if not plain(node):
            continue
        if md_source:
            node.set('id',f'p{i}')
        target = 'report.html'+('#'+node.get('id') if node.get('id') else '')
        if node.tag!='table':
            text.append([section,plain(node),target])
            continue
        rows = [[plain(cell) for cell in tr.xpath('./td|./th')] for tr in node.xpath('./tr|./thead/tr|./tbody/tr')]
        if not rows:
            continue
        width = max(map(len,rows))
        if node.xpath('.//tr[1]/th'):
            header = rows.pop(0)
        else:
            header = [f'열 {n+1}' for n in range(width)]
        key = f'table-{len(tables)+1}'
        tables[key] = dict(label=f'표 {len(tables)+1} · {section or header[0]}',
            headers=header+['']*(width-len(header))+['본문'],
            rows=[row+['']*(width-len(row))+[target] for row in rows])
        if md_source:
            link=html.Element('a',{'href':'explorer.html#'+key,'class':'tableLink'})
            link.text='이 표 탐색하기 →'
            node.addnext(link)
    for a in tree.xpath('.//a[@href]'):
        if a.get('href').startswith(('https://','http://')):
            sources.append([plain(a),a.get('href')])
    src = REPORTS/folder
    for path in sorted([*src.glob('*.csv'), *(src/'data').glob('**/*.csv')]):
        if path.name.startswith('.'):
            continue
        with path.open(encoding='utf-8-sig',newline='') as f:
            header,*rows = (row for row in csv.reader(f) if row)
        if any(len(row)!=len(header) for row in rows):
            raise ValueError(f'Inconsistent CSV columns in {path}')
        tables['csv-'+str(len(tables)+1)] = dict(label=path.relative_to(src).as_posix(),headers=header,rows=rows)
    if sources:
        tables['sources']=dict(label='인용 출처', headers=['내용','링크'],rows=sources)
    if text or not tables:
        tables['text']=dict(label='본문 문단',headers=['절','내용','본문'],rows=text or [['',plain(tree),'report.html']])
    return tables

def new_report(folder, path, number):
    if not re.fullmatch(r'[\w-][\w.-]*', folder):
        raise ValueError(f'Use a URL-friendly report folder name: {folder}')
    if (WEB/folder/'report.html').exists() or folder in RESERVED:
        raise ValueError(f'Duplicate report destination: {folder}')
    raw=path.read_text(encoding='utf-8-sig')
    is_md=path.suffix=='.md'
    if path.parent!=REPORTS:
        package_files(folder)
    if is_md:
        tree=html.fragment_fromstring(markdown(raw),create_parent='div')
        seen=set()
        for i, h in enumerate(tree.xpath('.//h1|.//h2|.//h3|.//h4'),1):
            slug=re.sub(r'[^\w -]','',plain(h).lower()).replace(' ','-') or f's{i}'
            key=slug
            n=1
            while key in seen:
                key=f'{slug}-{n}'
                n+=1
            seen.add(key)
            h.set('id',key)
        attach_files(tree,path)
    else:
        tree=html.document_fromstring(raw,parser=html.HTMLParser(huge_tree=True))
        # HTML exports may reuse the PM team's shared screenshot directory.
        for url in tree.xpath('.//img/@src'):
            if url.startswith('../images/'):
                file = (path.parent/unquote(urlsplit(url).path)).resolve()
                if file.is_relative_to(REPORTS/'images') and file.suffix.lower() in ASSETS:
                    copy_asset(file, WEB/file.relative_to(REPORTS))
    headings=tree.xpath('.//h1') or tree.xpath('.//title')
    title=plain(headings[0]) if headings else folder
    if not title or not plain(tree):
        raise ValueError(f'Empty report: {path}')
    summary=next((plain(p) for p in tree.xpath('.//blockquote/p|.//p') if len(plain(p))>=12),'')
    summary=summary[:100]+'…' if len(summary)>100 else summary
    if not (WEB/folder/'explorer.html').exists():
        tables=collect(tree,folder,is_md)
        explorer(folder,escape(title),tables,'보고서에서 추출한 자료를 검색합니다.')
    if is_md:
        document(folder,'report',title,tree,'<strong>'+escape(title)+'</strong>')
    else:
        put(WEB/folder/'report.html',raw)
    root='reports/'+quote(folder)+'/'
    cover=next((root+f.name for f in sorted((WEB/folder).glob('cover.*'))
                if f.suffix.lower() in {'.webp','.jpg','.jpeg','.png'}),None)
    if not cover:
        cover=next((root+image for image in tree.xpath('.//img/@src')
                    if not urlsplit(image).scheme and not image.startswith('/') and
                    (WEB/folder/unquote(urlsplit(image).path)).is_file()),None)
    visual=f'<img loading="lazy" alt="" src="{escape(cover)}">' if cover else f'<span class="issue">ROBLOX / {number:02}</span>'
    return f'''<article class="game">
<a class="cover" href="{root}report.html" aria-label="{escape(title)}">{visual}</a>
<div class="description"><div class="meta">{number:02} &nbsp; / &nbsp; 게임 역기획</div>
<h2>{escape(title)}</h2><p>{escape(summary)}</p>
<div class="actions"><a href="{root}report.html">웹 보고서 <span>→</span></a><a href="{root}explorer.html">데이터 탐색기</a></div>
</div></article>'''

def library():
    template=(HERE/'index.html').read_text()
    cards=[new_report(folder,path,i) for i,(folder,path) in enumerate(discover(),4)]
    result=template.replace('{{games}}',str(3+len(cards))).replace('{{reports}}',str(2+len(editions)+len(cards)))
    put(OUT/'index.html',result.replace('<!-- additional reports -->','\n'.join(cards)))
    print(f'Published {len(cards)} additional reports')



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
                dest=(path.parent/unquote(prop.path)).resolve() if prop.path else path
                if dest.is_dir():
                    dest=dest/'index.html'
                assert dest.is_relative_to(OUT) and dest.is_file(), (path,href)
                if prop.fragment and dest.name!='explorer.html':
                    links.append((dest,unquote(prop.fragment)))
    for dest,frag in links:
        assert frag in ids[dest],(dest,frag)
    print('Checked',len(ids),'pages and',len(links),'static anchors')

if __name__=='__main__':
    if any(p.is_symlink() for p in REPORTS.rglob('*')):
        sys.exit('Symlinks are not supported in reports')
    OUT.mkdir(exist_ok=True,parents=True)
    if any(OUT.iterdir()):
        sys.exit('Choose an empty output directory')
    put(OUT/'.nojekyll','')
    for name in ['lab.css','explorer.js','reader.js']:
        shutil.copyfile(HERE/name,OUT/name)
    (WEB/'images').mkdir(parents=True)
    for image in (REPORTS/'images').iterdir():
        if image.name.startswith(('sve-','snipe-')) and image.suffix in {'.jpg','.webp','.png'}:
            shutil.copyfile(image,WEB/'images'/image.name)
    snipe()
    speed()
    road()
    library()
    community.publish(OUT, reactions)
    check()
