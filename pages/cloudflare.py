"""Stop the upload to Cloudflare unless the site is locked for anyone who has not signed in.

    python pages/cloudflare.py https://product-teardown-lab.<account>.workers.dev

Every address must answer with the Cloudflare Access sign-in page. Anything else counts as open,
including errors, so the reports are never uploaded to a site that everyone could read.
"""
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urlsplit

NAME = re.search(r'"name": "([^"]+)"', (Path(__file__).parent / 'wrangler.jsonc').read_text(encoding='utf-8'))[1]
PAGES = ['/', '/revision.txt', '/reports/fisch/report', '/reports/fisch/explorer.html']


class Stay(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def answer(url):
    """Return the status and the host the visitor is sent to, without following the redirect."""
    # Cloudflare refuses the default Python user agent, which would hide the real answer.
    request = urllib.request.Request(url, headers={'User-Agent': 'product-teardown-lab lock check'})
    try:
        with urllib.request.build_opener(Stay).open(request, timeout=20) as reply:
            return reply.status, ''
    except urllib.error.HTTPError as error:
        return error.code, urlsplit(error.headers.get('Location') or '').hostname or ''


def locked(status, host):
    return status in (302, 303, 307) and host.endswith('.cloudflareaccess.com')


def main(site):
    parts = urlsplit(site)
    if parts.scheme != 'https' or not (parts.hostname or '').endswith('.workers.dev') or parts.hostname.split('.')[0] != NAME:
        sys.exit(f'CLOUDFLARE_URL은 https://{NAME}.<계정이름>.workers.dev 형태여야 합니다.')
    for page in PAGES:
        try:
            status, host = answer(f'https://{parts.hostname}{page}')
        except OSError as error:
            sys.exit(f'{page}: 응답을 확인하지 못했습니다 ({error}). 보고서를 올리지 않습니다.')
        if not locked(status, host):
            sys.exit(f'{page}: 로그인 없이 {status} 응답이 왔습니다. Cloudflare Access를 모든 접속(All traffic)에 켠 뒤 '
                     '다시 실행하세요. 보고서를 올리지 않습니다.')
    print(f'잠금 확인: {len(PAGES)}개 주소가 모두 로그인 화면으로 이어집니다.')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding='utf-8', errors='replace')
    main(sys.argv[1])
