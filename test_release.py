import unittest, pathlib, threading, json, os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).parent
class ReleaseTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  class Handler(BaseHTTPRequestHandler):
   def do_GET(self):
    if self.path.split('?')[0] not in ['/', '/index.html']: self.send_error(404); return
    self.send_response(200); self.send_header('Content-Type','text/html; charset=utf-8')
    for h in json.loads((ROOT/'vercel.json').read_text())['headers'][0]['headers']: self.send_header(h['key'],h['value'])
    self.end_headers(); self.wfile.write((ROOT/'index.html').read_bytes())
   def log_message(self,*args): pass
  cls.server=ThreadingHTTPServer(('127.0.0.1',0),Handler);threading.Thread(target=cls.server.serve_forever,daemon=True).start();cls.url='https://portfolio.test'
  cls.p=sync_playwright().start();cls.browser=cls.p.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox'])
 @classmethod
 def tearDownClass(cls):
  cls.browser.close();cls.p.stop();cls.server.shutdown();cls.server.server_close()
 def page(self,w=1440,h=900,**kw):
  p=self.browser.new_page(viewport={'width':w,'height':h},**kw);p.set_default_timeout(4000); p.route('**/*',lambda route: route.fulfill(status=200,headers={'Content-Type':'text/html; charset=utf-8',**{h['key']:h['value'] for h in json.loads((ROOT/'vercel.json').read_text())['headers'][0]['headers']}},body=(ROOT/'index.html').read_bytes()) if route.request.url==self.url+'/' else route.abort()); self.addCleanup(p.close);return p
 def load(self,p):
  csp=next(h['value'] for h in json.loads((ROOT/'vercel.json').read_text())['headers'][0]['headers'] if h['key']=='Content-Security-Policy').replace("; frame-ancestors 'none'",'')
  p.set_content((ROOT/'index.html').read_text().replace('<head>','<head><meta http-equiv="Content-Security-Policy" content="'+csp+'">',1))
 def test_restored_sections(self):
  p=self.page();self.load(p); self.assertEqual(p.locator('main section').count(),12)
  for s in ['about','stack','activity','education','credentials','blog','assistant','contact']: self.assertEqual(p.locator('#'+s).count(),1)
  self.assertIn('EXPECTED GRADUATION',p.locator('#about').inner_text());self.assertIn('German',p.locator('#stack').inner_text())
 def test_certificate_preview(self):
  p=self.page(390,844);self.load(p);im=p.locator('#cert-image');im.scroll_into_view_if_needed();self.assertGreater(im.evaluate('(i)=>i.naturalWidth'),500);p.locator('#cert-toggle').click();self.assertTrue(p.locator('#cert-dialog').is_visible());p.keyboard.press('Escape');self.assertFalse(p.locator('#cert-dialog').is_visible())
 def test_sections_never_invisible(self):
  p=self.page();self.load(p);self.assertEqual(p.locator('#about .about-text').evaluate('(e)=>getComputedStyle(e).opacity'),'1');self.assertEqual(p.locator('#credentials .section-head').evaluate('(e)=>getComputedStyle(e).opacity'),'1')
 def test_http_and_browser(self):
  for w in [320,390,768,1024,1440]:
   with self.subTest(width=w):
    p=self.page(w);errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.on('console',lambda m:errors.append(m.text) if m.type=='error' else None);self.load(p);p.locator('#contact').scroll_into_view_if_needed();p.wait_for_timeout(150);self.assertLessEqual(p.evaluate('document.documentElement.scrollWidth'),w);self.assertEqual(errors,[])
 def test_guide_and_draft(self):
  p=self.page();self.load(p);p.locator('[data-question="What is RepRise?"]').click();self.assertIn('Android habit tracker',p.locator('#ask-answer').inner_text());p.locator('#r-name').fill('Test Recruiter');p.locator('#r-email').fill('recruiter@example.com');p.locator('#r-message').fill('Internship test');p.locator('#recruiter-form button[type=submit]').click();self.assertTrue(p.locator('#draft-link').is_visible());self.assertIn('mailto:',p.locator('#draft-link').get_attribute('href'));self.assertIn('not sent',p.locator('#draft-status').inner_text())
 def test_no_js_and_motion(self):
  p=self.page(java_script_enabled=False);self.load(p);self.assertTrue(p.locator('#cert-image').is_visible());self.assertTrue(p.locator('#about').is_visible());q=self.page(reduced_motion='reduce');self.load(q);self.assertEqual(q.locator('html').get_attribute('data-motion'),'off')
 def test_evidence_images(self):
  p=self.page();self.load(p);self.assertEqual(p.locator('.repo-evidence-image').count(),3);self.assertTrue(p.locator('.repo-evidence-image').evaluate_all('(a)=>a.every(i=>i.complete&&i.naturalWidth>0)'))
if __name__=='__main__': unittest.main(verbosity=2)
