from pathlib import Path
from html.parser import HTMLParser
import unittest,re
ROOT=Path(__file__).resolve().parents[1]
class Highlights(unittest.TestCase):
 def setUp(self): self.h=(ROOT/'index.html').read_text(); self.c=(ROOT/'assets/highlights.css').read_text() if (ROOT/'assets/highlights.css').exists() else ''
 def test_latest_update_is_link_only_not_unverified_project(self):
  self.assertIn('id="latest-update"',self.h)
  self.assertIn('href="https://lnkd.in/p/ds2D6BJW"',self.h)
  self.assertIn('Project details pending verification',self.h)
  self.assertEqual(self.h.count('data-evidence-revision='),6)
 def test_highlighted_terms(self):
  for term in ('skill routing','advisory triage','offline-first Android habit tracker','deterministic calculations','Canvas 2D'):
   self.assertIn(f'<strong class="focus-keyword">{term}</strong>',self.h)
 def test_icon_system(self):
  self.assertEqual(self.h.count('class="project-symbol"'),7)
  self.assertIn('href="assets/highlights.css"',self.h)
  self.assertIn('aria-hidden="true" class="project-symbol"',self.h)
 def test_motion_safety(self):
  for term in ('prefers-reduced-motion:reduce','html[data-motion=off]','focus-visible',':active','hover:hover','pointer:fine'):
   self.assertIn(term,self.c)
  self.assertNotIn('infinite',self.c)
 def test_single_palette_and_exhibit_preserved(self):
  for term in ('id="depth-exhibit"','id="depth-range"'):
   self.assertIn(term,self.h)
  self.assertNotIn('data-theme-option',self.h)
  self.assertIn('border-radius:50%',self.c)
