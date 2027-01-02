"""Isolated fixture builds never put sample reports into the deployment."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from lxml import html

import build
import standard


def report(title='Demo', *, skip=None, extra='', **sections):
    """A minimal report that follows the shared table of contents."""
    text = f'# {title}\n\n> **핵심 인사이트 · 결론**\n\n- 먼저 만들 것\n- 비교 실험할 것\n- 보류할 것\n\n'
    for i, name in enumerate(standard.NUMBERED, 1):
        if i != skip:
            text += f'## {name}\n\n'+sections.get(f's{i}', '본문')+'\n\n'
    return text+extra+'## Reference\n\n출처\n'


ADDED = '---\n\n## 추가 분석\n\n---\n\n### A1. 과금 비교\n\n*요청일 2027-01-01 · 질문: 얼마나 빠른가?*\n\n'

class ReportTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name).resolve()
        self.src = root/'reports'
        self.out = root/'site'
        self.src.mkdir()
        self.web = self.out/'reports'
        self.enterContext(patch.multiple(build, REPORTS=self.src, OUT=self.out, WEB=self.web))

    def fixture(self, path, body):
        build.put(self.src/path, body)

    def data(self, folder):
        tree = html.fromstring((self.web/folder/'explorer.html').read_text())
        return json.loads(tree.get_element_by_id('records').text)

    def test_markdown_csv_and_explorer(self):
        self.fixture('new-game/report.md', report('Game & Lab', s5='### 성장\n\n[성장](#성장)\n\n'
                     '![화면](images/첫%20장면.png)\n\n[장면](https://example.org)\n\n'
                     '[자료](explorer.html#file-items)\n\n|보상|비용|\n|---|---|\n|승리|11|\n'))
        self.fixture('new-game/images/첫 장면.png','image')
        self.fixture('new-game/data/items.csv','\ufeffID,설명\n001,"한 줄, 두 줄"\n')
        self.fixture('new-game/notes.md', 'not part of the report')
        folder, path = next(build.discover())
        card = build.new_report(folder,path,4)
        self.assertIn('Game &amp; Lab',card)
        self.assertFalse((self.web/folder/'notes.md').exists())
        records = self.data(folder)
        self.assertEqual(records['table-1']['rows'][0][:2],['승리','11'])
        self.assertEqual(records['file-items']['rows'],[['001','한 줄, 두 줄']])
        self.assertEqual(records['sources']['rows'][0][1],'https://example.org')
        self.assertIn('explorer.html#table-1',(self.web/folder/'report.html').read_text())

    def test_ready_html_wins_and_keeps_custom_explorer(self):
        self.fixture('demo/report.html','<title>Demo</title><p>Reader</p>')
        self.fixture('demo/report.md','# Duplicate')
        self.fixture('demo/explorer.html','<title>Explorer</title>')
        self.fixture('demo/assets/graph.js','// graph')
        build.library()
        self.assertIn('보고서 <b>4</b>',(self.out/'index.html').read_text())
        for file in ['report.html','explorer.html','assets/graph.js']:
            self.assertEqual((self.src/'demo'/file).read_bytes(),(self.web/'demo'/file).read_bytes())

    def test_html_without_explorer(self):
        self.fixture('images/first.png','image')
        self.fixture('demo/report.html','<title>Demo</title><p>Starter</p><img src="../images/first.png">')
        build.library()
        self.assertEqual(self.data('demo')['text']['rows'][0][1],'Starter')
        self.assertTrue((self.web/'images/first.png').is_file())

    def test_pm_with_shared_image_ignores_drafts_and_existing_reports(self):
        self.fixture('pm-new.md',report('새 게임 — 최종 보고서',s1='![경로](images/game.jpg)\n\n본문'))
        self.fixture('images/game.jpg','image')
        self.fixture('pm-notes.md','## 자료 후보')
        self.fixture('pm-more.md','# 초안')
        self.fixture('pm-5e6201ea-example.md','# Existing')
        self.fixture('unfinished/report.md','# Coming soon')
        self.fixture('unfinished/.draft','')
        self.fixture('notes/README.md','# Notes')
        self.assertEqual([folder for folder,_ in build.discover()],['pm-new'])
        build.library()
        self.assertIn('../images/game.jpg',(self.web/'pm-new/report.html').read_text())
        self.assertTrue((self.web/'images/game.jpg').is_file())

    def test_broken_local_reference_fails_checks(self):
        self.fixture('demo/report.html','<h1>Demo</h1><img src="missing.jpg">')
        build.new_report('demo',self.src/'demo/report.html',4)
        for asset in ['lab.css','explorer.js']:
            build.put(self.out/asset,'')
        build.put(self.out/'index.html','<p>Home</p>')
        with self.assertRaisesRegex(AssertionError,'missing.jpg'):
            build.check()

    def test_invalid_csv_fails_before_publication(self):
        self.fixture('demo/report.md',report())
        self.fixture('demo/data/bad.csv','ID,Name\n1\n')
        with self.assertRaisesRegex(ValueError,'bad.csv'):
            build.library()

    def rejects(self, text, message):
        self.fixture('demo/report.md',text)
        with self.assertRaisesRegex(ValueError,message):
            build.library()

    def test_standard_sections_are_required(self):
        self.rejects(report(skip=8),'빠진 절: 8. 소셜과 커뮤니티 운영')
        self.rejects(report(s8=''),'내용이 없는 절: 8. 소셜과 커뮤니티 운영')
        self.rejects(report(s3='본문\n\n## 첫 왕복\n\n본문'),'표준에 없는 절: 첫 왕복')
        self.rejects(report().replace('보류할 것','나중'),'보류할 것')

    def test_additions_need_rule_number_date_and_question(self):
        self.rejects(report(extra=ADDED.replace('A1.','A2.')),'번호가 A1이 아님')
        self.rejects(report(extra=ADDED.replace('---\n\n###','###')),'구분선')
        self.rejects(report(extra=ADDED.replace('질문','내용')),'요청일과 질문')

    def test_navigation_separates_additions_and_marks_gaps(self):
        self.fixture('demo/report.md',report(s8='> **미조사** · Discord 운영',extra=ADDED))
        build.library()
        nav = html.parse(str(self.web/'demo/report.html')).xpath('//aside//details')[0]
        self.assertEqual([b.text for b in nav.xpath('.//b')],['기본 보고서','추가 분석 1건'])
        self.assertEqual(nav.xpath('.//a[small]/@href'),['#8-소셜과-커뮤니티-운영'])
        self.assertEqual(len(nav.xpath('.//a')),13)

    def test_unknown_dataset_link_fails(self):
        self.rejects(report(s1='[자료](explorer.html#csv-3)'),'없는 자료로 연결됨')

    def test_custom_pages_share_the_section_headings(self):
        self.fixture('demo/report.html','<h1>Demo</h1><main><h2>자유 제목</h2></main>')
        with self.assertRaisesRegex(ValueError,'demo: 웹 보고서의 목차'):
            standard.check_page(self.src/'demo/report.html')
        sections = ''.join(f'<h2>{name}</h2>' for name in [*standard.NUMBERED,'Reference'])
        self.fixture('demo/report.html',f'<h1>Demo</h1><main>{sections}</main>')
        standard.check_page(self.src/'demo/report.html')


if __name__ == '__main__':
    unittest.main()
