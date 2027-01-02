"""The guidance people and agents start from must keep pointing at files that exist."""
import importlib.util
import re
import unittest
from pathlib import Path
from urllib.parse import unquote

import build
import standard

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT/'.agents/skills/teardown/SKILL.md'
CLAUDE = ROOT/'.claude/skills/teardown/SKILL.md'
GUIDES = [ROOT/'README.md', ROOT/'AGENTS.md', ROOT/'pages/README.md', SKILL, CLAUDE,
          *sorted((ROOT/'prompts').glob('*.md')), *sorted((ROOT/'reports').glob('*/README.md'))]


def anchors(path):
    headings = re.findall(r'^#{1,6} (.+)$', path.read_text(encoding='utf-8-sig'), re.M)
    return {standard.slug(re.sub(r'[`*]|\[([^\]]*)\]\([^)]*\)', r'\1', h)) for h in headings}


class GuidanceTest(unittest.TestCase):
    def test_links_lead_somewhere(self):
        broken = []
        for path in GUIDES:
            text = re.sub(r'```.*?```|`[^`\n]*`', '', path.read_text(encoding='utf-8-sig'), flags=re.S)
            for link in re.findall(r'\]\(([^)\s]+)\)', text):
                if re.match(r'[a-z]+:', link):
                    continue
                file, _, anchor = unquote(link).partition('#')
                target = (path.parent/file.split('?')[0]).resolve() if file else path
                if not target.exists():
                    broken.append(f'{path.relative_to(ROOT).as_posix()}: {link}')
                elif anchor and target.suffix == '.md' and anchor not in anchors(target):
                    broken.append(f'{path.relative_to(ROOT).as_posix()}: {link} (제목 없음)')
        self.assertEqual(broken, [])

    def test_both_tools_share_one_skill(self):
        front = [p.read_text(encoding='utf-8').split('\n---\n')[0] for p in (SKILL, CLAUDE)]
        self.assertEqual(*front)
        self.assertIn('.agents/skills/teardown/SKILL.md', CLAUDE.read_text(encoding='utf-8'))

    def test_skeleton_follows_the_standard(self):
        spec = importlib.util.spec_from_file_location('collect', SKILL.parent/'scripts/collect.py')
        collect = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(collect)
        text = collect.skeleton('새 게임', {'creator': {'name': '제작자'}}, '1', 2)
        tree = build.html.fragment_fromstring(build.markdown(text), create_parent='article')
        standard.validate(tree, 'skeleton')


if __name__ == '__main__':
    unittest.main()
