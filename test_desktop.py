"""V3.5 desktop layout checks. Uses the existing sandboxed browser harness."""
import unittest
import test_browser as harness

class Desktop(unittest.TestCase):
    setUpClass = classmethod(harness.PortfolioTests.setUpClass.__func__)
    tearDownClass = classmethod(harness.PortfolioTests.tearDownClass.__func__)
    page = harness.PortfolioTests.page

    def test_desktop(self):
        for w,h in [(1024,768),(1061,768),(1280,720),(1366,768),(1440,900),
                    (1920,1080),(2560,1440),(3840,2160)]:
            with self.subTest(width=w):
                p = self.page(w,reduced_motion='reduce')
                p.set_viewport_size(dict(width=w,height=h))
                p.goto(self.url)
                p.evaluate('document.fonts.ready')
                viewport = p.evaluate('document.documentElement.clientWidth')
                self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),viewport)
                target = min(1440,viewport-2*max(48,min(96,w*.05)))
                for el in p.locator('.nav.wrap, #home, section.wrap').all():
                    box = el.bounding_box()
                    self.assertAlmostEqual(box['width'],target,delta=1)
                    self.assertAlmostEqual(2*box['x']+box['width'],viewport,delta=1)
                for selector in ['.hero-actions','.hero-facts','.dial-index']:
                    box = p.locator(selector).bounding_box()
                    self.assertLessEqual(box['y']+box['height'],h+1)
                self.assertTrue(p.locator('.nav').evaluate('n=>n.scrollWidth<=n.clientWidth'))
                if w==1920:
                    self.assertLessEqual(p.locator('#home').evaluate('e=>e.getBoundingClientRect().bottom'),h)
                p.close()

    def test_phone_themes_gallery_and_motion(self):
        from playwright.sync_api import expect
        for scheme in ('light','dark'):
            for width in (320,390,768):
                with self.subTest(scheme=scheme,width=width):
                    p=self.page(width,color_scheme=scheme,has_touch=True,is_mobile=True,reduced_motion='reduce')
                    p.goto(self.url)
                    expect(p.locator('body')).to_have_css('color-scheme',scheme)
                    self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),width)
                    for preview in p.locator('.capture').all():
                        preview.tap()
                        expect(p.locator('#original')).to_be_visible()
                        p.locator('#zoom').tap()
                        expect(p.locator('.viewport img')).to_have_js_property('complete',True)
                        self.assertGreater(p.locator('.viewport img').evaluate('img=>img.naturalWidth'),0)
                        p.locator('#dismiss').tap()
                        expect(preview).to_be_focused()
                    for card in p.locator('#credentials .certificate-gallery').all():
                        media=card.locator('img').bounding_box()
                        title=card.locator('h3').bounding_box()
                        self.assertGreater(title['y'],media['y']+media['height'])
                    expect(p.locator('#credentials h2')).to_have_css('animation-name','none')
                    p.close()

    def test_prism_pair_and_fonts(self):
        for w in (320,390,768,801,1024,1440,1920,2560):
            with self.subTest(width=w):
                p=self.page(w,reduced_motion='reduce')
                p.goto(self.url)
                p.evaluate('document.fonts.ready')
                self.assertTrue(p.evaluate("""()=>['800 40px Syne','400 16px DM','700 16px DM'].every(f=>document.fonts.check(f))"""))
                self.assertTrue(p.locator('h1').evaluate('e=>e.scrollWidth<=e.clientWidth+1'))
                for selector in ('.award-pair .certificate-gallery','#projects .project'):
                    boxes=[e.bounding_box() for e in p.locator(selector).all()[:2]]
                    if w>800:
                        self.assertAlmostEqual(boxes[0]['y'],boxes[1]['y'],delta=1)
                        self.assertGreater(boxes[1]['x'],boxes[0]['x'])
                    else:
                        self.assertGreater(boxes[1]['y'],boxes[0]['y'])
                p.close()
