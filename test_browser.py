"""Browser release gate. Requires existing Playwright and sandbox-enabled Chromium.
No downloads, package installation or fallback to --no-sandbox occurs here.
"""
import os, pathlib, threading, unittest
from http.server import ThreadingHTTPServer
from playwright.sync_api import sync_playwright
from serve import Handler
from build import build
ROOT=pathlib.Path(__file__).resolve().parent
class PortfolioTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p=sync_playwright().start()
        try:
            options={'chromium_sandbox': True, 'headless': os.getenv('HEADLESS', '1') != '0'}
            executable = os.getenv('CHROMIUM')
            channel = os.getenv('BROWSER_CHANNEL')
            if executable and channel:
                raise ValueError('Set CHROMIUM or BROWSER_CHANNEL, not both.')
            if channel:
                if channel not in ('msedge', 'chrome'):
                    raise ValueError('BROWSER_CHANNEL must be msedge or chrome.')
                options['channel'] = channel
            elif executable:
                if not pathlib.Path(executable).is_file():
                    raise FileNotFoundError('CHROMIUM must name an existing browser executable.')
                options['executable_path'] = executable
            cls.browser=cls.p.chromium.launch(**options)
        except Exception:
            cls.p.stop()
            raise
        build()
        cls.server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
        cls.thread=threading.Thread(target=cls.server.serve_forever,daemon=True);cls.thread.start()
        cls.url=f'http://127.0.0.1:{cls.server.server_port}'
    @classmethod
    def tearDownClass(cls):
        cls.browser.close();cls.p.stop();cls.server.shutdown();cls.server.server_close();cls.thread.join()
    def page(self,width=1440,**options):
        page=self.browser.new_page(viewport={'width':width,'height':900},**options)
        self.addCleanup(page.close);page.set_default_timeout(5000)
        return page
    def test_viewports_console_and_screenshots(self):
        output=ROOT/'artifacts';output.mkdir(exist_ok=True)
        for width in (320,390,768,1024,1440,1920):
            with self.subTest(width=width):
                p=self.page(width);errors=[]
                p.on('pageerror',lambda e:errors.append(str(e)))
                p.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
                self.assertEqual(p.goto(self.url).status,200)
                self.assertTrue(p.locator('h1').is_visible())
                self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),width)
                p.screenshot(path=str(output/f'after-{width}.png'),full_page=True)
                p.locator('#contact').scroll_into_view_if_needed()
                self.assertEqual(errors,[])
    def test_guide_regressions(self):
        p=self.page();p.goto(self.url)
        for q,answer in [('AI Skills Passport','certificate'),('programming languages','foundations'),('GitHub','github.com/codewithutkarsh12'),('spoken languages','Marathi')]:
            p.locator('#ask-input').fill(q);p.locator('#ask-form button').click()
            self.assertIn(answer,p.locator('#ask-answer').inner_text())
        p.locator('#ask-input').fill('<img src=x onerror=alert(1)>');p.locator('#ask-form button').click()
        self.assertEqual(p.locator('#ask-answer img').count(),0)
    def test_filters(self):
        p=self.page();p.goto(self.url)
        for label,count in [('AI applications',2),('Android',1),('All work',4)]:
            p.get_by_role('button',name=label,exact=True).click()
            self.assertEqual(p.locator('.project:not([hidden])').count(),count)
            self.assertIn(str(count),p.locator('#filter-status').inner_text())
    def test_keyboard_and_menu(self):
        p=self.page(390);p.goto(self.url);p.keyboard.press('Tab')
        self.assertEqual(p.locator(':focus').inner_text(),'Skip to content')
        p.keyboard.press('Enter');self.assertTrue(p.url.endswith('#main'))
        p.locator('#menu').click();self.assertEqual(p.locator('#menu').get_attribute('aria-expanded'),'true')
        p.keyboard.press('Escape');self.assertEqual(p.locator(':focus').get_attribute('id'),'menu')
        self.assertEqual(p.locator('#menu').get_attribute('aria-expanded'),'false')
    def test_touch_filter(self):
        p=self.page(390,has_touch=True,is_mobile=True);p.goto(self.url)
        p.get_by_role('button',name='Android',exact=True).tap()
        self.assertIn('RepRise',p.locator('.project:not([hidden])').inner_text())
    def test_reduced_motion_and_no_js(self):
        p=self.page(reduced_motion='reduce');p.goto(self.url)
        self.assertEqual(p.locator('html').get_attribute('data-motion'),'off')
        p.locator('#motion').click();self.assertEqual(p.locator('html').get_attribute('data-motion'),'on')
        q=self.page(java_script_enabled=False);q.goto(self.url)
        self.assertTrue(q.locator('h1').is_visible());self.assertEqual(q.locator('.project').count(),4)
    def test_certificate_resume_and_contact(self):
        p=self.page();p.goto(self.url);p.locator('#cert-toggle').click()
        self.assertTrue(p.locator('#cert-dialog').is_visible());p.keyboard.press('Escape')
        self.assertFalse(p.locator('#cert-dialog').is_visible())
        with p.expect_download() as info:p.locator('a[download]').first.click()
        self.assertEqual(info.value.suggested_filename,'Utkarsh-Bhosale-Resume.pdf')
        p.locator('#r-name').fill('Test Recruiter');p.locator('#r-email').fill('test@example.com');p.locator('#r-message').fill('Synthetic enquiry')
        p.locator('#recruiter-form button').click();self.assertIn('not sent',p.locator('#draft-status').inner_text())
        self.assertTrue(p.locator('#draft-link').get_attribute('href').startswith('mailto:'))
        p.locator('#r-message').fill('Changed');self.assertTrue(p.locator('#draft-link').is_hidden())
if __name__=='__main__':unittest.main(verbosity=2)
