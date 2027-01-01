"""Single-utterance evidence stays separate from the original mixed case notes."""
import csv
import re
from collections import Counter, defaultdict
from datetime import date
from html import escape
from pathlib import Path
from statistics import median
from urllib.parse import parse_qs, quote, urlsplit

HERE = Path(__file__).resolve().parent
FILE = HERE/'sample.csv'
HEADERS = 'ID 경로 게임 날짜 날짜기준 자료 근거 주제 반응 관찰 원문 수집'.split()
RECENT = '2026-12-04'
AS_OF = '2027-01-02'


def source(url):
    """Count the conversation hosting a comment once, including short links."""
    link = urlsplit(url)
    if link.scheme != 'https' or not link.hostname:
        raise ValueError(url)
    host = link.hostname.removeprefix('www.')
    if host.endswith('reddit.com') and '/comments/' in link.path:
        return 'reddit/'+link.path.split('/comments/')[1].split('/')[0]
    if host in ('youtube.com','m.youtube.com','youtu.be'):
        key = parse_qs(link.query).get('v',[link.path.strip('/').split('/')[-1]])[0]
        return 'youtube/'+key
    return host+link.path.rstrip('/').removesuffix('.html')


def read(path=FILE):
    groups = defaultdict(list)
    ids, comments = set(), set()
    with path.open(encoding='utf-8-sig',newline='') as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != HEADERS:
            raise ValueError('Unexpected sample columns')
        for row in reader:
            if (None in row or not all(row.values()) or row['ID'] in ids
                    or not re.fullmatch(r'[A-Z]{2}-P[0-9]+', row['ID'])
                    or not re.fullmatch(r'[a-z0-9-]+',row['경로'])
                    or row['날짜기준'] not in ('게시','관찰')
                    or date.fromisoformat(row['날짜']) > date.fromisoformat(AS_OF)):
                raise ValueError(f'Invalid sample at {path}:{reader.line_num}')
            ids.add(row['ID'])
            key = source(row['원문'])
            lc = parse_qs(urlsplit(row['원문']).query).get('lc')
            token = (key,lc[0] if lc else row['관찰'])
            if token in comments:
                raise ValueError(f'Repeated observation {row["ID"]}')
            comments.add(token)
            row['출처묶음'] = key
            groups[row['경로']].append(row)
    return groups


def sources(rows):
    return len({r['출처묶음'] for r in rows})


def recent(rows):
    return [r for r in rows if r['날짜기준']=='게시' and r['날짜'] >= RECENT]


def sample_card(row, compare=False):
    r = {k:escape(v) for k,v in row.items()}
    slug = r['경로']
    anchor = 'c22' if slug == 'road-to-area-51' else 'community'
    game = (f'<a class="voice-name" href="reports/{slug}/report.html#{anchor}">{r["게임"]} ↗</a>'
            if compare else '')
    return f'''<div class="voice sample" id="voice-{r['ID']}" data-slug="{slug}"
 data-topic="{r['주제']}" data-type="{r['자료']}" data-tone="{r['반응']}" data-source="{r['출처묶음']}"
 data-date="{r['날짜'] if r['날짜기준']=='게시' else ''}">
{game}<div class="voice-top"><b>{r['주제']}</b> · {r['반응']} · {r['날짜']} {r['날짜기준']}</div>
<p>{r['관찰']}</p><a class="voice-origin" target="_blank" rel="noopener noreferrer" href="{r['원문']}">{r['ID']} · {r['근거']} ↗</a></div>'''


def section(rows):
    slug = rows[0]['경로']
    title, note = NOTES[slug]
    examples = ' · '.join(f'<a href="../../community.html#voice-{key}">{key}</a>'
                          for key in EVIDENCE[slug])
    return f'''<div class="fieldnote"><strong>{escape(title)}</strong><p>{escape(note)}</p>
<p class="voice-note">관련 발언 &nbsp; {examples}</p>
<a href="../../trends.html">19개 게임 종합 분석 →</a> · <a href="../../community.html?game={slug}#controls">필터로 찾기</a></div>
<details class="sample-list"><summary>개별 발언 {len(rows)}건 펼치기 · 출처 {sources(rows)}개</summary>
<p class="voice-note">문의와 시청자 반응을 포함한 공개 글·댓글의 의역이다. 게시일을 특정하지 못한 자료에는 관찰일을 표시했다.</p>
{''.join(sample_card(r) for r in rows)}</details>'''


def dataset(rows):
    cols = 'ID 주제 반응 관찰 날짜 날짜기준 자료 근거 수집 원문'.split()
    return dict(label='커뮤니티 개별 발언',headers=cols+['본문'],
                rows=[[r[k] for k in cols]+['report.html#voice-'+r['ID']] for r in rows])


def summary(groups):
    rows = [r for group in groups.values() for r in group]
    dated = [r for r in rows if r['날짜기준']=='게시']
    new = recent(rows)
    counts = Counter(r['수집'] for r in rows)
    sizes = [len(v) for v in groups.values()]
    metrics = [(len(rows),'개별 발언'),(sources(rows),'영상·토론 등 출처'),
               (f'{min(sizes)}–{max(sizes)}','게임당 발언'),(int(median(sizes)),'게임당 중앙값')]
    stats = ''.join(f'<div><strong>{n}</strong><span>{label}</span></div>' for n,label in metrics)
    method = (f'추가 조사 {counts["추가 조사"]}건, 이전 조사본에서 더 읽은 발언 {counts["조사본 추가 판독"]}건, '
              f'게임별 기존 원자료에서 다시 분류한 발언 {counts["기존 자료 재분류"]}건이다. '
              f'게시일을 확인한 {len(dated)}건 중 2026년 12월 4일~2027년 1월 2일에 해당하는 자료는 '
              f'{len({r["경로"] for r in new})}개 게임의 {len(new)}건이다. '
              f'관찰일만 있는 {len(rows)-len(dated)}건은 기간 비교에서 뺐다.')
    topics = Counter(r['주제'] for r in rows)
    breadth = []
    for topic, count in topics.items():
        values = [r for r in rows if r['주제']==topic]
        games = len({r['경로'] for r in values})
        repeat = sum(sources([r for r in group if r['주제']==topic])>=2 for group in groups.values())
        game_only = {r['경로'] for r in values if r['자료']=='유저 글·댓글'}
        href = 'community.html?topic='+quote(topic)+'#controls'
        breadth.append((games,repeat,count,f'''<tr><th><a href="{href}">{topic}</a></th>
<td><div class="widthbar" style="--coverage:{games/len(groups):.1%}">{games}</div></td>
<td>{repeat}</td><td>{len(game_only)}</td><td>{count}</td><td>{sources(values)}</td></tr>'''))
    distribution = ''.join(x[-1] for x in sorted(breadth,reverse=True))
    coverage = ''
    for slug, group in sorted(groups.items(),key=lambda x:x[1][0]['게임'].lower()):
        peak = max(Counter(r['출처묶음'] for r in group).values())
        title, note = NOTES[slug]
        name = escape(group[0]['게임'])
        coverage += f'''<tr><th><a href="community.html?game={slug}#controls">{name}</a></th>
<td>{len(group)}</td><td>{sources(group)}</td><td>{peak}/{len(group)}</td>
<td>{sum(r['자료']=='시청자·클립' for r in group)}</td><td>{len(recent(group)) or '—'}</td>
<td class="decision"><a href="reports/{slug}/report.html#{'c22' if slug=='road-to-area-51' else 'community'}">{escape(title)}</a></td></tr>'''
    return {'metrics':stats,'method':method,'distribution':distribution,'coverage':coverage}


def write(out, groups):
    page = (HERE/'trends.html').read_text(encoding='utf-8')
    for name, block in summary(groups).items():
        page = page.replace('<!-- '+name+' -->',block)
    (out/'trends.html').write_text(page,encoding='utf-8')
    (out/'sample.csv').write_bytes(FILE.read_bytes())


NOTES = {
'99-nights-in-the-forest': ('팀의 기록을 지키려고 혼자서는 멈춘다', '가족과 세운 32일을 혼자 넘지 않는다는 경험과, 사탕을 위해 짧은 판을 반복한 사례가 있다. 일행과 다시 시작한 판과 혼자 빠르게 끝낸 판을 나눠 보자.'),
'adopt-me': ('거래가 직접 키우는 이유를 바꾼다', '완성 펫이 싸서 육성을 줄이려는 사람도, 겨울 미니게임에서 져도 재화를 받아 반긴 사람도 있다. 거래소 방문 후 직접 돌봄과 미니게임 중 어디로 돌아가는지 볼 필요가 있다.'),
'bee-swarm-simulator': ('새 과제를 위해 기존 벌집을 바꿀까?', '여러 조건을 반기는 이용자와 돌연변이를 잃을까 걱정하는 이용자가 갈렸다. 임시 조합으로 먼저 시험할 수 있게 했을 때 행사 참여와 기존 조합 복원율을 함께 보자.'),
'blox-fruits': ('기한이 없는 성장은 쉬었다 이어 간다', '기술 트리에 기한이 없어 천천히 하라는 조언과 조각 보유 한도가 불편하다는 의견이 나왔다. 잔액이 한도에 닿은 뒤 강화, 재출항, 종료 중 어느 쪽을 고르는지 보자.'),
'fisch': ('생성 대기와 완료 판정이 모두 걸림돌이다', '장식 찾기가 열리지 않은 사례와 참여했는데도 진척이 없었다는 사례가 다르다. 행사 시작, 첫 기여, 보상 수령을 따로 기록하고 단계마다 서버 이동을 살피자.'),
'murder-mystery-2': ('코인 주머니가 차면 판이 끝난 셈일까?', '둘이 주머니만 채우고 다시 시작하라는 조언이 있었다. 반대로 원하는 외형 효과까지만 모으는 사람도 있다. 목표 근처에서 코인 수집 이후 역할 수행 시간이 어떻게 변하는지 보자.'),
'road-to-area-51': ('친구와 완주해도 긴 판은 부담이 된다', '친구와 어렵지 않게 끝냈다는 경험과 사촌과 끝까지 갔지만 길고 지루했다는 평가가 있었다. 완주 시간과 다음 판의 경로 변경을 함께 보면 짧은 길이 필요한 상황을 좁힐 수 있다.'),
'one-armed-drivers': ('로비 구매 후 운전석에서 물건을 찾는다', '부품이 사라졌다는 제보와 해금한 뒤 출발할 때 구매할 수 있다는 설명이 섞였다. 지급 실패와 사용법 혼동을 분리해 첫 출발 때 선택할 수 있는 부품을 바로 보여 주자.'),
'speed-keyboard-escape': ('무과금도 하나의 기록이 된다', '행사를 활용하라는 조언과 행사·결제 없이 3세계에 도달했다는 자랑이 함께 나왔다. 같은 레벨이라도 환생 횟수와 달성 조건을 같이 보여 줄 때 무엇을 공유하는지 보자.'),
'drag-a-zombie-home': ('무기 이름보다 사거리와 속도를 묻는다', '같은 영상에서 단검과 카타나를 각각 추천했다. 단검 쪽은 사거리와 속도를 근거로 들었다. 동일한 적에게 두 무기를 시험하게 한 뒤 구매와 실제 사용이 일치하는지 확인하자.'),
'steal-an-egg': ('운반한 노력은 언제 소유권이 될까?', '먼 길을 운반한 사람은 마지막 가로채기를 억울해했고, 다른 사람은 쟁탈 자체를 규칙으로 받아들였다. 남은 거리별 피격 뒤 추격, 포기, 서버 이동을 따로 세자.'),
'anime-pixel-legends': ('뽑기를 멈추고 경매로 넘어가는 순간', '젬 1천만을 쓰고 경매에서 미리 사지 않은 걸 후회한 사례와, 시크릿을 산 뒤 레이드를 반복할 수 있었다는 사례가 있다. 첫 희귀 캐릭터 획득 경로별로 다음 레이드 진입을 비교하자.'),
'calamity': ('등급표를 보고도 자신에게 맞는 조합을 묻는다', '랭크전 순위를 본 뒤 몬스터 상대 성능을 따로 묻거나, 하향 가능성 때문에 술식 선택을 망설였다. 전투 목적별 시연을 제공하고 실제 선택까지 걸린 시간을 재자.'),
'chop-a-tree-and-grow-an-egg': ('공략 댓글이 거래와 나눔의 장이 된다', '초보자는 펫을 부탁했고 보유자는 과일의 수치를 제시하며 거래 상대를 구했다. 댓글로 성사 여부를 알 수 없으므로 첫 거래 전후 직접 알을 키우는 횟수를 확인하자.'),
'dont-get-kicked': ('영상을 본 사람이 같은 장난을 찾을 수 있을까?', '장난의 위치를 공략에서 뒤늦게 찾았다는 글과 잠자기 동작의 방법을 묻는 글이 있다. 미리보기에서 장착 화면으로 연결한 뒤 첫 장난 성공까지의 시간을 비교하자.'),
'sve-audit': ('속도 차이를 공정한 승부로 받아들일까?', '2배 속도 사용을 지적한 시청자와 옆길 공략을 제안한 사람이 있었다. 13건 중 11건이 한 영상에 몰렸다. 속도 보정 조건을 보여 준 뒤 실제 패자의 재경주 선택을 따로 확인해야 한다.'),
'snipe-for-animals': ('포획 순간에 영상 속 말투가 따라온다', '오징어를 잡을 때 제작자의 외침을 따라 한다는 댓글과 재편집 허락을 구한 댓글이 있었다. 포획 직후 결과 카드 열기와 실제 공유 완료를 구분해 보자.'),
'thrift-off': ('같은 친구들이 다른 옷 입히기 게임도 찾는다', 'Dress To Impress를 함께 하던 지인들과 이 게임을 자주 한다는 글이 있다. 투표 수당 차이를 묻는 댓글도 있다. 친구와 입장한 사람의 첫 투표와 다음 라운드 참여를 따로 보자.'),
'mukbang-game': ('영상 속 메뉴를 모바일에서도 주문할 수 있을까?', '영상을 보고 들어가겠다는 의향과 모바일 구매가 안 됐다는 경험이 따로 있다. 같은 사람이 거친 과정인지는 모른다. 기기별 메뉴 열기, 주문 시도, 첫 음식 수령을 비교하자.'),
}

EVIDENCE = {
    '99-nights-in-the-forest': ['NF-P12','NF-P02'],
    'adopt-me': ['AM-P16','AM-P17'],
    'bee-swarm-simulator': ['BS-P13','BS-P14'],
    'blox-fruits': ['BF-P19','BF-P06'],
    'fisch': ['FI-P16','FI-P20'],
    'murder-mystery-2': ['MM-P06','MM-P03'],
    'road-to-area-51': ['RA-P09','RA-P20'],
    'one-armed-drivers': ['OA-P06','OA-P07','OA-P08'],
    'speed-keyboard-escape': ['SK-P25','SK-P30'],
    'drag-a-zombie-home': ['DZ-P04','DZ-P05'],
    'steal-an-egg': ['SE-P06','SE-P08'],
    'anime-pixel-legends': ['AP-P14','AP-P18'],
    'calamity': ['CA-P17','CA-P11'],
    'chop-a-tree-and-grow-an-egg': ['CT-P18','CT-P17'],
    'dont-get-kicked': ['DK-P01','DK-P05'],
    'sve-audit': ['VE-P05','VE-P10'],
    'snipe-for-animals': ['SN-P09','SN-P07'],
    'thrift-off': ['TH-P21','TH-P14'],
    'mukbang-game': ['MU-P02','MU-P07'],
}
