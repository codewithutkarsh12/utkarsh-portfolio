import pathlib, unittest, os, hashlib, base64, re, json
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent
class PortfolioTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.p=sync_playwright().start(); cls.browser=cls.p.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox'])
 @classmethod
 def tearDownClass(cls):
  cls.browser.close(); cls.p.stop()
 def page(self,w=1440,h=900,**kw):
  p=self.browser.new_page(viewport={'width':w,'height':h},**kw); p.set_default_timeout(4000); self.addCleanup(p.close); return p
 def test_sections_and_links(self):
  p=self.page(); p.set_content((ROOT/'index.html').read_text())
  for s in ['home','work','about','stack','journey','contact']: self.assertEqual(p.locator('#'+s).count(),1)
  for repo in ['auto-orchestrator','campusresolve-ai','DAILY-ONE-PUSHUP-INCREASE-']: self.assertGreater(p.locator(f'a[href="https://github.com/codewithutkarsh12/{repo}"]').count(),0)
  for a in p.locator('a[target="_blank"]').all(): self.assertIn('noopener',a.get_attribute('rel'))
 def test_filter_and_project_details(self):
  p=self.page(); p.set_content((ROOT/'index.html').read_text()); p.get_by_role('button',name='AI applications',exact=True).click(); self.assertEqual(p.locator('.project:not([hidden])').count(),1); self.assertIn('CampusResolve',p.locator('.project:not([hidden])').inner_text()); p.get_by_role('button',name='All work',exact=True).click(); self.assertEqual(p.locator('.project:not([hidden])').count(),3); p.locator('summary').first.click(); self.assertTrue(p.locator('details').first.get_attribute('open') is not None)
 def test_responsive_and_console(self):
  for w in [320,390,768,1024,1440]:
   with self.subTest(width=w):
    p=self.page(w,900); errors=[]; p.on('pageerror',lambda e:errors.append(str(e))); p.on('console',lambda m: errors.append(m.text) if m.type=='error' else None); p.set_content((ROOT/'index.html').read_text()); p.wait_for_timeout(200); self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),w); self.assertTrue(p.locator('h1').is_visible()); self.assertEqual(errors,[])
 def test_mobile_navigation(self):
  p=self.page(390,844); p.set_content((ROOT/'index.html').read_text()); menu=p.get_by_role('button',name='Menu',exact=True); menu.click(); self.assertEqual(menu.get_attribute('aria-expanded'),'true'); p.locator('#nav-links a[href="#work"]').click(); self.assertEqual(menu.get_attribute('aria-expanded'),'false'); self.assertEqual(p.evaluate('location.hash'),'#work'); menu.click(); p.keyboard.press('Escape'); self.assertEqual(menu.get_attribute('aria-expanded'),'false')
 def test_motion_and_reduced_motion(self):
  p=self.page(); p.set_content((ROOT/'index.html').read_text()); b=p.locator('#motion'); b.click(); self.assertEqual(b.get_attribute('aria-pressed'),'true'); self.assertEqual(p.locator('html').get_attribute('data-motion'),'off'); b.click(); self.assertEqual(p.locator('html').get_attribute('data-motion'),'on'); q=self.page(reduced_motion='reduce'); q.set_content((ROOT/'index.html').read_text()); self.assertEqual(q.locator('html').get_attribute('data-motion'),'off')
 def test_no_script_content(self):
  p=self.page(java_script_enabled=False); p.set_content((ROOT/'index.html').read_text()); self.assertTrue(p.locator('#projects').get_by_text('AUTO Orchestrator',exact=True).is_visible()); self.assertTrue(p.locator('#contact').is_visible()); self.assertEqual(p.locator('.project').count(),3)
 def test_canvas_and_scroll(self):
  p=self.page(); p.set_content((ROOT/'index.html').read_text()); p.wait_for_timeout(300); self.assertGreater(p.locator('canvas').evaluate('(c)=>c.width'),0); p.evaluate('window.scrollTo(0,document.body.scrollHeight)'); p.wait_for_timeout(500); self.assertGreater(float(p.locator('#progress').evaluate('(e)=>e.style.width.replace("%", "")')),50)
 def test_static_security_and_headers(self):
  source=(ROOT/'index.html').read_text(); config=json.loads((ROOT/'vercel.json').read_text()); headers={x['key']:x['value'] for x in config['headers'][0]['headers']}; csp=headers['Content-Security-Policy']
  for tag in ['style','script']:
   payload=re.search(r'<'+tag+r'>(.*?)</'+tag+r'>',source,re.S)[1]; digest='sha256-'+base64.b64encode(hashlib.sha256(payload.encode()).digest()).decode(); self.assertIn(digest,csp)
  self.assertIn("connect-src 'none'",csp); self.assertNotIn('unsafe-inline',csp); self.assertEqual(headers['X-Content-Type-Options'],'nosniff'); self.assertNotRegex(source,r'<script[^>]+src='); self.assertNotRegex(source,r'\b(?:eval|fetch)\s*\(')
 def test_keyboard_and_no_remote_requests(self):
  p=self.page(); requests=[]; p.on('request',lambda r:requests.append(r.url)); p.set_content((ROOT/'index.html').read_text()); p.keyboard.press('Tab'); self.assertEqual(p.locator(':focus').inner_text(),'Skip to content'); p.keyboard.press('Enter'); self.assertEqual(p.evaluate('location.hash'),'#main'); self.assertEqual([u for u in requests if u.startswith(('https://','http://'))],[])
 def test_new_case_studies(self):
  p=self.page(); p.set_content((ROOT/'index.html').read_text()); p.get_by_role('button',name='Android',exact=True).click(); self.assertEqual(p.locator('.project:not([hidden])').count(),1); self.assertIn('RepRise',p.locator('.project:not([hidden])').inner_text()); p.locator('.project:not([hidden]) summary').click(); self.assertIn('Room',p.locator('.project:not([hidden]) details').inner_text()); self.assertEqual(p.locator('#case-stories article').count(),3)
 def test_credentials_and_resume(self):
  p=self.page(); p.set_content((ROOT/'index.html').read_text()); self.assertIn('AI Skills Passport',p.locator('#credentials').inner_text()); self.assertIn('issuer verification pending',p.locator('#credentials').inner_text().lower()); self.assertTrue(p.locator('a[download="Utkarsh-Bhosale-Resume.pdf"]').first.get_attribute('href').startswith('data:application/pdf;base64,')); self.assertIn('mailto:',p.locator('#contact a[href^="mailto:"]').get_attribute('href'))
 def test_scroll_story_and_motion(self):
  p=self.page(); p.set_content((ROOT/'index.html').read_text()); p.locator('#case-stories article').nth(1).scroll_into_view_if_needed(); p.wait_for_timeout(350); self.assertTrue(p.locator('#case-stories article').nth(1).is_visible()); p.locator('#motion').click(); self.assertEqual(p.locator('html').get_attribute('data-motion'),'off'); self.assertEqual(p.locator('#case-stories .story-visual').first.evaluate('(e)=>getComputedStyle(e).transform'),'none')
 def test_contact_update(self):
  p=self.page(390,844); p.set_content((ROOT/'index.html').read_text()); contact=p.locator('#contact'); self.assertEqual(contact.get_by_text('FOCUS',exact=True).count(),0); self.assertEqual(p.get_by_text('LOCAL PORTFOLIO PREVIEW · V2',exact=True).count(),0)
  for selector in ['a[href^="mailto:"]','a[href="https://github.com/codewithutkarsh12"]','a[href="https://in.linkedin.com/in/utkarsh-bhosale-478000284"]']:
   a=contact.locator(selector); self.assertEqual(a.count(),1); self.assertEqual(a.locator('svg').count(),1)
  self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),390)
if __name__=='__main__': unittest.main(verbosity=2)
