from pathlib import Path
import re, unittest
ROOT=Path(__file__).resolve().parents[1]
class FlatStatic(unittest.TestCase):
 def test_no_diagram_exhibits(self):
  h=(ROOT/'index.html').read_text()
  for x in ('atlas-scene','signal-stack','workflow-lens','ambient-lattice','story-diagram','rep-chart','creative-art','data-lens-stage','data-signal-stage','project-art'):
   self.assertNotIn(x,h)
 def test_3d_runtime_is_scoped_to_exhibit(self):
  for p in (ROOT/'assets').glob('*.css'):
   if p.name != 'depth.css': self.assertNotRegex(p.read_text(),r'(?i)\b(?:perspective|transform-style)\s*:|\b(?:rotate[xyz]|translatez|translate3d|matrix3d|scale3d|perspective)\s*\(')
  for name in ('lens','signal','exhibit'):
   for ext in ('js','css'):self.assertFalse((ROOT/'assets'/f'{name}.{ext}').exists())
 def test_new_visual_direction(self):
  h=(ROOT/'index.html').read_text();c=(ROOT/'assets/atlas.css').read_text()
  self.assertIn('assets/core.webp',h);self.assertIn('#e4c58c',c);self.assertNotIn('#101c19',c)
  self.assertEqual(h.count('class="project-cover"'),4)
 def test_motion_and_security(self):
  c=(ROOT/'assets/atlas.css').read_text();j=(ROOT/'assets/atlas.js').read_text()
  self.assertIn('prefers-reduced-motion:reduce',c);self.assertIn('html[data-motion=off]',c)
  self.assertNotRegex(j,r'\b(fetch|eval|Function|XMLHttpRequest|WebSocket)\s*\(')
  self.assertNotIn('innerHTML',j)
