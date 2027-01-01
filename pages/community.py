"""Publish one reviewed set of observations into the readers and comparison page."""
import csv
import re
import shutil
from collections import defaultdict
from datetime import date
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

import study

samples = study.read()
HERE = Path(__file__).resolve().parent
SOURCE = HERE/'reactions.csv'
FIELDS = ['ID','경로','게임','날짜','날짜 기준','자료','근거','주제','반응','관찰','해석','검증 지표','원문']
# Custom readers already have curated comment tables with stable, linked record IDs.
CUSTOM = {'one-armed-drivers': ('market','reactions'),
          'speed-keyboard-escape': ('shorts','comments'),
          'road-to-area-51': ('c22','community')}
SNIPE = 'snipe-for-animals'


def read_rows(path):
    groups = defaultdict(list)
    ids = set()
    with path.open(encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != FIELDS:
            raise ValueError(f'{path}: unexpected columns')
        for row in reader:
            url = urlsplit(row['원문'] or '')
            if (None in row or not all(row.values()) or row['ID'] in ids
                    or not re.fullmatch(r'[a-z0-9-]+',row['경로'])
                    or not re.fullmatch(r'[A-Z][A-Z0-9-]+',row['ID'])
                    or row['날짜 기준'] not in ('게시','관찰')
                    or url.scheme != 'https' or not url.hostname):
                raise ValueError(f'{path}:{reader.line_num} invalid community row')
            date.fromisoformat(row['날짜'])
            ids.add(row['ID'])
            groups[row['경로']].append(row)
    return groups


def card(row, compare=False):
    r = {k:escape(v) for k,v in row.items()}
    slug = r['경로']
    anchor = 'c22' if slug == 'road-to-area-51' else 'community'
    name = (f'<a class="voice-name" href="reports/{slug}/report.html#{anchor}">{r["게임"]} ↗</a>'
            if compare else '')
    return f'''<div class="voice" id="voice-{r['ID']}" data-slug="{slug}" data-topic="{r['주제']}"
 data-type="{r['자료']}" data-tone="{r['반응']}" data-date="{r['날짜'] if r['날짜 기준']=='게시' else ''}">
{name}<div class="voice-top"><b>{r['주제']}</b> · {r['반응']} · {r['날짜']} {r['날짜 기준']}</div>
<p>{r['관찰']}</p><p class="voice-sub"><b>해석</b> {r['해석']}</p>
<p class="voice-sub"><b>검증 지표</b> {r['검증 지표']}</p>
<a class="voice-origin" target="_blank" rel="noopener noreferrer" href="{r['원문']}">{r['ID']} · {r['근거']} ↗</a></div>'''


def section(slug, rows):
    dataset = CUSTOM[slug][1] if slug in CUSTOM else 'sample'
    return f'''<div class="voices"><h3 id="community">유저 반응과 행동 패턴</h3>
<p class="voice-note">2027.01.02 기준 · 공개 사례를 요약했다. 관찰일은 자료를 확인한 날이다. 해석과 지표는 검증할 가설이며 전체 유저의 의견 분포는 알 수 없다.</p>
{study.section(samples[slug])}
<h4>기존 사례와 검증할 가설</h4>
{''.join(card(r) for r in rows)}
<div class="voice-links"><a href="explorer.html#{dataset}">자료 탐색기 →</a>
<a href="../../community.html?game={slug}&amp;pool=legacy#controls">기존 사례 모아보기</a>
<a href="../../community.html">다른 게임과 비교 →</a></div></div>'''


def insert_once(page, target, replacement):
    if page.count(target) != 1:
        raise ValueError(f'Expected one location for {target}')
    return page.replace(target, replacement, 1)


def add_to_reader(path, slug, rows):
    page = path.read_text(encoding='utf-8')
    css = '<link rel="stylesheet" href="../../community.css">'
    if slug == 'road-to-area-51':
        # Preserve the paginated 22nd chapter and its original comment analysis.
        slot = '<aside class="shell">'
        page = insert_once(page, slot, slot+'<a href="../../community.html?game=road-to-area-51">유저 반응 비교 ↗</a>')
        page = insert_once(page,'</head>',css+'</head>')
        pos = page.index('</h2>',page.index('id="c22"'))+5
        block = study.section(samples[slug])
        page = page[:pos]+'<div class="voices road-study">'+block+'</div>'+page[pos:]
    else:
        block = section(slug,rows)
        if slug == 'sve-audit':
            page = insert_once(page,'</style>','</style>'+css)
        else:
            page = insert_once(page,'</head>',css+'</head>')
        if slug in CUSTOM:
            key = CUSTOM[slug][0]
            start = page.index(f'<section id="{key}"')
            pos = page.index('</section>',start)
            page = page[:pos]+block+page[pos:]
            link = f'<a href="#{key}"><'
            end = page.index('</a>',page.index(link))+4
            page = page[:end]+'<a href="#community">유저 반응과 행동 패턴</a>'+page[end:]
        elif slug == 'sve-audit':
            page = insert_once(page,'<h2 id="s16">',block+'<h2 id="s16">')
            page = insert_once(page,'</nav>','<a href="report.html#community">유저 반응과 행동 패턴</a></nav>')
        else:
            # Put the observations immediately before the closing design decisions.
            headings = list(re.finditer(r'<h2 id="[^"]+">',page))
            pos = headings[-2].start()
            page = page[:pos]+block+page[pos:]
            page = insert_once(page,'<details open>', '<a href="#community">유저 반응과 행동 패턴</a><details open>')
    path.write_text(page,encoding='utf-8')


def dataset(rows):
    cols = ['ID','주제','반응','관찰','해석','검증 지표','날짜','날짜 기준','근거','원문']
    return dict(label='유저 반응과 행동 패턴',headers=cols+['본문'],
                rows=[[r[k] for k in cols]+['report.html#voice-'+r['ID']] for r in rows])


def publish(out, groups):
    if groups.keys() != samples.keys():
        raise ValueError('Community samples and case studies must cover the same games')
    study.write(out,samples)
    records = []
    for slug, rows in groups.items():
        root = out/'reports'/slug
        add_to_reader(root/'report.html',slug,rows)
        if slug in CUSTOM:
            path = root/'explorer.html'
            page = path.read_text(encoding='utf-8')
            link = f'<a href="../../community.html?game={slug}#controls">개별 발언 {len(samples[slug])}건 ↗</a>'
            if slug == 'road-to-area-51':
                slot = '<div class="sidetail">'
                page = insert_once(page,slot,slot+link+' ')
            else:
                page = insert_once(page,'</h1>','</h1>'+link)
            path.write_text(page,encoding='utf-8')
        if slug == SNIPE:
            for name in ['integrated','followup','final']:
                add_to_reader(root/(name+'.html'),slug,rows)
        records.extend(rows)
    for name in ('community.css','community.js'):
        shutil.copyfile(HERE/name, out/name)
    shutil.copyfile(SOURCE, out/'reactions.csv')
    template = (HERE/'community.html').read_text(encoding='utf-8')
    cards = ''.join(study.sample_card(r, True) for rows in samples.values() for r in rows)
    cards += ''.join(card(r, True) for r in records)
    (out/'community.html').write_text(template.replace('<!-- cases -->',cards),encoding='utf-8')
    print(f'Community: {len(groups)} games, {len(records)} case notes, {sum(map(len,samples.values()))} utterances')
