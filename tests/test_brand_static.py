from pathlib import Path
import unittest,re
ROOT=Path(__file__).resolve().parents[1]
class BrandStatic(unittest.TestCase):
 def test_brand_assets(self):
  h=(ROOT/'index.html').read_text();self.assertIn('href="assets/brand.svg"',h);self.assertIn('src="assets/brand.js"',h);self.assertIn('href="assets/brand.css"',h);self.assertIn('class="ub-mark"',h)
 def test_chapter_links(self):
  h=(ROOT/'index.html').read_text();self.assertIn('id="chapter-rail"',h)
  rail=h.split('id="chapter-rail"',1)[1].split('</nav>',1)[0]
  ids=re.findall(r'href="#([^\"]+)"',rail);self.assertEqual(len(ids),6);self.assertEqual(len(set(ids)),6)
  for x in ids:self.assertIn(f'id="{x}"',h)
 def test_reduced_motion_and_no_network(self):
  c=(ROOT/'assets/brand.css').read_text();j=(ROOT/'assets/brand.js').read_text();self.assertIn('prefers-reduced-motion:reduce',c);self.assertIn('html[data-motion=off]',c);self.assertNotRegex(j,r'\b(fetch|eval|Function|XMLHttpRequest|WebSocket)\s*\(');self.assertNotIn('innerHTML',j)
 def test_evidence_revisions(self):
  h=(ROOT/'index.html').read_text();self.assertIn('id="source-ledger"',h);self.assertEqual(h.count('data-evidence-revision='),6);self.assertIn('not application screenshots',h)
