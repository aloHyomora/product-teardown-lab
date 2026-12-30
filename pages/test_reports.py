"""Isolated fixture builds never put sample reports into the deployment."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from lxml import html

import build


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
        self.fixture('new-game/report.md', '# Game & Lab\n\n[성장](#성장)\n\n## 성장\n\n'
                     '![화면](images/첫%20장면.png)\n\n[장면](https://example.org)\n\n'
                     '|보상|비용|\n|---|---|\n|승리|11|\n')
        self.fixture('new-game/images/첫 장면.png','image')
        self.fixture('new-game/data/items.csv','\ufeffID,설명\n001,"한 줄, 두 줄"\n')
        self.fixture('new-game/notes.md', 'not part of the report')
        folder, path = next(build.discover())
        card = build.new_report(folder,path,4)
        self.assertIn('Game &amp; Lab',card)
        self.assertFalse((self.web/folder/'notes.md').exists())
        records = self.data(folder)
        self.assertEqual(records['table-1']['rows'][0][:2],['승리','11'])
        self.assertEqual(records['csv-2']['rows'],[['001','한 줄, 두 줄']])
        self.assertEqual(records['sources']['rows'][0][1],'https://example.org')
        self.assertIn('explorer.html#table-1',(self.web/folder/'report.html').read_text())

    def test_ready_html_wins_and_keeps_custom_explorer(self):
        self.fixture('demo/report.html','<title>Demo</title><p>Reader</p>')
        self.fixture('demo/report.md','# Duplicate')
        self.fixture('demo/explorer.html','<title>Explorer</title>')
        self.fixture('demo/assets/graph.js','// graph')
        build.library()
        self.assertIn('보고서 <b>7</b>',(self.out/'index.html').read_text())
        for file in ['report.html','explorer.html','assets/graph.js']:
            self.assertEqual((self.src/'demo'/file).read_bytes(),(self.web/'demo'/file).read_bytes())

    def test_html_without_explorer(self):
        self.fixture('images/first.png','image')
        self.fixture('demo/report.html','<title>Demo</title><p>Starter</p><img src="../images/first.png">')
        build.library()
        self.assertEqual(self.data('demo')['text']['rows'][0][1],'Starter')
        self.assertTrue((self.web/'images/first.png').is_file())

    def test_pm_with_shared_image_ignores_drafts_and_existing_reports(self):
        self.fixture('pm-new.md','# 새 게임 — 최종 보고서\n\n![경로](images/game.jpg)\n\n본문')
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
        self.fixture('demo/report.md','# Demo')
        self.fixture('demo/data/bad.csv','ID,Name\n1\n')
        with self.assertRaisesRegex(ValueError,'bad.csv'):
            build.library()


if __name__ == '__main__':
    unittest.main()
