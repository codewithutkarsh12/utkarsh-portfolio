from playwright.sync_api import expect
"""V4.1 browser behavior gates; uses the existing sandbox-enabled harness."""
import unittest,re
import test_browser as harness

class MotionTests(unittest.TestCase):
    setUpClass = classmethod(harness.PortfolioTests.setUpClass.__func__)
    tearDownClass = classmethod(harness.PortfolioTests.tearDownClass.__func__)
    page = harness.PortfolioTests.page

    def test_dark_only_ignores_legacy_preference(self):
        p=self.page(color_scheme='dark');p.add_init_script("localStorage.setItem('portfolio-theme','dark')");p.goto(self.url)
        self.assertEqual(p.locator('html').get_attribute('data-theme'),'dark')
        self.assertEqual(p.locator('#theme-toggle,#theme-choices').count(),0)
        p.reload();self.assertEqual(p.locator('body').evaluate('el=>getComputedStyle(el).colorScheme'),'dark')
    def test_scoped_art_and_motion_pause(self):
        p=self.page();p.goto(self.url)
        self.assertEqual(p.locator('#atlas-scene,#ambient-lattice,#signal-stack,#workflow-lens,.story-diagram').count(),0)
        self.assertEqual(p.locator('.project-cover').count(),4)
        self.assertEqual(p.locator('#depth-exhibit .depth-layer').count(),3)
        p.locator('#motion').click()
        self.assertEqual(p.locator('html').get_attribute('data-motion'),'off')
        self.assertEqual(p.locator('.press-panel').evaluate('el=>getComputedStyle(el).animationName'),'none')

    def test_scroll_chapter_and_case_study(self):
        p=self.page();p.goto(self.url)
        p.locator('#chapter-rail a[href="#case-stories"]').click()
        expect(p.locator('#case-stories')).to_have_attribute('data-chapter-state','active')
        self.assertTrue(p.locator('.story-copy').first.is_visible())

    def test_dark_mobile_no_overflow_and_touch(self):
        for w in (320,390,768):
            with self.subTest(width=w):
                p=self.page(w, has_touch=True, is_mobile=True,color_scheme='dark');errors=[]
                p.on('pageerror',lambda e:errors.append(str(e)));p.on('console',lambda e:errors.append(e.text) if e.type=='error' else None)
                p.goto(self.url);self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),w)
                self.assertEqual(p.locator('html').get_attribute('data-theme'),'dark')
                self.assertEqual(p.locator('.project-cover').first.evaluate('el=>getComputedStyle(el).transform'),'none')
                self.assertEqual(errors,[])

    def test_reduced_motion_and_no_js(self):
        p=self.page(reduced_motion='reduce');p.goto(self.url)
        self.assertEqual(p.locator('.project-cover').first.evaluate('el=>getComputedStyle(el).transform'),'none')
        self.assertEqual(p.locator('.press-panel').evaluate('el=>getComputedStyle(el).animationName'),'none')
        q=self.page(java_script_enabled=False,color_scheme='dark');q.goto(self.url)
        self.assertTrue(q.locator('.press-panel').is_visible());self.assertTrue(q.locator('#work').is_visible())
        self.assertEqual(q.locator('#theme-toggle').count(),0)
        self.assertEqual(q.locator('body').evaluate('el=>getComputedStyle(el).colorScheme'),'dark')

    def test_depth_scroll_and_pause(self):
        p=self.page(1440);p.goto(self.url)
        p.locator('#depth-exhibit').scroll_into_view_if_needed()
        p.locator('#depth-exhibit.depth-active').wait_for(state='attached')
        p.evaluate("window.scrollBy(0, -160)")
        p.wait_for_timeout(250)
        first=p.locator('#depth-exhibit').evaluate("el=>parseFloat(el.style.getPropertyValue('--depth-gap'))")
        p.evaluate("window.scrollBy(0, 300)")
        p.wait_for_timeout(250)
        second=p.locator('#depth-exhibit').evaluate("el=>parseFloat(el.style.getPropertyValue('--depth-gap'))")
        self.assertGreater(second,first)
        p.locator('#motion').click()
        p.locator('#depth-exhibit.depth-active').wait_for(state='detached')
        self.assertEqual(p.locator('.depth-layer').first.evaluate('el=>getComputedStyle(el).transform'),'none')

    def test_depth_mobile_and_reduced_fallback(self):
        for options in ({'width':390,'has_touch':True,'is_mobile':True},{'width':1440,'reduced_motion':'reduce'},{'width':1440,'java_script_enabled':False}):
            p=self.page(**options);p.goto(self.url);p.locator('#depth-exhibit').scroll_into_view_if_needed()
            self.assertEqual(p.locator('.depth-layer').count(),3)
            for layer in p.locator('.depth-layer').all():
                self.assertTrue(layer.is_visible())
                self.assertEqual(layer.evaluate('el=>getComputedStyle(el).transform'),'none')
            self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),options['width'])

    def test_os_theme_changes_follow_device(self):
        p=self.page(color_scheme='light');p.goto(self.url)
        expect(p.locator('html')).to_have_attribute('data-theme','light')
        expect(p.locator('body')).to_have_css('color-scheme','light')
        p.emulate_media(color_scheme='dark')
        expect(p.locator('html')).to_have_attribute('data-theme','dark')
        self.assertEqual(p.locator('body').evaluate('el=>getComputedStyle(el).colorScheme'),'dark')
        self.assertEqual(p.locator('[data-theme-option]').count(),0)
    def test_manual_depth_and_automatic_restore(self):
        p=self.page(1440);p.goto(self.url)
        controls=p.locator('#depth-controls');controls.scroll_into_view_if_needed()
        self.assertTrue(controls.is_visible())
        p.locator('#depth-range').fill('40');p.locator('#depth-range').focus();p.keyboard.press('Home')
        expect(p.locator('#depth-auto')).to_have_attribute('aria-pressed','false')
        p.keyboard.press('End')
        expect(p.locator('#depth-range')).to_have_value('100')
        expect(p.locator('#depth-exhibit')).to_have_css('--depth-gap','118.00px')
        p.evaluate('window.scrollBy(0, -100)')
        self.assertEqual(p.locator('#depth-range').input_value(),'100')
        p.locator('#depth-auto').click()
        expect(p.locator('#depth-auto')).to_have_attribute('aria-pressed','true')
        p.locator('#motion').click()
        expect(p.locator('#depth-controls')).to_have_attribute('hidden','')
        self.assertEqual(p.locator('.depth-layer').first.evaluate('el=>getComputedStyle(el).transform'),'none')

    def test_direct_theme_touch_and_fallback(self):
        p=self.page(320,has_touch=True,is_mobile=True,color_scheme='dark');p.goto(self.url)
        self.assertEqual(p.locator('html').get_attribute('data-theme'),'dark')
        self.assertTrue(p.locator('#depth-controls').is_hidden())
        self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),320)
        q=self.page(reduced_motion='reduce');q.goto(self.url)
        self.assertTrue(q.locator('#depth-controls').is_hidden())
        self.assertEqual(q.locator('#theme-choices').count(),0)

    def test_signal_highlights_and_link(self):
        p=self.page(1440);p.goto(self.url)
        self.assertEqual(p.locator('.project-symbol').count(),7)
        self.assertGreaterEqual(p.locator('.focus-keyword').count(),5)
        link=p.locator('#latest-update a')
        self.assertEqual(link.get_attribute('href'),'https://lnkd.in/p/ds2D6BJW')
        link.focus()
        self.assertNotEqual(link.evaluate('el=>getComputedStyle(el).outlineStyle'),'none')
        self.assertEqual(p.locator('[data-evidence-revision]').count(),6)

    def test_signal_mobile_and_reduced_motion(self):
        p=self.page(320,has_touch=True,is_mobile=True,reduced_motion='reduce');p.goto(self.url)
        p.locator('#latest-update').scroll_into_view_if_needed()
        self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),320)
        for el in p.locator('.project-symbol,.latest-signal').all():
            self.assertEqual(el.evaluate('el=>getComputedStyle(el).animationName'),'none')
        self.assertEqual(p.locator('#latest-update a').evaluate('el=>getComputedStyle(el).transform'),'none')

    def test_repeat_reveal_on_return_scroll(self):
        p=self.page(1440);p.goto(self.url)
        card=p.locator('#work .project').first
        expect(card).to_have_class(re.compile(r'\bscroll-pending\b'))
        card.scroll_into_view_if_needed()
        expect(card).not_to_have_class(re.compile(r'\bscroll-pending\b'))
        p.evaluate('window.scrollTo({top:0,behavior:"instant"})')
        expect(card).to_have_class(re.compile(r'\bscroll-pending\b'))
        card.scroll_into_view_if_needed()
        expect(card).not_to_have_class(re.compile(r'\bscroll-pending\b'))

if __name__=='__main__': unittest.main(verbosity=2)
