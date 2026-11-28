"""Rewrite the open-source ledger in README.md from the GitHub API.

Lists pull requests by USER to repositories they do not own. Only
repositories with at least MIN_STARS stars count, so team, hackathon and
coursework repos stay out. Merged PRs come first, then open ones; PRs
closed without merging are left out. Run daily by
.github/workflows/oss-ledger.yml, and by hand with:

    GH_TOKEN=$(gh auth token) python scripts/oss_ledger.py README.md
"""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.parse
import urllib.request
from dataclasses import dataclass

USER = "Ojasvi-Poonia"
MIN_STARS = 100
START = "<!-- oss-ledger:start -->"
END = "<!-- oss-ledger:end -->"
API = "https://api.github.com"
EMPTY = "- Nothing upstream yet that clears the 100-star bar."


@dataclass(frozen=True)
class PullRequest:
    repo: str
    number: int
    title: str
    url: str
    state: str  # "merged" or "open"
    date: str  # YYYY-MM-DD: merge date if merged, otherwise the date opened
    stars: int


def _get(path: str, token: str | None) -> dict:
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": f"{USER}-oss-ledger",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(API + path, headers=headers)
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def _search_items(token: str | None) -> list[dict]:
    query = urllib.parse.quote(f"is:pr author:{USER} -user:{USER}")
    items: list[dict] = []
    page = 1
    while True:
        data = _get(f"/search/issues?q={query}&per_page=100&page={page}", token)
        items = items + data["items"]
        if not data["items"] or len(items) >= data["total_count"]:
            return items
        page += 1


def to_pull_request(item: dict, stars: int) -> PullRequest | None:
    """Convert one search result; None for PRs closed without merging."""
    merged_at = item.get("pull_request", {}).get("merged_at")
    if merged_at:
        state, date = "merged", merged_at[:10]
    elif item["state"] == "open":
        state, date = "open", item["created_at"][:10]
    else:
        return None
    repo = item["repository_url"].removeprefix(f"{API}/repos/")
    return PullRequest(repo, item["number"], item["title"], item["html_url"], state, date, stars)


def fetch(token: str | None) -> list[PullRequest]:
    items = _search_items(token)
    repos = sorted({item["repository_url"].removeprefix(f"{API}/repos/") for item in items})
    stars = {repo: _get(f"/repos/{repo}", token)["stargazers_count"] for repo in repos}
    converted = (
        to_pull_request(item, stars[item["repository_url"].removeprefix(f"{API}/repos/")])
        for item in items
    )
    return [pr for pr in converted if pr is not None]


def _escape(text: str) -> str:
    return text.replace("\\", "\\\\").replace("[", "\\[").replace("]", "\\]").replace("<", "&lt;")


def _stars(count: int) -> str:
    return f"{count / 1000:.1f}k" if count >= 1000 else str(count)


def render(prs: list[PullRequest], min_stars: int = MIN_STARS) -> str:
    kept = [pr for pr in prs if pr.stars >= min_stars]
    merged = sorted((pr for pr in kept if pr.state == "merged"), key=lambda pr: pr.date, reverse=True)
    opened = sorted((pr for pr in kept if pr.state == "open"), key=lambda pr: pr.date, reverse=True)
    lines = [
        f"- **{pr.state}** {pr.date} · [{pr.repo}#{pr.number}]({pr.url}) "
        f"<sub>{_stars(pr.stars)}★</sub> · {_escape(pr.title)}"
        for pr in merged + opened
    ]
    return "\n".join(lines) if lines else EMPTY


def replace_block(text: str, block: str) -> str:
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    if not pattern.search(text):
        raise ValueError(f"markers {START} ... {END} not found")
    return pattern.sub(lambda _: f"{START}\n{block}\n{END}", text, count=1)


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: oss_ledger.py README.md", file=sys.stderr)
        return 2
    path = argv[1]
    try:
        block = render(fetch(os.environ.get("GH_TOKEN")))
        with open(path, encoding="utf-8") as handle:
            before = handle.read()
        after = replace_block(before, block)
    except Exception as error:  # leave the README untouched on any failure
        print(f"oss-ledger: {type(error).__name__}: {error}", file=sys.stderr)
        return 1
    if after == before:
        print("oss-ledger: unchanged")
        return 0
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(after)
    print("oss-ledger: updated")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
