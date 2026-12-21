from pathlib import Path
import unittest, re, hashlib
ROOT=Path(__file__).resolve().parents[1]

class Spreads(unittest.TestCase):
    def test_contrast(self):
        def lum(h):
            values=[int(h[i:i+2],16)/255 for i in (0,2,4)]
            return sum((v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4)*w for v,w in zip(values,(.2126,.7152,.0722)))
        core=(ROOT/'assets/core.css').read_text()
        atlas=(ROOT/'assets/atlas.css').read_text()
        dark,light=core.split('@media(prefers-color-scheme:light)')
        for css in (atlas+dark,light):
            palette=dict(re.findall(r'--([a-z-]+):#([a-f0-9]{6})(?![a-f0-9])',css))
            for fg,bg in [('ink','bg'),('muted','bg'),('muted','atlas-panel'),('gold','atlas-panel'),('signal-ink','signal-wash'),('atlas-on-accent','accent'),('gold','surface')]:
                a,b=sorted((lum(palette[fg]),lum(palette[bg])))
                self.assertGreaterEqual((b+.05)/(a+.05),4.5,(fg,bg))

    def test_rows(self):
        h=(ROOT/'index.html').read_text()
        self.assertEqual(h.count('class="icon-title"'),7)
        self.assertEqual(h.count('class="course-heading"'),2)
        self.assertEqual(h.count('class="certificate-gallery reveal"'),2)
        self.assertEqual(h.count('class="capture"'),2)

    def test_original_screenshots(self):
        for device,sha in [('desktop','87df786582059ae4c32591eac295b55d4bf6fa561b3fd35e9a58f8bc5d4afd1b'),('mobile','2878be9254fbdebc71b474d3acc96418e7948d95369307b19a0ee310d3d0acd8')]:
            data=(ROOT/f'assets/faculty-{device}.png').read_bytes()
            self.assertEqual(hashlib.sha256(data).hexdigest(),sha)
