"""Dependency-free release-contract checks; these do not replace browser QA."""
import base64
from collections import Counter
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import struct
import unittest
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET
import zlib

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = 'https://utkarsh-portfolio-topaz-ten.vercel.app'


class Markup(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.elements = []
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        self.elements.append((tag, dict(attrs)))


class StaticReleaseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = (ROOT / 'index.html').read_text()
        cls.elements = Markup(cls.source).elements
        cls.headers = {
            item['key']: item['value']
            for item in json.loads((ROOT / 'vercel.json').read_text())['headers'][0]['headers']
        }

    def test_unique_ids_and_resolved_local_anchors(self):
        ids = [attrs['id'] for _, attrs in self.elements if 'id' in attrs]
        self.assertEqual([key for key, n in Counter(ids).items() if n > 1], [])
        for _, attrs in self.elements:
            href = attrs.get('href', '')
            if href.startswith('#'):
                self.assertIn(unquote(href[1:]), ids, href)
            for name in ('aria-controls', 'aria-labelledby', 'aria-describedby', 'for'):
                for target in attrs.get(name, '').split():
                    self.assertIn(target, ids, (name, target))

    def test_local_resources_exist_and_stay_within_public_root(self):
        checked = 0
        for _, attrs in self.elements:
            for key in ('src', 'href'):
                value = attrs.get(key, '')
                parsed = urlsplit(value)
                if not value or value.startswith('#') or parsed.scheme or parsed.netloc:
                    continue
                target = (ROOT / unquote(parsed.path).lstrip('/')).resolve()
                self.assertTrue(target.is_relative_to(ROOT), value)
                self.assertTrue(target.is_file(), value)
                checked += 1
        self.assertGreater(checked, 8)

    def test_metadata_and_structured_data_consistency(self):
        metadata = {a.get('property', a.get('name')): a.get('content')
                    for t, a in self.elements if t == 'meta'}
        canonical = [a['href'] for t, a in self.elements
                     if t == 'link' and a.get('rel') == 'canonical']
        self.assertEqual(canonical, [ORIGIN + '/'])
        self.assertEqual(metadata['og:url'], canonical[0])
        self.assertTrue(metadata['description'])
        self.assertEqual(metadata['twitter:card'], 'summary_large_image')
        self.assertEqual(metadata['og:image'], metadata['twitter:image'])
        self.assertTrue((ROOT / urlsplit(metadata['og:image']).path.lstrip('/')).is_file())
        self.assertEqual(sum(t == 'h1' for t, _ in self.elements), 1)
        blocks = re.findall(r'<script\b[^>]*type="application/ld\+json"[^>]*>(.*?)</script>',
                            self.source, re.S)
        self.assertEqual(len(blocks), 1)
        data = json.loads(blocks[0])
        self.assertEqual(data['@type'], 'ProfilePage')
        self.assertEqual(data['url'], canonical[0])
        self.assertEqual(data['mainEntity']['@type'], 'Person')
        self.assertEqual(data['mainEntity']['name'], 'Utkarsh Bhosale')
        self.assertIn('https://github.com/codewithutkarsh12', data['mainEntity']['sameAs'])

    def test_inline_script_hashes_match_csp(self):
        csp = self.headers['Content-Security-Policy']
        for opening, body in re.findall(r'(<script\b[^>]*>)(.*?)</script>', self.source, re.S):
            if 'src=' in opening:
                continue
            digest = base64.b64encode(hashlib.sha256(body.encode()).digest()).decode()
            self.assertIn("'sha256-" + digest + "'", csp)
            self.assertIn('application/ld+json', opening)
        for directive in ("default-src 'none'", "connect-src 'none'",
                          "form-action 'none'", "frame-ancestors 'none'", "object-src 'none'"):
            self.assertIn(directive, csp)
        self.assertNotIn('unsafe-inline', csp)
        self.assertNotIn('unsafe-eval', csp)
        self.assertEqual(self.headers['X-Content-Type-Options'], 'nosniff')

    def test_no_inline_handlers_or_script_urls(self):
        for tag, attrs in self.elements:
            self.assertFalse(any(name.startswith('on') for name in attrs), (tag, attrs))
            self.assertNotIn('style', attrs, tag)
            for name in ('href', 'src', 'action'):
                self.assertFalse(attrs.get(name, '').strip().lower().startswith('javascript:'))
        self.assertNotIn('<style', self.source.lower())

    def test_external_blank_links_are_isolated(self):
        for tag, attrs in self.elements:
            if tag == 'a' and attrs.get('target') == '_blank':
                self.assertTrue({'noopener', 'noreferrer'} <= set(attrs.get('rel', '').split()))
                self.assertEqual(urlsplit(attrs['href']).scheme, 'https')

    def test_build_allowlist_and_exact_asset_copies(self):
        dist = ROOT / 'dist'
        self.assertTrue(dist.is_dir(), 'Run python3 build.py before release-contract tests')
        expected = {'index.html', 'robots.txt', 'sitemap.xml'}
        expected.update(str(p.relative_to(ROOT)) for p in (ROOT / 'assets').rglob('*') if p.is_file())
        actual = {str(p.relative_to(dist)) for p in dist.rglob('*') if p.is_file()}
        self.assertEqual(actual, expected)
        for name in expected:
            self.assertEqual((dist / name).read_bytes(), (ROOT / name).read_bytes(), name)
        for p in (ROOT / 'assets').rglob('*'):
            self.assertFalse(p.is_symlink(), str(p))
            if p.is_file():
                if p.name in {'OFL-Syne.txt','OFL-DMSans.txt','Syne.woff','DM-Regular.woff','DM-Bold.woff'}:
                    continue
                self.assertIn(p.suffix.lower(), {'.css', '.js', '.png', '.jpg', '.jpeg', '.svg', '.pdf', '.webp'})

    def test_sitemap_and_robots_share_canonical(self):
        tree = ET.parse(ROOT / 'sitemap.xml')
        urls = [el.text for el in tree.findall('.//{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
        self.assertEqual(urls, [ORIGIN + '/'])
        robots = (ROOT / 'robots.txt').read_text()
        self.assertIn('Sitemap: ' + ORIGIN + '/sitemap.xml', robots)
        self.assertNotIn('Disallow: /', robots)

    def test_png_chunks_crc_and_compressed_data(self):
        images = list((ROOT / 'assets').glob('*.png'))
        self.assertTrue(images)
        for image in images:
            with self.subTest(image=image.name):
                data = image.read_bytes()
                self.assertEqual(data[:8], b'\x89PNG\r\n\x1a\n')
                offset, compressed, ended = 8, bytearray(), False
                while offset < len(data):
                    length = struct.unpack('>I', data[offset:offset+4])[0]
                    kind = data[offset+4:offset+8]
                    payload = data[offset+8:offset+8+length]
                    crc = struct.unpack('>I', data[offset+8+length:offset+12+length])[0]
                    self.assertEqual(zlib.crc32(kind + payload) & 0xffffffff, crc)
                    if kind == b'IHDR':
                        width, height = struct.unpack('>II', payload[:8])
                        self.assertGreater(width, 0)
                        self.assertGreater(height, 0)
                        if image.name == 'social-preview.png':
                            self.assertEqual((width, height), (1200, 630))
                    if kind == b'IDAT':
                        compressed.extend(payload)
                    offset += 12 + length
                    if kind == b'IEND':
                        ended = True
                        break
                self.assertTrue(ended)
                self.assertEqual(offset, len(data))
                self.assertTrue(zlib.decompress(compressed))

    def test_image_references_and_pdf_container_integrity(self):
        for tag, attrs in self.elements:
            if tag == 'img':
                self.assertTrue(attrs.get('alt'))
                self.assertGreater(int(attrs['width']), 0)
                self.assertGreater(int(attrs['height']), 0)
                data = (ROOT / attrs['src']).read_bytes()
                if attrs['src'].endswith(('.jpg', '.jpeg')):
                    self.assertTrue(data.startswith(b'\xff\xd8\xff'))
                    self.assertTrue(data.endswith(b'\xff\xd9'))
        downloads = [a['href'] for t, a in self.elements if t == 'a' and 'download' in a]
        self.assertTrue(downloads)
        self.assertEqual(set(downloads), {'assets/resume.pdf'})
        pdf = (ROOT / downloads[0]).read_bytes()
        self.assertTrue(pdf.startswith(b'%PDF-'))
        self.assertTrue(pdf.rstrip().endswith(b'%%EOF'))
        xref = re.search(rb'startxref\s+(\d+)\s+%%EOF', pdf)
        self.assertIsNotNone(xref)
        self.assertEqual(pdf[int(xref[1]):][:4], b'xref')
        self.assertIn(b'/Type /Page', pdf)

    def test_contribution_statuses_remain_caveated(self):
        section = re.search(r'<section\b[^>]*id="open-source"[^>]*>(.*?)</section>', self.source, re.S)
        self.assertIsNotNone(section)
        articles = re.findall(r'<article\b[^>]*>(.*?)</article>', section[1], re.S)
        expectations = {
            '/pyrite/pull/1970': ('unmerged', 'rebase'),
            '/Musical-Match-Saga/issues/361': ('assigned', 'submission pending'),
            '/ticket-to-pull-request/issues/3': ('assignee list is empty', 'submission pending'),
        }
        for evidence, caveats in expectations.items():
            matching = [a for a in articles if evidence in a]
            self.assertEqual(len(matching), 1, evidence)
            for phrase in caveats:
                self.assertIn(phrase, matching[0].lower())
        self.assertIn('not a merged contribution', section[1])
        self.assertIn('issuer verification pending', self.source)


if __name__ == '__main__':
    unittest.main(verbosity=2)
