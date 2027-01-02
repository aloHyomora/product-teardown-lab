"""Check everything the deployment checks, with one command and a short result.

    python pages/check.py            tests, report scripts and the whole site
    python pages/check.py --serve    the same, then open the site at http://127.0.0.1:8000/

The first run installs the pinned packages into .venv, which Git ignores.
"""
import functools
import hashlib
import http.server
import os
import shutil
import subprocess
import sys
import tempfile
import venv
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VENV = ROOT / '.venv'
PYTHON = VENV / ('Scripts/python.exe' if os.name == 'nt' else 'bin/python')
LINES = 25  # Enough to show the cause without filling a conversation.


def prepare():
    wanted = ROOT / 'pages/requirements.txt'
    stamp, key = VENV / 'pages-requirements', hashlib.sha256(wanted.read_bytes()).hexdigest()
    if PYTHON.exists() and stamp.exists() and stamp.read_text() == key:
        return
    print('검사에 필요한 패키지를 .venv에 설치합니다.')
    if not PYTHON.exists():
        venv.create(VENV, with_pip=True)
    subprocess.run([PYTHON, '-m', 'pip', 'install', '-q', '--disable-pip-version-check', '-r', wanted], check=True)
    stamp.write_text(key)


def run(job):
    name, command = job
    done = subprocess.run([PYTHON, '-B', *command], cwd=ROOT, env={**os.environ, 'PYTHONUTF8': '1'},
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding='utf-8', errors='replace')
    lines = [line for line in done.stdout.splitlines() if line.strip()]
    return name, done.returncode, lines


def serve(site):
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args):
            pass
    print('http://127.0.0.1:8000/ 에서 봅니다. 끝내려면 Ctrl+C를 누릅니다.')
    try:
        http.server.ThreadingHTTPServer(('127.0.0.1', 8000), functools.partial(Quiet, directory=site)).serve_forever()
    except KeyboardInterrupt:
        pass


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding='utf-8', errors='replace')
    if sys.version_info < (3, 12):
        sys.exit('Python 3.12 이상이 필요합니다.')
    prepare()
    work = Path(tempfile.mkdtemp(prefix='teardown-site-'))
    site = work / 'site'
    try:
        jobs = [('테스트', ['-m', 'unittest', 'discover', '-s', 'pages', '-p', 'test_*.py']),
                ('사이트 빌드', ['pages/build.py', str(site)])]
        jobs += [(f'{path.parent.name} 검산', [str(path)]) for path in sorted(ROOT.glob('reports/*/verify.py'))]
        with ThreadPoolExecutor(max_workers=3) as pool:
            results = list(pool.map(run, jobs))
        for name, code, lines in results:
            if code:
                print(f'실패  {name}\n  ' + '\n  '.join(lines[-LINES:]))
            else:
                print(f'통과  {name}: {lines[-1] if lines else ""}')
        for marker in sorted((ROOT / 'reports').glob('*/.draft')):
            print(f'알림  {marker.parent.name}: .draft가 있어 목록과 검사에서 빠졌습니다.')
        if any(code for _, code, _ in results):
            return 1
        if '--serve' in sys.argv[1:]:
            serve(site)
        return 0
    finally:
        shutil.rmtree(work, ignore_errors=True)


if __name__ == '__main__':
    sys.exit(main())
