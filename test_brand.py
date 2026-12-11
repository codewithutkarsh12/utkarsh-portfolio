from playwright.sync_api import expect
"""V6-specific browser checks; run with existing sandbox-enabled Chromium."""
from test_browser import PortfolioTests
class BrandBrowser(PortfolioTests):
    def test_chapter_state_and_scroll(self):
        p=self.page();self.assertEqual(p.goto(self.url).status,200)
        self.assertTrue(p.locator('.ub-mark').is_visible())
        p.locator('#chapter-rail a[href="#more-work"]').click()
        expect(p.locator('#chapter-rail a[href="#more-work"]')).to_have_attribute('aria-current','location')
        self.assertEqual(p.locator('#more-work').get_attribute('data-chapter-state'),'active')
        self.assertEqual(p.locator('#source-ledger [data-evidence-revision]').count(),6)
    def test_brand_reduced_motion_and_mobile(self):
        p=self.page(390,reduced_motion='reduce',has_touch=True,is_mobile=True);self.assertEqual(p.goto(self.url).status,200)
        self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),390)
        self.assertEqual(p.locator('.ub-mark path').first.evaluate('(e)=>getComputedStyle(e).animationName'),'none')
        self.assertTrue(p.locator('#chapter-rail').is_visible())
