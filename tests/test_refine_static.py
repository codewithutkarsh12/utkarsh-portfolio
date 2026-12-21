from pathlib import Path
import unittest
ROOT=Path(__file__).resolve().parents[1]
class RefineStatic(unittest.TestCase):
 def test_system_palette(self):
  h=(ROOT/'index.html').read_text();j=(ROOT/'assets/atlas.js').read_text()
  for token in ('theme-toggle','theme-choices','data-theme-option'): self.assertNotIn(token,h)
  self.assertIn("light.matches?'light':'dark'",j)
  self.assertIn("prefers-color-scheme:light",(ROOT/'assets/core.css').read_text())
  self.assertNotIn('portfolio-theme',j)
  for name in ('site','atlas','refine','highlights'):
   css=(ROOT/f'assets/{name}.css').read_text()
   self.assertNotIn('prefers-color-scheme:dark',css)
   self.assertNotIn('[data-theme=dark]',css)
 def test_depth_controls(self):
  h=(ROOT/'index.html').read_text();j=(ROOT/'assets/depth.js').read_text()
  for name in ('depth-controls','depth-range','depth-auto','depth-status'): self.assertIn(f'id="{name}"',h)
  self.assertIn('depthProgress',j);self.assertIn('aria-valuetext',j)
 def test_refinement_css(self):
  h=(ROOT/'index.html').read_text();c=(ROOT/'assets/refine.css').read_text()
  self.assertIn('href="assets/refine.css"',h)
  for token in ('prefers-reduced-motion:reduce','html[data-motion=off]','focus-visible','--chapter-phase','radial-gradient'):
   self.assertIn(token,c)
 def test_existing_controls_and_links(self):
  h=(ROOT/'index.html').read_text()
  for name in ('motion','nav-links','ask-form','recruiter-form','source-ledger','depth-exhibit'):
   self.assertIn(f'id="{name}"',h)
  self.assertEqual(h.count('data-evidence-revision='),6)
