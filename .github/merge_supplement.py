#!/usr/bin/env python3
"""Append each day's supplement stories to that day's AI page. Safe to run again at any time.

The daily digest and the supplement are published separately, so this runs after either one changes.
Stories already in the digest (any section) or in the past week are left out. Standard library only.
"""

from __future__ import annotations

import datetime as dt
import html
import re
import sys
from pathlib import Path

DATE_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})-supplement\.html$")
STORY_RE = re.compile(r'<article class="story">.*?</article>', re.S)
LINK_RE = re.compile(r'<h3><a href="([^"]+)"')
BLOCK_RE = re.compile(r"\n?<!-- supplement:start -->.*?<!-- supplement:end -->", re.S)
PAGE_END_RE = re.compile(r"\s*</div>\s*</body>\s*</html>\s*\Z")
ARXIV_RE = re.compile(r"^https?://(?:www\.)?arxiv\.org/(?:abs|html|pdf)/(\d{4}\.\d{4,5})")
LOOKBACK_DAYS = 7


def story_key(url: str) -> str:
    """The same story under slightly different URLs gives the same key."""
    url = html.unescape(url)
    if match := ARXIV_RE.match(url):
        return f"arxiv:{match[1]}"
    url = re.sub(r"[?&]utm_[^&#]*", "", url.split("#", 1)[0])
    return re.sub(r"^https?://(?:www\.)?", "", url).rstrip("/")


def stories(page: str) -> list[tuple[str, str]]:
    """[(key, article html)] of every linked story outside a merged block."""
    found = ((LINK_RE.search(article), article) for article in STORY_RE.findall(BLOCK_RE.sub("", page)))
    return [(story_key(link[1]), article) for link, article in found if link]


def merge(page: str, articles: list[str]) -> str:
    """The page with its supplement block replaced by these articles (none: block removed)."""
    clean = BLOCK_RE.sub("", page)
    if not articles:
        return clean
    end = PAGE_END_RE.search(clean)
    if not end:
        raise ValueError("page does not end with </div></body></html>")
    block = "\n".join(["<!-- supplement:start -->", f"<h1>➕ 補充來源（{len(articles)} 則）</h1>", *articles,
                       "<!-- supplement:end -->"])
    return f"{clean[:end.start()]}\n{block}{clean[end.start():]}"


def keys_between(root: Path, first: dt.date, last: dt.date, pattern: str) -> set[str]:
    """Story keys of the pages dated first..last."""
    days = (first + dt.timedelta(days=n) for n in range((last - first).days + 1))
    return {key for day in days for path in root.glob(f"{day}-{pattern}.html")
            for key, _ in stories(path.read_text(encoding="utf-8"))}


def merge_all(root: Path) -> list[str]:
    """Update the AI pages in root; returns the names of the changed ones."""
    changed = []
    for supplement in sorted(root.glob("*-supplement.html")):
        name = DATE_RE.match(supplement.name)
        page_path = root / f"{name[1]}-ai-news-ai.html" if name else None
        if not page_path or not page_path.exists():
            continue  # the digest is not out yet; publishing it runs this again
        day, week_ago = dt.date.fromisoformat(name[1]), dt.date.fromisoformat(name[1]) - dt.timedelta(days=LOOKBACK_DAYS)
        seen = keys_between(root, week_ago, day, "ai-news*") | keys_between(root, week_ago, day - dt.timedelta(days=1), "supplement")
        fresh = {key: article for key, article in stories(supplement.read_text(encoding="utf-8")) if key not in seen}
        page = page_path.read_text(encoding="utf-8")
        merged = merge(page, list(fresh.values()))
        if merged != page:
            page_path.write_text(merged, encoding="utf-8")
            changed.append(page_path.name)
    return changed


if __name__ == "__main__":
    for changed_name in merge_all(Path(sys.argv[1] if len(sys.argv) > 1 else ".")):
        print(changed_name)
