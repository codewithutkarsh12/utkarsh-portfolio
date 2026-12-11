from pathlib import Path
import unittest,re
ROOT=Path(__file__).resolve().parents[1]
class RepeatStatic(unittest.TestCase):
 def test_campuspilot_in_both_showcases(self):
  h=(ROOT/'index.html').read_text()
  work=re.search(r'<section[^>]*id="work"[^>]*>(.*?)</section>',h,re.S).group(1)
  hack=re.search(r'<section[^>]*id="more-work"[^>]*>(.*?)</section>',h,re.S).group(1)
  self.assertEqual(work.count('class="project reveal"'),4)
  self.assertEqual(work.count('data-category="apps"'),2)
  self.assertIn('<h3>CampusPilot AI</h3>',work)
  self.assertIn('<h3>CampusPilot AI</h3>',hack)
  self.assertIn('https://github.com/codewithutkarsh12/CAMPUSPILOT-AI',work)
  self.assertEqual(h.count('data-evidence-revision='),6)
 def test_about_and_toolkit_emphasis(self):
  h=(ROOT/'index.html').read_text()
  about=re.search(r'<section[^>]*id="about"[^>]*>(.*?)</section>',h,re.S).group(1)
  stack=re.search(r'<section[^>]*id="stack"[^>]*>(.*?)</section>',h,re.S).group(1)
  for term in ('software engineering','applied AI','hands-on work'):
   self.assertIn('<strong class="focus-keyword">'+term+'</strong>',about)
  for term in ('AI applications','Python · learning','Project documentation'):
   self.assertIn('<span class="tag key-skill">'+term+'</span>',stack)
 def test_repeat_motion_and_fallbacks(self):
  js=(ROOT/'assets/atlas.js').read_text();css=(ROOT/'assets/refine.css').read_text()
  self.assertIn("classList.toggle('scroll-pending',pending)",js)
  self.assertIn("classList.toggle('seen',!pending)",js)
  self.assertNotIn('observer.unobserve(e.target)',js)
  self.assertNotIn('observer.unobserve(e.target)',(ROOT/'assets/depth.js').read_text())
  for token in ('scroll-ready.scroll-pending','scroll-ready:focus-within','html[data-motion=off] .scroll-ready','prefers-reduced-motion:reduce'):
   self.assertIn(token,css)
