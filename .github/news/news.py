"""Build the homepage's public milestone list from the site and GitHub."""
import json
import re
import subprocess
from collections import defaultdict
from datetime import date, datetime, timezone
from pathlib import Path
from urllib.parse import quote

import yaml

OWNER = "yuanye126"
SITE = f"{OWNER}/{OWNER}.github.io"
# Earlier work is already summarized in _data/news.yml.
BASE = "f6597a6506bf5d5efc6db794eb1e9becacea0896"
SINCE = "2026-12-26T22:21:40Z"
TODAY = datetime.now(timezone.utc).date()
COLLECTIONS = {
    "_talks": ("Event", "/talks/"),
    "_teaching": ("Teaching", "/teaching/"),
    "_portfolio": ("New project", "/portfolio/"),
    "_publications": ("New paper", "/publications/"),
}


def run(*args):
    return subprocess.check_output(args, encoding="utf-8")


def pages(path):
    separator = "&" if "?" in path else "?"
    result = run("gh", "api", "--paginate", "--slurp", path + separator + "per_page=100")
    for page in json.loads(result):
        yield from page


def plain(value):
    text = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", str(value))
    return " ".join(text.replace("*", "").split())


def entry(day, before, title, url, after="."):
    return (str(day)[:10], dict(before=before, title=plain(title), url=url, after=after))


def metadata(text):
    parts = re.split(r"^---[ \t]*$", text, maxsplit=2, flags=re.MULTILINE)
    if len(parts) != 3 or parts[0].strip():
        return {}
    return yaml.safe_load(parts[1]) or {}


def document(path, old, new, changed):
    folder = path.split("/")[0]
    if not new.get("title") or new.get("published") is False or new.get("news") is False:
        return
    label, url = COLLECTIONS[folder]
    title = new["title"]
    venue = plain(new.get("venue", ""))
    suffix = f" at {venue}." if venue else "."
    day = new.get("date") or changed
    if folder == "_publications":
        suffix = " on SSRN." if venue == "SSRN" else f" in {venue}." if venue else "."
        if new.get("category") == "working_papers":
            label = "New working paper"
        if new.get("review_status") and new.get("review_status") != old.get("review_status"):
            yield entry(changed, "", title, url, " — " + plain(new["review_status"]).rstrip(".") + ".")
            return
        if old.get("category") == "working_papers" and new.get("category") == "manuscripts":
            label = "Journal article"
        elif old:
            return
    elif old:
        return
    yield entry(day, label + " ·", title, url, suffix)


def cv_items(text):
    """Recognize dated entries using the existing CV's section and bullet style."""
    section = ""
    for line in text.splitlines():
        if line and not line.startswith(("*", " ", "=", "<", "{")):
            section = line.strip()
        if section not in ("Research Visits", "Certifications", "Certification", "Awards", "Work experience"):
            continue
        if not line.startswith("* "):
            continue
        match = re.fullmatch(r"([A-Za-z]+ \d{4}|\d{4}-\d{2}):\s+(.+)", plain(line[2:]))
        if match:
            for fmt in ("%B %Y", "%b %Y", "%Y-%m"):
                try:
                    day = datetime.strptime(match[1], fmt).date().isoformat()
                except ValueError:
                    continue
                yield day, section, match[2]
                break


def website():
    paths = run("git", "diff", "-z", "--name-only", "--diff-filter=AM", BASE, "HEAD",
                "--", *COLLECTIONS, "_pages/cv.md")
    original = set(run("git", "ls-tree", "-r", "--name-only", "-z", BASE).split("\0"))
    for path in filter(None, paths.split("\0")):
        text = run("git", "show", f"HEAD:{path}")
        prior = run("git", "show", f"{BASE}:{path}") if path in original else ""
        if path == "_pages/cv.md":
            for day, section, title in sorted(set(cv_items(text)) - set(cv_items(prior))):
                yield entry(day, section + " ·", title.rstrip("."), "/cv/")
        else:
            new = metadata(text)
            # Editing a typo later must not move an announcement to a new month.
            origin = "-G^review_status:" if new.get("review_status") else "--diff-filter=A"
            changed = run("git", "log", "-1", "--format=%cs", origin, "--", path).strip()
            yield from document(path, metadata(prior), new, changed)


def milestone(subject):
    """Only opt-in news or clear outcome statements, never a generic commit log."""
    subject = subject.strip()
    blocked = (r"https?://|[@<>{}\\]|\b(?:private|confidential|internal|test|draft|wip|"
               r"staging|demo|beta|password|token|secret|api.key|rollback|revert|hotfix|patch)\b")
    if not 8 <= len(subject) <= 165 or re.search(blocked, subject, re.I):
        return
    explicit = re.fullmatch(r"(?:news|milestone|business):\s+(.+)", subject, re.I)
    if explicit:
        return explicit[1]
    if re.search(r"\b(?:v?\d+\.\d+\.[1-9]\d*|readme|docs?|changelog|dependencies|ci|typo|fixes?)\b",
                 subject, re.I) or re.fullmatch(r"released? (?:version )?v?[\d.]+", subject, re.I):
        return
    update = re.fullmatch(r"(launch|announce|publish|release|ship) (.+)", subject, re.I)
    if update:
        verb = {"launch": "Launched", "announce": "Announced", "publish": "Published",
                "release": "Released", "ship": "Shipped"}[update[1].lower()]
        return f"{verb} {update[2]}"
    result = re.fullmatch(
        r"(?:I |We )?(?:launched|shipped|earned|achieved|certified|won|founded|"
        r"joined|partnered with|announced|released|passed|published|signed a partnership with) .+",
        subject, re.I
    )
    if result:
        return subject[0].upper() + subject[1:]


def public_projects():
    for repo in pages(f"users/{OWNER}/repos?type=owner"):
        if (repo["owner"]["login"] != OWNER or repo["visibility"] != "public"
                or repo["private"] or repo["fork"] or repo["archived"] or repo["disabled"]):
            continue
        name = repo["full_name"]
        url = f"https://github.com/{name}"
        if name != SITE:
            for release in pages(f"repos/{name}/releases"):
                tag = release["tag_name"]
                published = release["published_at"]
                if (release["draft"] or release["prerelease"] or not published or published < SINCE
                        or not re.fullmatch(r"v?\d+(?:\.\d+)?(?:\.0)?", tag, re.I)):
                    continue
                yield entry(published, "Released", f"{repo['name']} {tag}",
                            f"{url}/releases/tag/{quote(tag, safe='')}")
        if (repo.get("pushed_at") or "") < SINCE or not repo["size"]:
            continue
        for commit in pages(f"repos/{name}/commits?author={OWNER}&since={SINCE}"):
            if (commit.get("author") or {}).get("login") != OWNER or len(commit["parents"]) > 1:
                continue
            subject = commit["commit"]["message"].split("\n", 1)[0]
            text = milestone(subject)
            if text:
                yield entry(commit["commit"]["committer"]["date"], "", text,
                            f"{url}/commit/{commit['sha']}", "" if text.endswith((".", "!", "?")) else ".")


def grouped(events):
    months, seen = defaultdict(list), set()
    for day, item in sorted(events, key=lambda pair: pair[0], reverse=True):
        key = (day[:7], item["title"].casefold().rstrip("."), item["after"])
        try:
            when = date.fromisoformat(day)
        except ValueError:
            continue
        if key in seen or not item["title"] or when > TODAY:
            continue
        months[day[:7]].append(item)
        seen.add(key)
    return [{"month": month, "items": items} for month, items in months.items()]


if __name__ == "__main__":
    news = grouped([*website(), *public_projects()])
    Path("_data/github_news.json").write_text(
        json.dumps(news, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"Found {sum(len(group['items']) for group in news)} public milestones.")
