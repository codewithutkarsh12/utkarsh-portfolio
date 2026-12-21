"""Run with python -m unittest test_badge after the regular browser suite."""
import unittest
import test_browser as harness
from playwright.sync_api import expect

class BadgeBrowser(unittest.TestCase):
    setUpClass = classmethod(harness.PortfolioTests.setUpClass.__func__)
    tearDownClass = classmethod(harness.PortfolioTests.tearDownClass.__func__)
    page = harness.PortfolioTests.page

    def test_badge_navigation(self):
        for width in (320, 390, 768, 1024, 1440):
            with self.subTest(width=width):
                p = self.page(width, has_touch=width <= 768)
                p.add_init_script("Object.defineProperty(navigator,'gpu',{value:undefined})")
                p.goto(self.url)
                jump = p.locator('a[href="#claude-101"]')
                if width <= 768:
                    jump.tap()
                else:
                    jump.press('Enter')
                image = p.locator('#claude-101 img')
                expect(image).to_be_in_viewport()
                expect(image).to_have_js_property('naturalWidth', 1649)
                self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'), width)
                for link in p.locator('#claude-101 a').all():
                    self.assertGreaterEqual(link.bounding_box()['height'], 44)
                p.locator('.badge-print').focus()
                p.keyboard.press('Tab')
                expect(p.locator('.enlarge')).to_be_focused()
                p.keyboard.press('Enter')
                expect(p.locator('#original')).to_be_visible()
                p.locator('#zoom').click()
                expect(p.locator('#zoom')).to_have_attribute('aria-pressed', 'true')
                p.keyboard.press('Escape')
                expect(p.locator('.enlarge')).to_be_focused()
                p.keyboard.press('Tab')
                expect(p.locator('#claude-101 a.btn')).to_be_focused()
                if width <= 768:
                    p.locator('.badge-print').tap()
                else:
                    p.locator('.badge-print').press('Enter')
                expect(p).to_have_url(self.url+'/assets/claude-101.webp')

    def test_missing_image_and_form(self):
        p = self.page(390, reduced_motion='reduce')
        p.route('**/claude-101.webp', lambda route: route.abort())
        p.goto(self.url+'/#claude-101')
        expect(p.locator('#claude-101 a.btn')).to_be_visible()
        expect(p.locator('#claude-101 img')).to_have_js_property('complete', True)
        expect(p.locator('#claude-101 img')).to_have_js_property('naturalWidth', 0)
        self.assertFalse(p.locator('#recruiter-form').evaluate('form=>form.checkValidity()'))
        p.fill('#r-email','invalid')
        self.assertTrue(p.locator('#r-email').evaluate('x=>x.validity.typeMismatch'))
        expect(p.locator('#draft-link')).to_be_hidden()

    def test_motion_and_loading(self):
        p = self.page()
        p.goto(self.url+'/#claude-101')
        image = p.locator('#claude-101 img')
        expect(image).to_have_js_property('naturalWidth', 1649)
        self.assertEqual(image.get_attribute('loading'), 'lazy')
        p.locator('.badge-print').hover()
        frames = p.evaluate("""async () => {
          const samples = [];
          for(let i=0;i<31;i++) samples.push(await new Promise(requestAnimationFrame));
          return samples.slice(1).map((t,i)=>t-samples[i]);
        }""")
        print('Frame intervals in ms', frames)
        self.assertLess(sorted(frames)[28], 50)
        p.emulate_media(reduced_motion='reduce')
        expect(p.locator('.badge-print')).to_have_css('transform','none')


    def test_chapter_dial(self):
        for width in (360, 768, 1440):
            with self.subTest(width=width):
                p = self.page(width,has_touch=True)
                p.goto(self.url)
                dial = p.locator('#dial-link')
                dial.press('ArrowRight')
                expect(dial).to_have_attribute('href','#education')
                p.locator('#back-stop').tap()
                expect(dial).to_have_attribute('href','#about')
                p.emulate_media(reduced_motion='reduce')
                expect(p.locator('.graduations')).to_have_css('transform','none')
                dial.press('Enter')
                expect(p).to_have_url(self.url+'/#about')
                expect(p.locator('#about')).to_be_in_viewport()
                p.close()
