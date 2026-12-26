# Homepage news

The [news workflow](../workflows/news.yml) checks the website on pushes to `master` and runs at 05:27 UTC daily. The daily scan covers the other public projects too. You can also use **Actions → Refresh homepage news → Run workflow**.

The homepage shows the eight latest months with news. The existing hand-written items in `_data/news.yml` stay in place. The workflow rebuilds `_data/github_news.json` from public sources and only commits when that file changes. A Pages build publishes the result. Corrections belong in the source files.

## What appears

- New public entries in `_publications`, `_talks`, `_teaching` and `_portfolio` use the title, venue and date in the front matter. Changes to a paper’s review status and moves from working paper to journal article also qualify. To exclude an entry, set `news: false` in its front matter. Future dates wait until the event.
- In `_pages/cv.md`, use a dated bullet such as `* **October 2026**: Example qualification` under Certifications, Awards, Research Visits or Work experience.
- For other public repositories owned by yuanye126, stable numeric major and minor releases such as `v2.0.0` and `v2.1` qualify. The scan skips forks, archived and private projects, drafts, prereleases and patch releases.
- Owner-authored default-branch commit subjects such as `Launch a new analytics service` and `Earned a Microsoft certification` also qualify. To flag a milestone the rules might miss, start its subject with `News: ` and write a short public sentence. Use only one announcement per milestone. Commit bodies are never used as news text. The linked commit itself is public, so keep confidential details out of the repository.

This is a rule-based feed. The baseline in `news.py` separates older curated entries from the automatic updates. To test locally, use a full checkout, Python 3 with PyYAML and an authenticated GitHub CLI. Run `python .github/news/test_news.py` for offline tests or `python .github/news/news.py` to regenerate the JSON locally.
