from pathlib import Path
import unittest,re
root=Path(__file__).resolve().parents[1]
class Visual(unittest.TestCase):
 def test_certificate_pair(self):
  h=(root/'index.html').read_text()
  self.assertIn('class="award-pair"',h)
  self.assertEqual(h.count('class="award-number"'),2)
  self.assertEqual(h.count('class="course-actions"'),2)
 def test_font_delivery(self):
  css=(root/'assets/prism.css').read_text()
  self.assertEqual(css.count('font-display:swap'),3)
  self.assertIn("font-src 'self'",(root/'vercel.json').read_text())
  for name in ('Syne','DM-Regular','DM-Bold'):
   self.assertEqual((root/f'assets/{name}.woff').read_bytes()[:4],b'wOFF')
  for name in ('Syne','DMSans'):
   self.assertIn('SIL OPEN FONT LICENSE',(root/f'assets/OFL-{name}.txt').read_text().upper())
 def test_movement(self):
  css=(root/'assets/prism.css').read_text()
  self.assertIn('prefers-reduced-motion:no-preference',css)
  self.assertIn('data-motion=on',css)
  self.assertNotIn('infinite',css)
  self.assertIn('labFrames',(root/'assets/atlas.js').read_text())
 def test_palette(self):
  def lum(h):
   a=[int(h[i:i+2],16)/255 for i in (0,2,4)]
   return sum((v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4)*w for v,w in zip(a,(.2126,.7152,.0722)))
  css=(root/'assets/prism.css').read_text()
  for part in css.split('@media(prefers-color-scheme:light)'):
   colors=dict(re.findall(r'--([a-z-]+):#([a-f0-9]{6})',part))
   for fg,bg in [('ink','surface'),('muted','surface'),('muted','bg'),('gold','atlas-panel'),('pink','bg'),('signal-ink','signal-wash'),('action-ink','action'),('accent','bg')]:
    a,b=sorted([lum(colors[fg]),lum(colors[bg])])
    self.assertGreaterEqual((b+.05)/(a+.05),4.5,(fg,bg))
