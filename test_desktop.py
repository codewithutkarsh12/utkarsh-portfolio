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
