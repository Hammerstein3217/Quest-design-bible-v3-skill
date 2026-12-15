"""Run from the repository root with python3 -m unittest discover -s tests."""
import json
import re
import unittest
from html.parser import HTMLParser
from pathlib import Path

from scripts.render_quest import render, unique, validate
from scripts.package_skill import FILES

ROOT = Path(__file__).resolve().parents[1]


class Markup(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.links, self.sources = [], [], []
        self.scripts = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a:
            self.ids.append(a['id'])
        if 'href' in a:
            self.links.append(a['href'])
        if 'src' in a:
            self.sources.append(a['src'])
        if tag == 'script':
            self.scripts += 1


class Flow(unittest.TestCase):
    def setUp(self):
        self.q = json.loads((ROOT / 'examples/house-lights.json').read_text(encoding='utf-8'),
                            object_pairs_hook=unique)
        self.nodes = self.q['nodes']

    def test_reading_copy(self):
        html = render(self.q)
        page = Markup()
        page.feed(html)
        self.assertEqual(len(page.ids), len(set(page.ids)))
        self.assertEqual(page.sources, [])
        self.assertTrue(all(url.startswith('#') and url[1:] in page.ids for url in page.links))
        for node in self.nodes:
            self.assertIn('node-' + node['id'], page.ids)
            self.assertIn(node['body'].splitlines()[0], html)
        self.assertIn('直接取片', html)
        self.assertIn('重新装片', html)

    def test_text_only(self):
        self.nodes[0]['body'] = '</p><script>test()</script> & $title'
        page = Markup()
        html = render(self.q)
        page.feed(html)
        self.assertEqual(page.scripts, 1)
        self.assertIn('&lt;script&gt;test()&lt;/script&gt; &amp; $title', html)

    def test_no_spatial_or_timing_assumptions(self):
        html = render(dict(title='短场景', premise='对话', nodes=[
            dict(id='T1', title='旁听', body='听完证词。', exits=[['离开', 'END']])]))
        self.assertNotIn('空间关系', html)
        self.assertNotIn('路径与节奏', html)

    def test_duplicate_id(self):
        self.nodes.append(self.nodes[0])
        with self.assertRaisesRegex(ValueError, '重复'):
            validate(self.q)

    def test_dangling_edge(self):
        self.nodes[0]['exits'][0][1] = 'later'
        with self.assertRaisesRegex(ValueError, 'later'):
            validate(self.q)

    def test_wrong_map_reference(self):
        self.q['space'][0][-1] = 'bogus'
        with self.assertRaisesRegex(ValueError, 'bogus'):
            validate(self.q)

    def test_impossible_order(self):
        self.q['pacing'][0]['beats'].pop(2)
        with self.assertRaisesRegex(ValueError, 'E02 → S04'):
            validate(self.q)

    def test_multiple_starts_and_failure(self):
        self.nodes.append(dict(id='alt', title='另一个入口', body='把话挑明。', exits=[['被拒绝', 'FAIL']]))
        with self.assertRaisesRegex(ValueError, '不可达'):
            validate(self.q)
        self.q['entries'] = ['S01', 'alt']
        self.assertIn('失败', render(self.q))

    def test_json_duplicates(self):
        with self.assertRaisesRegex(ValueError, '字段重复'):
            json.loads('{"title":"A","title":"B"}', object_pairs_hook=unique)

    def test_documented_input(self):
        guide = (ROOT / 'references/rendering.md').read_text(encoding='utf-8')
        data = json.loads(guide.split('```json')[1].split('```')[0], object_pairs_hook=unique)
        self.assertIn(data['title'], render(data))

    def test_runtime_files(self):
        refs = set((ROOT / 'references').glob('*.md'))
        self.assertEqual({ROOT / p for p in FILES if p.parent.name == 'references'}, refs)
        for path in FILES:
            self.assertTrue((ROOT / path).is_file(), path)
        for link in re.findall(r'\]\((references/[^)]+)\)', (ROOT/'SKILL.md').read_text(encoding='utf-8')):
            self.assertIn(Path(link), FILES)
        self.assertIn(Path('assets/quest.html'), FILES)
        self.assertIn(Path('scripts/render_quest.py'), FILES)
