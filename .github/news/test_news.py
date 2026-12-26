import unittest
from unittest.mock import patch

import news


class NewsTests(unittest.TestCase):
    def test_collection_additions_and_edits(self):
        for folder in news.COLLECTIONS:
            path = f"{folder}/event.txt"
            doc = news.metadata("---\ntitle: My talk\ndate: 2026-07-12\n---\n")
            added = list(news.document(path, {}, doc, "2026-09-10"))
            self.assertEqual(added[0][0], "2026-07-12")
            for old, new in [(doc, dict(doc, title="Updated")), ({}, dict(doc, published=False)),
                             ({}, dict(doc, news=False))]:
                self.assertEqual(list(news.document(path, old, new, "2026-09-10")), [])

    def test_paper_status(self):
        paper = dict(title="New paper", date="2025-01-01", category="working_papers")
        updated = dict(paper, review_status="R&R at *Journal*")
        event, = news.document("_publications/a.md", paper, updated, "2026-11-02")
        self.assertEqual(event[0], "2026-11-02")
        self.assertIn("R&R at Journal", event[1]["after"])
        self.assertEqual(list(news.document("_publications/a.md", updated, updated, "2026-12-12")), [])

    def test_professional_updates(self):
        self.assertEqual(list(news.cv_items("Certifications\n====\n* **October 2026**: DP-600")),
                         [("2026-10-01", "Certifications", "DP-600")])
        self.assertEqual(news.milestone("News: Opened our Munich office"), "Opened our Munich office")
        self.assertTrue(news.milestone("Launched a new cloud analytics service"))
        self.assertTrue(news.milestone("Earned a Microsoft certification"))
        self.assertEqual(news.milestone("Launch analytics service"), "Launched analytics service")
        for message in ["Release v1.2.1", "Publish docs", "Released v1.3.0"]:
            self.assertIsNone(news.milestone(message))
        for message in ["fix: deployment", "Update README", "Test launch", "Launched internal dashboard",
                        "News: hello@example.org", "Released <script>", "Merge branch main"]:
            self.assertIsNone(news.milestone(message))

    def test_public_releases_and_commits(self):
        repo = dict(owner={"login": news.OWNER}, visibility="public", private=False, disabled=False,
                    fork=False, archived=False, full_name=news.OWNER + "/product", name="product",
                    pushed_at=news.SINCE, size=1)
        ignored = [dict(repo, **{key: True}) for key in ("private", "fork", "disabled", "archived")]
        releases = [dict(tag_name=tag, prerelease=pre, published_at=news.SINCE, draft=draft)
                    for tag, pre, draft in [("v1.0", True, False), ("v1.0.1", False, False),
                                            ("v1.4", False, True), ("v2.0.0", False, False)]]
        commit = dict(author={"login": news.OWNER}, parents=[{}], sha="123",
                      commit={"message": "I won an award\nprivate body", "committer": {"date": news.SINCE}})
        with patch.object(news, "pages", side_effect=[ignored + [repo], releases,
                                                    [dict(commit, author=None), commit]]):
            results = list(news.public_projects())
        self.assertEqual([item["title"] for _, item in results], ["product v2.0.0", "I won an award"])

    def test_grouping(self):
        event = news.entry("2026-10-01", "New project", "Analytics", "/portfolio/")
        events = [event, event, ("2026-12-01", event[1]), ("2099-01-01", event[1])]
        groups = news.grouped(events)
        self.assertEqual([g["month"] for g in groups], ["2026-12", "2026-10"])
        self.assertEqual(len(groups[1]["items"]), 1)


if __name__ == "__main__":
    unittest.main()
