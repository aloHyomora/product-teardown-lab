"""Collect the public facts of a Roblox game, save them as CSV and print only a short summary.

    python collect.py <game link | place id> [--slug folder-name] [--dry-run]
    python collect.py "game name"                    list games with that name, nothing is written
    python collect.py --peers <link> <link> ...      one line per game, nothing is written

Standard library only. A new game gets reports/<slug>/ with data, a cover and a report.md skeleton.
For a game that already has a report nothing is written, and its outline is printed instead.
"""
import argparse
import ast
import csv
import json
import re
import statistics
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
REPORTS = ROOT / 'reports'
KST = timezone(timedelta(hours=9))
TODAY = datetime.now(KST).strftime('%Y-%m-%d')
PAGES = 30  # Safety limit for paged lists.


def fetch(url, tries=3):
    request = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (teardown-collector)'})
    for n in range(tries):
        try:
            with urllib.request.urlopen(request, timeout=20) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code != 429 and e.code < 500 or n == tries - 1:
                raise
        except (urllib.error.URLError, TimeoutError):
            if n == tries - 1:
                raise
        time.sleep(2 * (n + 1))


def get(url):
    return json.loads(fetch(url))


def paged(url, rows, cursor, parameter):
    """Return every row of a paged list, and whether the list was cut short."""
    out, token = [], ''
    for _ in range(PAGES):
        page = get(url + (f'&{parameter}={token}' if token else ''))
        out += page.get(rows) or []
        token = page.get(cursor)
        if not token:
            return out, False
    return out, True


def search(name):
    url = 'https://apis.roblox.com/search-api/omni-search?pageType=all&sessionId=1&searchQuery='
    found = {c['universeId']: c for group in get(url + urllib.parse.quote(name)).get('searchResults', [])
             for c in group.get('contents', []) if c.get('rootPlaceId')}
    if not found:
        sys.exit(f'"{name}"로 찾은 게임이 없습니다. 게임 링크가 필요합니다.')
    print(f'링크가 아니라 이름이라 Roblox에서 "{name}"을 찾았습니다. 맞는 게임의 Place로 다시 실행하세요.')
    games = get('https://games.roblox.com/v1/games?universeIds=' + ','.join(str(u) for u in list(found)[:8]))['data']
    print('Place | 이름 | 제작자 | 동접 | 방문')
    for game in games:
        print(f'{game["rootPlaceId"]} | {clean(game["name"])} | {game["creator"]["name"]} | {game["playing"]:,} | {game["visits"]:,}')


def place_id(text):
    if re.fullmatch(r'\d+', text):
        return text
    found = re.search(r'roblox\.com/(?:[a-z]{2}(?:-[a-z]{2})?/)?games/(\d+)|[?&]placeId=(\d+)', text, re.I)
    if found:
        return found[1] or found[2]
    sys.exit('이 링크에서 게임 번호를 찾지 못했습니다. 공유 링크는 브라우저로 열어 '
             'https://www.roblox.com/games/숫자 형태의 주소를 확인한 뒤 다시 실행하세요.')


def day(stamp):
    return (stamp or '')[:10]


def clean(text):
    return ' '.join((text or '').split())


def existing(universe, place):
    """Every report names its own game on the first screen. Later sections also name competitors."""
    for path in sorted(REPORTS.glob('*/report.md')) + sorted(REPORTS.glob('pm-*.md'), reverse=True):
        head = path.read_text(encoding='utf-8-sig').split('\n## ')[0]
        if re.search(rf'(?<!\d)({universe}|{place})(?!\d)', head):
            return path


def sold(name, price, listed):
    """Prices such as 99999 or a billion, and names with "test", mark items nobody is meant to buy."""
    return bool(listed and isinstance(price, (int, float)) and 0 < price < 1_000_000 and not re.fullmatch(r'9{5,}', str(price))
                and re.search(r'\w', name) and not re.search(r'test', name, re.I))


def compare(links):
    ids = [str(get(f'https://apis.roblox.com/universes/v1/places/{place_id(link)}/universe').get('universeId') or '') for link in links]
    if not all(ids):
        sys.exit('게임이 없는 번호: ' + ', '.join(link for link, found in zip(links, ids) if not found))
    query = ','.join(ids)
    votes = {v['id']: v for v in get(f'https://games.roblox.com/v1/games/votes?universeIds={query}')['data']}
    print(f'이름 | 제작자 | Place | Universe | 장르 | 동접 | 방문 | 좋아요 | 생성 | 갱신  ({datetime.now(KST):%Y-%m-%d %H:%M} KST)')
    for g in get(f'https://games.roblox.com/v1/games?universeIds={query}')['data']:
        v = votes.get(g['id'], {})
        total = v.get('upVotes', 0) + v.get('downVotes', 0)
        print(' | '.join([clean(g['name']), g['creator']['name'], str(g['rootPlaceId']), str(g['id']),
                          f'{g.get("genre_l1") or "-"}/{g.get("genre_l2") or "-"}', f'{g["playing"]:,}', f'{g["visits"]:,}',
                          f'{v["upVotes"] / total * 100:.1f}%' if total else '-', day(g['created']), day(g['updated'])]))


def trend(history):
    """Describe whole days only: today is still running."""
    days = [(datetime.strptime(r[0], '%Y-%m-%d'), int(r[1]), int(r[2])) for r in history[1:-1] if r[1] and r[2]]
    if len(days) < 7:
        return
    week = [[a for d, a, _ in days if d.weekday() == n] for n in range(7)]
    print('요일별 평균 동접(UTC): ' + ' · '.join(f'{"월화수목금토일"[n]} {statistics.mean(v):,.0f}' for n, v in enumerate(week) if v))
    sharp = sorted((d for d in days if d[1]), key=lambda d: -d[2] / d[1])[:3]
    print('최고÷평균이 큰 날: ' + ' · '.join(f'{d:%m-%d} {peak:,} ({peak / mean:.1f}배)' for d, mean, peak in sharp))


def table(folder, name, header, rows):
    if not rows:
        return
    with open(folder / 'data' / f'{name}.csv', 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(header)
        writer.writerows(rows)


def sections():
    tree = ast.parse((ROOT / 'pages/standard.py').read_text(encoding='utf-8'))
    for node in tree.body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], 'id', '') == 'SECTIONS':
            return ast.literal_eval(node.value)
    raise SystemExit('pages/standard.py에서 목차를 읽지 못했습니다.')


def skeleton(title, game, place, universe):
    parts = [f'# {title}', '(유저가 겪는 장면 하나로 시작하는 한 줄 요약)',
             '> **핵심 인사이트 · 결론** [해석] (근거가 가리키는 판단)',
             '| 결정 | 첫 버전의 범위 |\n|---|---|\n| **먼저 만들 것** | |\n| **비교 실험할 것** | |\n| **보류할 것** | |',
             f'[공식 게임](https://www.roblox.com/games/{place}) · {game["creator"]["name"]} · Place {place} · '
             f'Universe {universe} · {TODAY} 조사']
    for n, name in enumerate(sections(), 1):
        parts.append(f'## {n}. {name}')
        parts.append(f'> **미조사** · {name}')
    return '\n\n'.join(parts + ['---', '## Reference', '(조사 범위, 출처, 확인하지 못한 것)']) + '\n'


def main():
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    parser = argparse.ArgumentParser()
    parser.add_argument('link', nargs='?')
    parser.add_argument('--peers', nargs='+', metavar='LINK', help='경쟁작의 공식 수치를 한 줄씩 비교')
    parser.add_argument('--slug', help='보고서 폴더 이름')
    parser.add_argument('--dry-run', action='store_true', help='파일을 만들지 않고 요약만 출력')
    args = parser.parse_args()
    if args.peers:
        return compare(args.peers)
    if not args.link:
        parser.error('게임 링크를 적으세요.')

    if not re.search(r'\d{6,}|roblox\.com|://', args.link):
        return search(args.link)
    place = place_id(args.link)
    universe = get(f'https://apis.roblox.com/universes/v1/places/{place}/universe').get('universeId')
    if not universe:
        sys.exit(f'Place {place}에 해당하는 게임이 없습니다.')
    info = f'https://games.roblox.com/v1/games?universeIds={universe}'
    game = get(info)['data'][0]
    place = str(game['rootPlaceId'])
    failed = []

    def attempt(label, call, default):
        try:
            return call()
        except Exception as e:  # One missing source must not stop the others.
            failed.append(f'{label} ({type(e).__name__}{" " + str(e.code) if hasattr(e, "code") else ""})')
            return default

    def listed(label, *spec):
        rows, cut = attempt(label, lambda: paged(*spec), ([], False))
        if cut:
            failed.append(f'{label} 일부 (앞의 {len(rows)}건만)')
        return rows

    votes_url = f'https://games.roblox.com/v1/games/votes?universeIds={universe}'
    votes = attempt('평가', lambda: get(votes_url)['data'][0], {})
    group_url = f'https://groups.roblox.com/v1/groups/{game["creator"]["id"]}'
    group = attempt('그룹', lambda: get(group_url), {}) if game['creator']['type'] == 'Group' else {}
    pass_url = f'https://apis.roblox.com/game-passes/v1/universes/{universe}/game-passes?passView=Full&pageSize=100'
    passes = listed('게임패스', pass_url, 'gamePasses', 'nextPageToken', 'pageToken')
    product_url = f'https://apis.roblox.com/developer-products/v2/universes/{universe}/developerproducts?limit=100'
    products = listed('개발자 상품', product_url, 'developerProducts', 'nextPageCursor', 'cursor')
    event_url = f'https://apis.roblox.com/virtual-events/v1/universes/{universe}/virtual-events?limit=100'
    events = listed('이벤트', event_url, 'data', 'nextPageCursor', 'cursor')
    badge_url = f'https://badges.roblox.com/v1/universes/{universe}/badges?limit=100&sortOrder=Asc'
    badges = listed('배지', badge_url, 'data', 'nextPageCursor', 'cursor')
    history_url = f'https://rocensus.com/games/{universe}/daily.csv'
    history = attempt('동접 이력', lambda: list(csv.reader(fetch(history_url).decode('utf-8-sig').splitlines())), [])

    up, down = votes.get('upVotes', 0), votes.get('downVotes', 0)
    likes = f'{up / (up + down) * 100:.1f}' if up + down else ''
    events.sort(key=lambda e: e['eventTime']['startUtc'], reverse=True)
    badges.sort(key=lambda b: b['statistics']['awardedCount'], reverse=True)
    store = [('게임패스', p['id'], clean(p.get('displayName') or p['name']), p.get('price'), p.get('isForSale'),
              day(p.get('created')), day(p.get('updated')), clean(p.get('displayDescription')), pass_url) for p in passes]
    store += [('개발자 상품', p['DeveloperProductId'], clean(p.get('displayName') or p['Name']), p.get('PriceInRobux'),
               p.get('IsForSale'), day(p.get('Created')), day(p.get('Updated')),
               clean(p.get('displayDescription')), product_url) for p in products]

    name = clean(re.sub(r'[\[(【][^\])】]*[\])】]', ' ', game['name']))
    name = clean(re.sub(r'[^\w\s!?&\'’:.,+\-]', ' ', name)) or clean(game['name'])
    slug = args.slug or re.sub(r'[^a-z0-9]+', '-', name.lower().replace("'", '').replace('’', '')).strip('-') or f'game-{place}'
    if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', slug):
        sys.exit('폴더 이름은 영문 소문자, 숫자, 하이픈만 씁니다.')
    report, folder = existing(universe, place), REPORTS / slug

    print(f'{clean(game["name"])}  |  {game["creator"]["name"]} ({game["creator"]["type"]})  |  Place {place} · Universe {universe}')
    print(f'조사 {datetime.now(KST):%Y-%m-%d %H:%M} KST  |  생성 {day(game["created"])} · 갱신 {day(game["updated"])} UTC  |  '
          f'{game.get("genre_l1") or "-"}/{game.get("genre_l2") or "-"} · 정원 {game["maxPlayers"]}')
    print(f'동접 {game["playing"]:,} · 방문 {game["visits"]:,} · 즐겨찾기 {game["favoritedCount"]:,} · 좋아요 {likes or "-"}% '
          f'({up + down:,}표)' + (f' · 그룹 {group["memberCount"]:,}명' if group.get('memberCount') else ''))
    for kind in ('게임패스', '개발자 상품'):
        rows = [r for r in store if r[0] == kind]
        real = [r for r in rows if sold(r[2], r[3], r[4])]
        if real:
            prices = sorted(r[3] for r in real)
            shown = ', '.join(f'{r[2][:28]} {r[3]}' for r in sorted(real, key=lambda r: -r[3])[:6])
            print(f'{kind} {len(rows)}개, 실제로 파는 것으로 보이는 {len(real)}개 · {prices[0]}~{prices[-1]} R$ (중앙값 {statistics.median(prices):g}) · 비싼 순: {shown}')
        else:
            print(f'{kind} {len(rows)}개, 실제로 파는 것으로 보이는 0개')
    if events:
        print(f'이벤트 {len(events)}건 · 최근: ' + ' / '.join(f'{day(e["eventTime"]["startUtc"])} {clean(e["title"])[:36]}' for e in events[:5]))
    if badges:
        print(f'배지 {len(badges)}개 · 많이 받은 순: ' + ', '.join(
            f'{clean(b["name"])[:28]} {b["statistics"]["awardedCount"]:,}' for b in badges[:6]))
    if len(history) > 2:
        print(f'일별 동접 {len(history) - 1}일 ({",".join(history[0])}) · 최근: ' + ' / '.join(' '.join(r) for r in history[-4:]))
        trend(history)
    print('설명: ' + clean(game.get('description'))[:1000])
    if failed:
        print('가져오지 못함: ' + ', '.join(failed))

    if report:
        print(f'\n이미 있는 보고서: {report.relative_to(ROOT).as_posix()} (파일은 만들지 않음). 줄 번호로 필요한 절만 읽으세요.')
        for n, line in enumerate(report.read_text(encoding='utf-8-sig').splitlines(), 1):
            if re.match(r'## |### A\d', line):
                print(f'{n}: {line}')
        return
    if args.dry_run:
        print(f'\n새 게임입니다. 만들 폴더: reports/{slug}')
        return
    if folder.exists():
        sys.exit(f'\nreports/{slug}가 이미 있습니다. 덮어쓰지 않았습니다. 작성 중인 폴더인지 확인하거나 --slug로 다른 이름을 주세요.')

    (folder / 'data').mkdir(parents=True)
    (folder / 'images').mkdir()
    (folder / '.draft').touch()
    facts = [('게임 이름', clean(game['name']), '', info), ('제작자', game['creator']['name'], '', info),
             ('Place ID', place, '', info), ('Universe ID', universe, '', info),
             ('생성일', day(game['created']), 'UTC', info), ('최종 갱신일', day(game['updated']), 'UTC', info),
             ('장르', f'{game.get("genre_l1") or ""}/{game.get("genre_l2") or ""}', '', info),
             ('서버 정원', game['maxPlayers'], '명', info), ('동시 접속', game['playing'], '명', info),
             ('누적 방문', game['visits'], '회', info), ('즐겨찾기', game['favoritedCount'], '명', info),
             ('게임 설명', clean(game.get('description')), '', info)]
    if likes:
        facts += [('좋아요', up, '표', votes_url), ('싫어요', down, '표', votes_url), ('좋아요 비율', likes, '%', votes_url)]
    if group.get('memberCount'):
        facts.append(('그룹 회원', group['memberCount'], '명', group_url))
    table(folder, 'official-facts', ['ID', '항목', '값', '단위', '검증 상태', '출처', '조사일_KST'],
          [(f'OF{i:02}', *r[:3], '[확인]', r[3], TODAY) for i, r in enumerate(facts, 1)])
    table(folder, 'store', ['ID', '구분', '상품 ID', '이름', '가격_Robux', '판매 표시', '실제 판매 추정', '등록일_UTC', '수정일_UTC', '설명', '검증 상태', '출처', '조사일_KST'],
          [(f'ST{i:03}', *r[:4], '예' if r[4] else '아니요', '예' if sold(r[2], r[3], r[4]) else '아니요', *r[5:8], '[확인]', r[8], TODAY) for i, r in enumerate(store, 1)])
    table(folder, 'events', ['ID', '시작_UTC', '종료_UTC', '이름', '설명', '검증 상태', '출처', '조사일_KST'],
          [(f'EV{i:03}', e['eventTime']['startUtc'][:16], (e['eventTime'].get('endUtc') or '')[:16], clean(e['title']),
            clean(e.get('description')), '[확인]', f'https://www.roblox.com/events/{e["id"]}', TODAY) for i, e in enumerate(events, 1)])
    table(folder, 'badges', ['ID', '배지 ID', '이름', '설명', '누적 수여_건', '최근 하루 수여_건', '생성일_UTC', '검증 상태', '출처', '조사일_KST'],
          [(f'BD{i:03}', b['id'], clean(b['name']), clean(b.get('description')), b['statistics']['awardedCount'],
            b['statistics']['pastDayAwardedCount'], day(b.get('created')), '[확인]', f'https://www.roblox.com/badges/{b["id"]}', TODAY)
           for i, b in enumerate(badges, 1)])
    if len(history) > 1:
        width = len(history[0])
        table(folder, 'player-daily', ['ID', *history[0], '검증 상태', '출처', '조사일_KST'],
              [(f'PD{i:03}', *r, '[관찰]', f'https://rocensus.com/games/{universe}', TODAY)
               for i, r in enumerate(history[1:], 1) if len(r) == width])

    def cover():
        found = get('https://thumbnails.roblox.com/v1/games/multiget/thumbnails?countPerUniverse=1&size=768x432'
                    f'&format=Webp&universeIds={universe}')['data'][0]['thumbnails'][0]['imageUrl']
        (folder / 'images/cover.webp').write_bytes(fetch(found))
        return True
    before = len(failed)
    attempt('표지', cover, None)
    if len(failed) > before:
        print('가져오지 못함: 표지')
    (folder / 'report.md').write_text(skeleton(name, game, place, universe), encoding='utf-8', newline='\n')
    print(f'\n새 폴더: reports/{slug}  (report.md 뼈대, images/cover.webp, data/' + ', '.join(
        sorted(p.name for p in (folder / 'data').iterdir())) + ')')


if __name__ == '__main__':
    main()
