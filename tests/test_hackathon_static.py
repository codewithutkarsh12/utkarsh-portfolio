"""Contract for the hackathon showcase and honest screenshot provenance."""
from pathlib import Path
import unittest,re
ROOT=Path(__file__).resolve().parents[1]
class HackathonStatic(unittest.TestCase):
    def setUp(self):
        self.html=(ROOT/'index.html').read_text()
        self.section=re.search(r'<section[^>]*id="more-work"[^>]*>(.*?)</section>',self.html,re.S).group(1)
    def test_existing_projects_not_duplicated(self):
        for name in ('CampusPilot AI','CampusFlow'):
            self.assertEqual(self.section.count('<h3>'+name+'</h3>'),1)
        self.assertIn('Hackathon showcase',self.section)
    def test_demo_links_and_review_scope(self):
        for url in ('https://campuspilot-ai-ten.vercel.app/','https://campusflow-blush-nine.vercel.app/'):
            self.assertIn('href="'+url+'"',self.section)
        self.assertIn('Design review only',self.section)
        self.assertIn('not the deployed Next.js application',self.section)
    def test_screenshot_slots_are_honest(self):
        self.assertEqual(self.section.count('data-screenshot-slot='),2)
        self.assertIn('Screenshot files awaiting attachment',self.section)
        self.assertNotIn('<img',self.section)
