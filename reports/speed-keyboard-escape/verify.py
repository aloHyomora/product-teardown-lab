"""Recalculate public claims offline from this report's published CSV snapshots.

Run python reports/speed-keyboard-escape/verify.py with pages/requirements.txt.
This checks calculations and generated documents, not live services or gameplay.
"""
from collections import defaultdict
from datetime import datetime, timedelta
from decimal import Decimal, localcontext
from statistics import mean, median

from render import HOME, PANELS, article, explorer, load_data


def close(actual, saved, precision=5):
    assert abs(actual - float(saved)) <= 0.5001 * 10**-precision, (actual, saved)


def check_hours(t):
    for name in ['market_hours', 'refresh_hours']:
        rows = t[name]['rows']
        start = datetime.fromisoformat(rows[0][1])
        assert len(rows) == 720
        assert all(datetime.fromisoformat(r[1]) == start + timedelta(hours=i)
                   for i, r in enumerate(rows))
    pre = t['market_hours']['rows']
    last = t['refresh_hours']['rows']
    assert [r[1:3] for r in pre[3:]] == [r[1:3] for r in last[:-3]]
    summary = {r[0]: r for r in t['market_summary']['rows']}
    for i, window in enumerate([pre] + [pre[n:n+168] for n in range(48, 720, 168)], 1):
        actual = [int(r[2]) for r in window]
        saved = summary[f'MS{i:02}']
        assert len(actual) == int(saved[4])
        for fn, col in [(mean, 5), (median, 6), (min, 7), (max, 9)]:
            close(fn(actual), saved[col])
    for code, include in [('MS09O', lambda r: r[6] != '등록 24시간'),
                          ('MS13O', lambda r: r[3] != '일')]:
        hourly = [int(r[2]) for r in pre if include(r)]
        assert len(hourly) == int(summary[code][4])
        close(mean(hourly), summary[code][5])
    snapshot = {r[0]: r[2] for r in t['refresh']['rows']}
    for column, index in [(2, 6), (3, 13)]:
        hourly = [float(r[column]) for r in last]
        recent, prior = mean(hourly[-168:]), mean(hourly[-336:-168])
        values = [mean(hourly), median(hourly), recent, prior,
                  100 * (recent/prior - 1), min(hourly), max(hourly)]
        for i, value in enumerate(values, index):
            close(value, snapshot[f'CK{i:02}'])
        print(last[-1][1], t['refresh_hours']['headers'][column], [round(x, 2) for x in values])


def check_peers(t):
    sources = {r[0]: r for r in t['peer_sources']['rows']}
    assert sources['K00'][2:5] == ['95082159892680', '9584852943', 'SecretVerse Studio']
    assert len(sources) == len({r[3] for r in sources.values()}) == 18
    assert not any(r[2] == '81245647985532' for r in sources.values())
    observations = t['peer_samples']
    for r in t['peers']['rows']:
        i = observations['headers'].index(r[0])
        hours = defaultdict(list)
        for sample in observations['rows']:
            if sample[i] != '':
                hours[sample[1][:13]].append(float(sample[i]))
        assert len(hours) == int(r[11])
        if not r[3]:
            assert r[2] == '보류' and len(hours) == 46
            continue
        # Weight hours equally even when recent hours have more observations.
        avg = mean(mean(samples) for samples in hours.values())
        close(avg, r[3], 2)
        grade = next(g for n, g in [(10000,'S'), (3000,'A'), (1000,'B'), (100,'C'), (0,'D')]
                     if avg >= n)
        assert r[2].startswith(grade)
    print('18 games · hourly estimates, coverage and grades')


def check_growth(t):
    def q(level):
        return Decimal(100) * Decimal('1.15')**(level-1)

    with localcontext() as context:
        context.prec = 110
        cumulative = [0]
        for n, r in enumerate(t['curve']['rows'], 1):
            need = round(q(n))
            assert [int(v) for v in r[1:5]] == [n, need, cumulative[-1], cumulative[-1]+need]
            cumulative.append(cumulative[-1]+need)
        units = ['1', 'K', 'M', 'B', 'T', 'Qa']
        for r in t['levels']['rows']:
            level = int(r[2])
            unit = 1000**units.index(r[4])
            shown = Decimal(r[3].removesuffix(r[4]) if unit > 1 else r[3])
            assert round(q(level)/unit, 2 if unit > 1 else 0) == shown
            assert int(r[9]) == (10 + 2*level if r[1] == '1' else level//2 - 10)
            assert int(r[12]) == cumulative[level-1]
        for r in t['level_check']['rows']:
            shown = Decimal(r[6].removesuffix(r[9]))
            assert round(q(int(r[4])) / 10**int(r[10]), 2) == shown
        for r in t['scenario']['rows']:
            if int(r[2]) > 10:
                assert not any(r[6:10])
                continue
            total = int(60 * int(r[2]) * Decimal(r[3]) * Decimal(r[4]) * Decimal(r[5]))
            level = sum(c <= total for c in cumulative)
            assert [int(v) for v in r[6:9]] == [total, level, 10 + 2*level]
    first = [r for r in t['seconds']['rows'] if r[1] == 'K' and 0 <= float(r[4]) <= 60]
    assert len(first) == 61
    increases = [int(r[12]) for r in first[1:]]
    assert sum(increases) == int(first[-1][11]) == 510
    assert sum(i > 0 for i in increases) == 53
    assert sum(int(r[6]) > int(l[6]) for l, r in zip(first, first[1:])) == 4
    for r in t['traversal']['rows']:
        time = float(r[5]) - float(r[4])
        speed = (float(r[6]) + float(r[7])) / 2
        close(time, r[9])
        close(speed*time, r[11], 2)
    print('Growth · 251 levels, 71 + 7 observations, 20 scenarios, 60 seconds, 4 traversals')


def check_report(t):
    for key in ('questions', 'factors'):
        headers = t[key]['headers']
        for row in t[key]['rows']:
            name = row[headers.index('연결 자료')]
            value = row[headers.index('근거 ID')]
            assert any(r[0] == value for r in t[name]['rows'])
    products = t['products']['rows']
    assert len(products) == len({r[19] for r in products}) == 319
    assert all(r[23] == '9584852943' for r in products)
    assert len(t['systems']['rows']) == 50
    assert sum(r[2] == '포함' for r in t['systems']['rows']) == 10
    assert len(t['questions']['rows']) == 40 and len(t['factors']['rows']) == 20
    actual = (HOME / 'explorer.html').read_text('utf-8')
    expected = '\n'.join(s.rstrip() for s in explorer(t).splitlines()) + '\n'
    assert actual == expected, 'explorer.html is stale. Run render.py'
    body, _, _ = article()
    ids = body.xpath('.//@id')
    assert len(set(ids)) == len(ids) and set(PANELS) <= set(ids)
    assert len(body.xpath('.//details[contains(@class, "qa")]')) == 40
    print(len(t), 'CSV tables ·', sum(len(v['rows']) for v in t.values()),
          'rows · the article and explorer match the source')


if __name__ == '__main__':
    tables = load_data()
    check_hours(tables)
    check_peers(tables)
    check_growth(tables)
    check_report(tables)
