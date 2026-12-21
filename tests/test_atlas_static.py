"""Structural checks supplement but do not replace browser rendering."""
import unittest, pathlib, re
ROOT=pathlib.Path(__file__).resolve().parents[1]
class AtlasStatic(unittest.TestCase):
    def test_local_theme_assets(self):
        html=(ROOT/'index.html').read_text()
        self.assertIn('<script src="assets/atlas.js"></script>',html)
        self.assertIn('href="assets/atlas.css"',html)
        self.assertNotIn('id="theme-toggle"',html)
        self.assertIn('class="hero-visual press-panel"',html)
    def test_motion_fallbacks(self):
        css=(ROOT/'assets/atlas.css').read_text()
        for text in ['prefers-reduced-motion:reduce','html[data-motion=off] .press-arrived','@supports']:
            self.assertIn(text,css)
    def test_no_network_or_dynamic_execution(self):
        source=(ROOT/'assets/atlas.js').read_text()
        self.assertNotRegex(source,r'\b(fetch|eval|Function|XMLHttpRequest|WebSocket)\s*\(')
        self.assertNotIn('innerHTML',source)
    def test_theme_token_contrast(self):
        def luminance(hex):
            rgb=[int(hex[i:i+2],16)/255 for i in (1,3,5)]
            rgb=[v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in rgb]
            return sum(v*w for v,w in zip(rgb,(.2126,.7152,.0722)))
        def contrast(a,b):
            x,y=sorted((luminance(a),luminance(b)))
            return (y+.05)/(x+.05)
        import re
        css=(ROOT/'assets/atlas.css').read_text()
        palette=dict(re.findall(r'--([a-z-]+):(#[0-9a-f]{6})',css))
        values=tuple(palette[k] for k in ('ink','muted','accent','bg','surface','atlas-panel','atlas-on-accent'))
        for ink,muted,accent,bg,surface,panel,onaccent in [values]:
            for fg in (ink,muted,accent):
                for background in (bg,surface,panel):
                    self.assertGreaterEqual(contrast(fg,background),4.5,(fg,background))
            self.assertGreaterEqual(contrast(onaccent,accent),4.5)
