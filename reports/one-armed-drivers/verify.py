"""Check the article and explorer and reproduce the report's numeric comparisons."""
from __future__ import annotations

import json
import re
import unittest
from collections import Counter
from datetime import datetime, timedelta
from statistics import median
from urllib.parse import urlsplit

from lxml import html
from PIL import Image

from render import ROOT, GUIDE, TITLE, article, build, datasets, records, md_tree


def mmss(seconds):
    return f'{seconds // 60:02d}:{seconds % 60:02d}'


class ReportTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = datasets()
        cls.rows = {k: records(cls.data, k) for k in cls.data}
        cls.by_id = {row['ID']: row for group in cls.rows.values() for row in group}
        cls.pages = {'explorer.html': (ROOT / 'explorer.html').read_text(encoding='utf-8')}
        cls.explorer = html.fromstring(cls.pages['explorer.html'])
        cls.report, cls.head, cls.tail = article()

    def test_rebuild(self):
        for filename, markup in build().items():
            self.assertTrue(self.pages[filename] == markup, f'Run render.py to update {filename}')
        self.assertTrue(json.loads(self.explorer.get_element_by_id('tables').text) == self.data)
        self.assertEqual(self.report.find('.//h1').text_content(), TITLE)
        self.assertNotIn('**', self.report.text_content())
        self.assertEqual([i for i in self.report.xpath('.//h1/@id | .//h2/@id | .//h3/@id') if i in GUIDE], list(GUIDE))
        for tree in (self.report, self.explorer):
            ids = tree.xpath('//@id')
            self.assertEqual(len(set(ids)), len(ids))
        for markup in (self.pages['explorer.html'], self.head, self.tail):
            for rel in re.findall(r'<(?:script|link)[^>]* (?:src|href)="([^"]+)"', markup):
                self.assertTrue((ROOT / rel).is_file(), rel)
        # The shared table of contents replaces the one written for GitHub readers.
        source = md_tree(re.sub(r'<!-- contents -->.*?<!-- /contents -->', '',
                                (ROOT / 'report.md').read_text(encoding='utf-8'), flags=re.S))
        self.assertFalse(set(source.xpath('//a/@href')) - set(self.report.xpath('//a/@href')))
        self.assertEqual(len(source.xpath('//table')), len(self.report.xpath('//table')))
        self.assertEqual(source.xpath('//img/@src'), self.report.xpath('//img/@src'))

    def test_csv_and_navigation(self):
        self.assertEqual(set(self.data), {p.stem for p in (ROOT / 'data').glob('*.csv')})
        self.assertEqual(len(self.by_id), sum(map(len, self.rows.values())))
        ids = {key: {row['ID'] for row in group} for key, group in self.rows.items()}
        for key, table in self.data.items():
            fields = table['fields']
            self.assertTrue(set(table['columns'] + ['ID', '검증 상태', '본문']) <= set(fields))
            self.assertEqual(len(fields), len(set(fields)), key)
            for row in self.rows[key]:
                tag = row['ID']
                self.assertRegex(tag, r'^[A-Z]{1,3}\d{2,4}$')
                self.assertRegex(row['검증 상태'], r'^\[(확인|관찰|추정|해석|미확인)\]')
                self.assertIn(row['본문'], {'report.html#' + part for part in GUIDE}, tag)
                urls = [v for v in row.values() if v.startswith('https:')]
                self.assertTrue(urls and all(urlsplit(v).hostname and ' ' not in v for v in urls), tag)
                if row.get('이미지'):
                    self.assertTrue((ROOT / row['이미지']).is_file(), tag)
                for value in row.values():
                    if value not in urls:
                        for ref in re.findall(r'(?<![a-zA-Z0-9])[A-G]\d{1,4}(?!\d)', value):
                            self.assertIn(ref, ids['timeline'], tag)
        for tree in (self.report, self.explorer):
            for href in tree.xpath('//a/@href'):
                link = urlsplit(href)
                if not link.fragment or link.netloc:
                    continue
                if link.path == 'explorer.html' or (not link.path and tree is self.explorer):
                    key, _, item = link.fragment.partition('/')
                    if key == 'main':
                        continue
                    self.assertIn(key, ids, href)
                    if item:
                        self.assertIn(item, ids[key], href)
                else:
                    self.assertIn(link.fragment, self.report.xpath('//@id'), href)

    def test_images(self):
        images = self.report.xpath('//img')
        self.assertEqual(len(images), 39)
        used = Counter()
        for image in images:
            self.assertTrue(image.get('alt'))
            self.assertTrue(image.getparent().getnext().xpath('./em//a[@href]'))
            src = image.get('src')
            used[src] += 1
            if not src.endswith('.svg'):
                with Image.open(ROOT / src) as photo:
                    photo.verify()
        self.assertEqual(used, Counter(p.relative_to(ROOT).as_posix()
                                       for p in (ROOT / 'images').glob('*') if not p.name.startswith('.')))

    def test_video_timecodes(self):
        videos = {r['영상']: r for r in self.rows['videos']}
        counts = Counter()
        for row in self.rows['timeline']:
            video = row['영상']
            seconds = int(float(row['재생 초']))
            self.assertEqual(row['ID'], f'{video}{seconds:04d}')
            self.assertEqual(row['시각'], mmss(seconds))
            self.assertLessEqual(row['시각'], videos[video]['표시 길이'])
            self.assertEqual(row['출처 URL'], videos[video]['출처 URL'] + f'&t={seconds}s')
            counts[video] += 1
        self.assertEqual(counts, {letter: int(v['채택 장면 수']) for letter, v in videos.items()})
        self.assertEqual(sum(counts.values()), 343)
        for row in self.rows['systems']:
            for ref, url in [('근거 1', '첫 URL'), ('근거 2', '대조 URL')]:
                self.assertEqual(row[url], self.by_id[row[ref]]['출처 URL'], row['ID'])
        for group in ['workshop', 'prerun', 'samples', 'finishes', 'experiments']:
            for row in self.rows[group]:
                scene = self.by_id[row['타임라인']]
                self.assertEqual(row.get('출처 URL', row.get('근거 URL')), scene['출처 URL'], row['ID'])
                for column in ['거리 m', '거리(m)', '보유 달러', '보유 $', '현금($)', '연료(%)', '시각', '이미지']:
                    name = {'거리 m': '거리(m)', '보유 달러': '현금($)', '보유 $': '현금($)'}.get(column, column)
                    if row.get(column) and scene[name]:
                        self.assertEqual(row[column], scene[name], (row['ID'], name))

    def test_hand_samples(self):
        hands = self.rows['samples']
        for i, row in enumerate(hands):
            self.assertEqual(row['목표 시각'], mmss(i * 30 + 15))
            self.assertEqual(self.by_id[row['타임라인']]['정시 표본'], row['ID'])
        groups = [hands, hands[:12], hands[12:24], hands[24:], hands[::2], hands[1::2], hands[:-1]]
        for group, count in zip(groups, self.rows['counts'], strict=True):
            stats = Counter(r['손 위치 분류'] for r in group)
            for category in ['운전대', '페달', '돈', '눈', '정비', '주유', '기타', '미확인']:
                self.assertEqual(stats[category], int(count[category]))
            n = stats['운전대'] + stats['페달']
            self.assertEqual(len(group), int(count['합계']))
            self.assertEqual(round(100*n/len(group), 1), float(count['운전대와 페달 비율(%)']))

    def test_cash_and_tickets(self):
        for row in self.rows['ledger']:
            start, end = self.by_id[row['시작 장면']], self.by_id[row['종료 장면']]
            for name, scene in [('시작', start), ('종료', end)]:
                self.assertEqual(row[name + ' URL'], scene['출처 URL'])
                self.assertEqual(row[name + ' 거리(m)'], scene['거리(m)'])
            for unit, value, diff in [('$', '현금($)', '순변화($)'), ('%', '연료(%)', '순변화(%p)')]:
                a, b = row[f'전({unit})'], row[f'후({unit})']
                if a:
                    self.assertEqual(int(a), int(start[value]))
                if b:
                    self.assertEqual(int(b), int(end[value]))
                self.assertEqual(row[diff], str(int(b) - int(a)) if a and b else '')
        choices = self.report.xpath('//select[@id="part"]/option')
        for option in choices:
            part = self.by_id[option.get('value')]
            self.assertEqual(option.get('data-price'), part['정비소 표시가 $'])
        for preset, net in zip(self.report.xpath('//@data-case'), [-1, 1, 2], strict=True):
            start, gain, cost, key = preset.split(',')
            price = int(self.by_id[key]['정비소 표시가 $'])
            self.assertEqual(int(start) + int(gain) - int(cost) - price, net)
        for row in self.rows['finishes']:
            km = int(row['거리(m)']) // 1000
            self.assertEqual(km, int(row['완주한 km 수']))
            multiplier = {'흰색': 1, '금색': 2}[row['글자색']]
            self.assertEqual(int(row['표시 티켓']), km * multiplier)
        base = int(self.by_id['BA01']['누적 수여 건'])
        for row in self.rows['badges']:
            self.assertEqual(float(row['BA01 누적 대비 %']), round(int(row['누적 수여 건']) * 100 / base, 3))
        targets = [[int(r['한 판 목표 m']), r['ID']] for r in self.rows['badges'] if r['한 판 목표 m']]
        self.assertEqual(json.loads(self.report.xpath('//@data-targets')[0]), sorted(targets))

    def test_public_stats(self):
        def value(tag):
            return float(self.by_id[tag]['기록'])
        self.assertEqual(round(100 * value('FT11') / (value('FT11') + value('FT12')), 2), value('FT13'))
        for event in self.rows['events']:
            window = datetime.fromisoformat(event['종료 UTC']) - datetime.fromisoformat(event['시작 UTC'])
            self.assertEqual(window.total_seconds(), int(event['공개 공지 창(분)']) * 60)
        series = {}
        chart = []
        for row in self.rows['ccu']:
            dt = datetime.fromisoformat(row['표본 시각 UTC']).replace(second=0, microsecond=0)
            n = int(row['동시접속자 수'])
            series[dt] = n
            chart.append([row['ID'], dt.strftime('%m/%d %H:%M'), n])
        self.assertEqual(chart, json.loads(self.report.get_element_by_id('points').text))
        self.assertEqual(len(series), 243)
        self.assertEqual(max(series.values()), 40802)
        for row in self.rows['ccu_compare']:
            diffs = []
            for t, n in series.items():
                prior = t - timedelta(days=1)
                if t.date().isoformat() == row['비교일 UTC'] and prior in series:
                    diffs.append((n / series[prior] - 1) * 100)
            self.assertEqual(len(diffs), int(row['대응 표본 수']))
            self.assertEqual(sum(d > 0 for d in diffs), int(row['증가 쌍 수']))
            self.assertEqual(round(median(diffs), 2), float(row['전일 동시각 증감률 중앙값(%)']))
        for row in self.rows['overlap']:
            for name in ['Maven', 'Rolimon’s']:
                raw = self.by_id[row[name + ' 표본']]
                dt = datetime.fromisoformat(raw['표본 시각 UTC'])
                self.assertEqual(dt.strftime('%Y-%m-%d %H:%M'), row['시각 UTC'])
                self.assertEqual(raw['동시접속자 수'], row[name])
            diff = abs(int(row['Maven']) - int(row['Rolimon’s']))
            self.assertEqual(diff, int(row['절대 차이(명)']))
            self.assertEqual(round(100 * diff / int(row['Maven']), 6), float(row['절대 차이율(%)']))
        self.assertEqual(len(self.rows['reactions']), sum(int(r['발췌 건수']) for r in self.rows['sampling']))


if __name__ == '__main__':
    unittest.main(verbosity=2)
