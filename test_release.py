"""Real loopback HTTP checks with production-configured headers; no browser required."""
import hashlib, json, pathlib, threading, unittest
from urllib.request import urlopen
from urllib.error import HTTPError
from http.server import ThreadingHTTPServer
from serve import Handler
from build import build
ROOT = pathlib.Path(__file__).resolve().parent
class ReleaseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        build()
        cls.server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.url = f'http://127.0.0.1:{cls.server.server_port}'
    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown(); cls.server.server_close(); cls.thread.join()
    def test_real_headers(self):
        with urlopen(self.url) as response:
            self.assertEqual(response.status, 200)
            for header in json.loads((ROOT/'vercel.json').read_text())['headers'][0]['headers']:
                self.assertEqual(response.headers[header['key']], header['value'])
            self.assertEqual(response.headers.get_content_type(), 'text/html')
    def test_assets_and_mime(self):
        for asset in (ROOT/'dist/assets').iterdir():
            with self.subTest(asset=asset.name), urlopen(self.url+'/assets/'+asset.name) as response:
                self.assertEqual(response.status, 200)
                self.assertEqual(hashlib.sha256(response.read()).digest(), hashlib.sha256(asset.read_bytes()).digest())
                if asset.suffix == '.js': self.assertIn(response.headers.get_content_type(), ('text/javascript','application/javascript'))
    def test_crawl_files(self):
        for path in ('robots.txt','sitemap.xml'):
            with urlopen(self.url+'/'+path) as response: self.assertEqual(response.status, 200)
    def test_missing_resource(self):
        with self.assertRaises(HTTPError) as error: urlopen(self.url+'/missing-v4-resource')
        self.assertEqual(error.exception.code, 404)
    def test_private_source_not_published(self):
        for path in ('vercel.json','test_browser.py','docs/V4_REPORT.md','.git/config'):
            with self.subTest(path=path), self.assertRaises(HTTPError) as error: urlopen(self.url+'/'+path)
            self.assertEqual(error.exception.code, 404)
if __name__ == '__main__': unittest.main(verbosity=2)
