import hashlib, unittest
from urllib.request import urlopen
import test_release as release

class BadgeTests(unittest.TestCase):
    setUpClass = classmethod(release.ReleaseTests.setUpClass.__func__)
    tearDownClass = classmethod(release.ReleaseTests.tearDownClass.__func__)

    def test_document(self):
        with urlopen(self.url) as response:
            h = response.read().decode()
        self.assertEqual(h.count('id="claude-101"'), 1)
        self.assertEqual(h.count('src="assets/claude-101.webp"'), 1)
        self.assertEqual(h.count('href="#claude-101"'), 1)
        self.assertEqual(h.count('datetime="2026-12-19"'), 2)
        self.assertIn('href="https://academy.claude.com/verify/35354ff619192c2fd0d5963758ab25d2"', h)
        self.assertIn('id="cert-dialog"', h)

    def test_original(self):
        with urlopen(self.url+'/assets/claude-101.webp') as response:
            self.assertEqual(response.headers.get_content_type(), 'image/webp')
            self.assertEqual(hashlib.sha256(response.read()).hexdigest(),
                '354158d2ffe49fdf28bb46f403c90eb62ca63b1a89120e73d7a0c52e989647c5')
