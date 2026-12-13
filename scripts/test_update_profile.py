"""Tests for update_profile.py (no network). Run: python3 -m unittest discover -s scripts"""
import datetime as dt
import sys
import unittest
import xml.dom.minidom
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import update_profile as up  # noqa: E402


def repo(name, pushed, archived=False, langs=(), desc=None, lang=None):
    return {
        "name": name, "description": desc, "url": f"https://github.com/rjones18/{name}", "pushedAt": pushed,
        "isArchived": archived, "stargazerCount": 0,
        "primaryLanguage": {"name": lang, "color": "#000"} if lang else None,
        "languages": {"edges": [{"size": size, "node": {"name": n, "color": c}} for n, c, size in langs]},
    }


REPOS = [
    repo("AWS-VPC-TERRAFORM-MODULE", "2026-12-01T00:00:00Z", langs=[("HCL", "#844FBA", 6000)], lang="HCL"),
    repo("GCP-GKE-TERRAFORM-MODULE", "2026-11-01T00:00:00Z", langs=[("HCL", "#844FBA", 4000)]),
    repo("MALIK-AI", "2026-12-10T00:00:00Z", langs=[("Python", "#3572A5", 5000), ("HTML", "#e34c26", 90000)],
         desc="Personal AI assistant | JARVIS-inspired", lang="HTML"),
    repo("old-thing", "2021-01-01T00:00:00Z", archived=True, langs=[("Python", "#3572A5", 99999)]),
    repo("rjones18", "2026-12-12T00:00:00Z"),
    repo("Images", "2026-12-11T00:00:00Z"),
]
DATA = {"created": "2020-05-02T00:00:00Z", "contributions": 1234, "repos": REPOS}
TODAY = dt.date(2026, 12, 12)


class ProfileTest(unittest.TestCase):
    def test_active_excludes_archived_and_non_projects(self):
        self.assertEqual([r["name"] for r in up.active(REPOS)],
                         ["AWS-VPC-TERRAFORM-MODULE", "GCP-GKE-TERRAFORM-MODULE", "MALIK-AI"])

    def test_top_languages_skip_markup_and_archived(self):
        langs = up.top_languages(REPOS)
        self.assertEqual([l["name"] for l in langs], ["HCL", "Python"])  # HTML skipped, archived Python ignored
        self.assertEqual([l["pct"] for l in langs], [66.7, 33.3])

    def test_stats(self):
        self.assertEqual(up.stats(DATA, TODAY), {"contributions": 1234, "repos": 3, "modules": 2, "since": 2020, "years": 6,
                                                 "power": 1234 + 150 + 200 + 500 * up.CERTIFICATIONS})

    def test_over_9000_badge_only_when_earned(self):
        low = dict(up.stats(DATA, TODAY), power=8999)
        high = dict(up.stats(DATA, TODAY), power=9001)
        self.assertNotIn("OVER 9000", up.render_card(low, [], "dark", TODAY))
        self.assertIn("OVER 9000", up.render_card(high, [], "dark", TODAY))

    def test_recent_missions_order(self):
        self.assertEqual([r["name"] for r in up.recent_missions(REPOS, 2)], ["MALIK-AI", "AWS-VPC-TERRAFORM-MODULE"])

    def test_mission_table_escapes_pipes(self):
        table = up.render_missions(up.recent_missions(REPOS, 1))
        self.assertIn("Personal AI assistant \\| JARVIS-inspired", table)
        self.assertIn("Dec 10, 2026", table)

    def test_cards_are_valid_svg(self):
        for theme in up.CARD_THEMES:
            svg = up.render_card(up.stats(DATA, TODAY), up.top_languages(REPOS), theme, TODAY)
            xml.dom.minidom.parseString(svg)  # raises if malformed
            self.assertIn("1,234", svg)
            self.assertIn("refreshed daily", svg)
            self.assertNotIn("2026", svg.split("<desc")[0] + svg.split("</desc>")[1])  # no date: no daily churn

    def test_replace_block(self):
        text = "a\n<!-- X:START -->\nold\n<!-- X:END -->\nb"
        self.assertEqual(up.replace_block(text, "X", "new"), "a\n<!-- X:START -->\nnew\n<!-- X:END -->\nb")
        with self.assertRaises(SystemExit):
            up.replace_block("no markers", "X", "new")


if __name__ == "__main__":
    unittest.main()
