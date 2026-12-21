import unittest
from pathlib import Path
from html.parser import HTMLParser

class Sections(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.targets, self.sections = [], [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a:
            self.ids.append(a['id'])
            if tag == 'section':
                self.sections.append(a['id'])
        if a.get('href','').startswith('#'):
            self.targets.append(a['href'][1:])

class Core(unittest.TestCase):
    def setUp(self):
        self.root = Path(__file__).resolve().parents[1]
        self.doc = Sections()
        self.doc.feed((self.root/'index.html').read_text())

    def test_sequence(self):
        sections = self.doc.sections
        self.assertEqual(sections[:5], ['home','about','education','stack','work'])
        self.assertLess(sections.index('journey'), sections.index('credentials'))

    def test_unique_destinations(self):
        self.assertEqual(len(set(self.doc.ids)),len(self.doc.ids))
        self.assertFalse(set(self.doc.targets) - set(self.doc.ids))
        for target in ('dial-link','dial-caption','original','claude-101','assistant'):
            self.assertIn(target,self.doc.ids)

    def test_artwork(self):
        for name in ['objects.webp','core.webp']:
            self.assertEqual((self.root/'assets'/name).read_bytes()[8:12], b'WEBP')
