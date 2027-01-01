import tempfile
import unittest
from pathlib import Path

from lxml import html

import community


class CommunityTests(unittest.TestCase):
    def setUp(self):
        self.groups = community.read_rows(community.SOURCE)

    def test_links_in_editorial_comparisons(self):
        template = html.fromstring((community.HERE/'community.html').read_text(encoding='utf-8'))
        ids = {'#voice-'+r['ID'] for rows in self.groups.values() for r in rows}
        for href in template.xpath('//*[@class="signals"]//a/@href'):
            self.assertIn(href, ids)

    def test_reader_explorer_and_date_filter_share_one_record(self):
        for slug, rows in self.groups.items():
            table = community.dataset(rows)
            for r, values in zip(rows,table['rows'],strict=True):
                card = html.fromstring(community.card(r, True))
                self.assertEqual(len(values),len(table['headers']))
                self.assertEqual(values[-1],'report.html#'+card.get('id'))
                self.assertEqual(values[-2],card.xpath('.//a/@href')[-1])
                self.assertEqual(card.get('data-date'), r['날짜'] if r['날짜 기준']=='게시' else '')
                self.assertEqual(card.get('data-slug'),slug)

    def test_unsafe_links_or_duplicate_ids_are_rejected(self):
        header, row, *_ = community.SOURCE.read_text(encoding='utf-8-sig').splitlines()
        with tempfile.TemporaryDirectory() as d:
            path = Path(d)/'rows.csv'
            for body in [[row,row],[row.replace('https:', 'javascript:')]]:
                path.write_text('\n'.join([header,*body]),encoding='utf-8')
                with self.assertRaises(ValueError):
                    community.read_rows(path)
