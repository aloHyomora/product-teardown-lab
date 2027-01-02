"""Turn report.md into the body of this report. pages/build.py adds the shared page around it."""
import json
import re
import sys
from pathlib import Path

from lxml import etree, html
from markdown_it import MarkdownIt

HOME = Path(__file__).resolve().parent
sys.path.insert(0, str(HOME.parents[1] / 'pages'))
import standard  # noqa: E402

NAME = 'Road to Area 51'
# Chapter addresses used by the explorer, the PDF and older links.
ANCHORS = {'언제 차를 세울 것인가': 'c00', '전체 목차': 'ccontents', '읽는 법과 조사 설계': 'cscope',
           '시스템 중요도와 의존 관계': 'crank', '최종 핵심 질문 20': 'cjudge', standard.REFERENCE: 'cref'}


def article():
    """Body, extra head markup and extra markup at the end of the page."""
    source = (HOME/'report.md').read_text(encoding='utf-8')
    # A page marker before a chapter address belongs to the chapter's former position.
    source = re.sub(r'<!-- page \d+ -->\s*<a id="[^"]+"></a>', '', source)
    parser = MarkdownIt('commonmark', {'html': True}).enable('table')
    tree = html.fragment_fromstring(parser.render(source), create_parent='div')
    tree.find('h1').text = NAME
    corpus = re.search(r'id="corpus">(.*?)</script>', (HOME/'explorer.html').read_text(encoding='utf-8'), re.S)[1]
    tables = json.loads(corpus)['db']
    for h in tree.iter('h2', 'h3'):
        title = standard.plain(h)
        chapter = re.match(r'CHAPTER (\d\d)\. ', title)
        if chapter:
            h.text = h.text[len(chapter[0]):]
            h.set('id', 'c'+chapter[1])
        elif title in ANCHORS:
            h.set('id', ANCHORS[title])
    for mark in tree.xpath('./comment()'):
        page = re.fullmatch(r' page (\d+) ', mark.text)
        place = mark.getnext()
        if page and place is not None and isinstance(place.tag, str) and not place.get('id'):
            place.set('id', f'pg{int(page[1])}')
        mark.drop_tree()
    for a in tree.xpath('.//a[starts-with(@href,"data/")]'):
        key, row = Path(a.get('href')).stem, a.attrib.pop('title', '')
        assert key in tables and (not row or row in tables[key]['ids']), (key, row)
        a.set('href', f'explorer.html#{key}'+(f'/{row}' if row else ''))
    for p in tree.xpath('./p[img]'):
        # Every picture gets its own line with the description as its caption.
        for img in p.xpath('./img'):
            line = etree.Element('p')
            line.append(etree.fromstring(etree.tostring(img, with_tail=False)))
            caption = etree.Element('p')
            etree.SubElement(caption, 'em').text = img.get('alt')
            p.addprevious(line)
            p.addprevious(caption)
        p.drop_tree()
    for h in tree.iter('h3'):
        addition = re.match(r'A(\d+)\. ', standard.plain(h))
        if addition:  # the explorer builds its chapter links as c + number
            h.getprevious().set('id', 'ca'+addition[1])
    standard.validate(tree, 'road-to-area-51')
    standard.heading_ids(tree)
    return tree, '', ''
