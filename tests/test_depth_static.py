from pathlib import Path
import unittest
ROOT=Path(__file__).resolve().parents[1]
class DepthStatic(unittest.TestCase):
 def test_one_conceptual_exhibit(self):
  h=(ROOT/'index.html').read_text();self.assertEqual(h.count('id="depth-exhibit"'),1);self.assertEqual(h.count('class="depth-layer"'),3);self.assertIn('not live execution',h);self.assertIn('src="assets/depth.js"',h);self.assertIn('href="assets/depth.css"',h)
 def test_motion_is_scoped(self):
  c=(ROOT/'assets/depth.css').read_text();self.assertIn('prefers-reduced-motion:no-preference',c);self.assertIn('min-width:701px',c);self.assertIn('html[data-motion=on] .depth-exhibit.depth-active',c);self.assertIn('html[data-motion=off] .depth-arrived',c)
 def test_local_and_no_injection(self):
  j=(ROOT/'assets/depth.js').read_text();self.assertNotRegex(j,r'\b(fetch|eval|Function|XMLHttpRequest|WebSocket)\s*\(');self.assertNotIn('innerHTML',j);self.assertIn('requestAnimationFrame',j)
