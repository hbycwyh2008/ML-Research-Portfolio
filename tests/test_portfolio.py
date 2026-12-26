import json
import sys
import unittest
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/"src"))
import build_site

class Inspect(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids=set()
        self.links=[]
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        for attr in ("href", "src"):
            if attr in a:
                self.links.append(a[attr])

class TestPortfolio(unittest.TestCase):
    def test_generated_consistency(self):
        before=(ROOT/"docs/index.html").read_text()
        self.assertEqual(before, build_site.build())
    def test_links_and_assets(self):
        p=Inspect()
        p.feed((ROOT/"docs/index.html").read_text())
        for link in p.links:
            u=urlsplit(link)
            if u.scheme:
                self.assertEqual(u.scheme,"https")
            elif u.fragment and not u.path:
                self.assertIn(u.fragment,p.ids)
            elif u.path:
                self.assertTrue((ROOT/"docs"/u.path).exists(),link)
    def test_project_schema(self):
        projects=json.loads((ROOT/"data/projects.json").read_text())
        self.assertEqual(len({p["slug"] for p in projects}),len(projects))
        for p in projects:
            for field in ("title","category","finding","report_url","repository_url","milestones"):
                self.assertTrue(p[field])
            self.assertEqual([m["label"] for m in p["milestones"]],["Proposal","Midterm","Final report","Reproduce"])
    def test_multi_project_rendering(self):
        p=json.loads((ROOT/"data/projects.json").read_text())[0]
        other=dict(p,slug="second-study",title="Another study")
        s=build_site.project(p)+build_site.project(other)
        self.assertIn('id="bike-sharing"',s)
        self.assertIn('id="second-study"',s)
        self.assertIn("Another study",s)

if __name__=="__main__":
    unittest.main()
