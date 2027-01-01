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


class SampleTests(unittest.TestCase):
    def test_observation_dates_are_not_posting_dates(self):
        study = community.study
        rows = [{'날짜기준':kind,'날짜':day} for kind,day in [
            ('관찰',study.AS_OF), ('게시','2026-12-03'), ('게시',study.RECENT)]]
        self.assertEqual(study.recent(rows),rows[2:])

    def test_video_and_thread_replies_share_sources(self):
        source = community.study.source
        self.assertEqual(source('https://youtu.be/x?lc=1'),
                         source('https://www.youtube.com/watch?v=x&lc=2'))
        self.assertEqual(source('https://www.reddit.com/r/r/comments/a/b/c'),
                         source('https://reddit.com/r/r/comments/a/b/'))

    def test_samples_match_report_notes_and_explorer(self):
        study = community.study
        groups = study.read()
        self.assertEqual(groups.keys(),community.read_rows(community.SOURCE).keys())
        for slug, rows in groups.items():
            self.assertGreaterEqual(study.sources(rows),2)
            self.assertTrue(set(study.EVIDENCE[slug]) <= {r['ID'] for r in rows})
            table = study.dataset(rows)
            for r, values in zip(rows,table['rows'],strict=True):
                card = html.fromstring(study.sample_card(r,True))
                self.assertEqual(len(values),len(table['headers']))
                self.assertEqual(values[-1],'report.html#'+card.get('id'))
                self.assertEqual(values[-2],card.xpath('.//a/@href')[-1])
                self.assertEqual(card.get('data-source'),r['출처묶음'])
                self.assertEqual(card.get('data-date'),r['날짜'] if r['날짜기준']=='게시' else '')

    def test_published_study_counts(self):
        # Revisiting the snapshot requires reviewing the narrative numbers too.
        study = community.study
        rows = [r for group in study.read().values() for r in group]
        self.assertEqual((len(rows),study.sources(rows),len(study.recent(rows))),(427,187,143))
        self.assertEqual(len({r['경로'] for r in study.recent(rows)}),10)
        self.assertEqual(sum(r['자료']=='시청자·클립' for r in rows),88)
        self.assertEqual(sum(r['수집']=='추가 조사' for r in rows),335)
