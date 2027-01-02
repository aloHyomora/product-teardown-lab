"""YouTube 영상의 정보와 미리보기 화면 묶음을 받는다. 어느 구간을 볼지 고를 때 쓴다.

video.py <주소|영상ID> [...]                       제목, 길이, 조회수, 챕터만 출력
video.py <주소> --sheets <폴더> [--from 0:00 --to 5:00]   화면 묶음을 저장
video.py <주소> --sheets <폴더> --small                   긴 영상용. 작은 화면을 더 많이 담는다.
"""
import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8', errors='replace')


def get(url):
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0) Chrome/130', 'Accept-Language': 'en'}
    try:
        return urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30).read()
    except urllib.error.HTTPError as error:
        if error.code == 429:
            raise SystemExit('YouTube가 요청을 잠시 막았습니다(429). 되풀이하지 말고 브라우저로 그 구간만 보세요.')
        raise


def seconds(text):
    total = 0
    for part in str(text).split(':'):
        total = total * 60 + int(part)
    return total


def clock(value):
    value = int(value)
    hours, rest = divmod(value, 3600)
    return f'{hours}:{rest // 60:02}:{rest % 60:02}' if hours else f'{rest // 60}:{rest % 60:02}'


def player(link):
    match = re.search(r'(?:v=|youtu\.be/|shorts/|live/)([\w-]{11})', link) or re.fullmatch(r'([\w-]{11})', link)
    if not match:
        raise SystemExit(f'YouTube 주소나 영상 ID가 아닙니다: {link}')
    page = get('https://www.youtube.com/watch?v=' + match.group(1)).decode('utf-8', 'replace')
    found = re.search(r'ytInitialPlayerResponse\s*=\s*(\{.+?\});(?:var|</script)', page)
    data = json.loads(found.group(1)) if found else {}
    if 'videoDetails' not in data:
        raise SystemExit(f'영상 정보를 읽지 못했습니다: {link}')
    return data


def summary(data):
    info = data['videoDetails']
    micro = data.get('microformat', {}).get('playerMicroformatRenderer', {})
    print(f"{info['videoId']} | {info['title']} | {info['author']} | {clock(info['lengthSeconds'])} | "
          f"조회 {int(info.get('viewCount', 0)):,} | 게시 {micro.get('publishDate', '?')[:10]}")
    for line in info.get('shortDescription', '').splitlines():
        if re.match(r'\W*\d{1,2}:\d{2}', line):
            print('  ', line.strip())


def sheets(data, folder, start, end, small):
    spec = data.get('storyboards', {}).get('playerStoryboardSpecRenderer', {}).get('spec')
    if not spec:
        raise SystemExit('이 영상에는 미리보기 화면이 없습니다.')
    base, *levels = spec.split('|')
    level = len(levels) - 1
    if small and level > 0:
        level -= 1
    width, height, count, columns, rows, gap, name, signature = levels[level].split('#')
    count, columns, rows = int(count), int(columns), int(rows)
    length = int(data['videoDetails']['lengthSeconds'])
    gap = int(gap) / 1000 or length / count
    per_sheet = columns * rows
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    saved = []
    print(f'화면 {width}x{height}, {gap:g}초 간격. 한 장에 {columns}x{rows}, 왼쪽 위부터 오른쪽으로.')
    for number in range((count - 1) // per_sheet + 1):
        first = number * per_sheet * gap
        if first + per_sheet * gap <= start or first > end:
            continue
        url = base.replace('$L', str(level)).replace('$N', name).replace('$M', str(number)) + '&sigh=' + signature
        path = folder / f"{data['videoDetails']['videoId']}_{clock(first).replace(':', '-')}.jpg"
        path.write_bytes(get(url))
        saved.append(path.name)
    if not saved:
        raise SystemExit('그 구간에는 화면이 없습니다.')
    print(f'{folder.as_posix()}에 {len(saved)}장: {saved[0]} ~ {saved[-1]} (파일 이름이 첫 화면의 시각)')


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('links', nargs='+')
    parser.add_argument('--sheets', metavar='폴더')
    parser.add_argument('--from', dest='start', default='0')
    parser.add_argument('--to', dest='end', default='99:00:00')
    parser.add_argument('--small', action='store_true')
    args = parser.parse_args()
    for link in args.links:
        data = player(link)
        summary(data)
        if args.sheets:
            sheets(data, args.sheets, seconds(args.start), seconds(args.end), args.small)


if __name__ == '__main__':
    main()
