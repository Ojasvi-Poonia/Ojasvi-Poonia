import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

from oss_ledger import EMPTY, END, START, PullRequest, render, replace_block, to_pull_request  # noqa: E402


def pr(
    repo: str = "go-chi/chi",
    number: int = 1,
    state: str = "open",
    date: str = "2026-11-01",
    stars: int = 23192,
    title: str = "feat: x",
) -> PullRequest:
    return PullRequest(repo, number, title, f"https://github.com/{repo}/pull/{number}", state, date, stars)


def item(state: str = "open", merged_at: str | None = None, created_at: str = "2026-11-01T10:00:00Z") -> dict:
    return {
        "repository_url": "https://api.github.com/repos/go-chi/chi",
        "number": 1034,
        "title": "feat: add PrintRoutes()",
        "html_url": "https://github.com/go-chi/chi/pull/1034",
        "state": state,
        "created_at": created_at,
        "pull_request": {"merged_at": merged_at},
    }


class ToPullRequest(unittest.TestCase):
    def test_merged_uses_merge_date(self):
        result = to_pull_request(item(state="closed", merged_at="2026-12-02T08:00:00Z"), 23192)
        self.assertEqual((result.state, result.date, result.repo), ("merged", "2026-12-02", "go-chi/chi"))

    def test_open_uses_creation_date(self):
        result = to_pull_request(item(), 23192)
        self.assertEqual((result.state, result.date), ("open", "2026-11-01"))

    def test_closed_without_merge_is_dropped(self):
        self.assertIsNone(to_pull_request(item(state="closed"), 23192))


class Render(unittest.TestCase):
    def test_drops_repos_below_star_bar(self):
        self.assertEqual(render([pr(stars=3)]), EMPTY)

    def test_merged_before_open_and_newest_first(self):
        lines = render([
            pr(number=1, state="open", date="2026-12-01"),
            pr(number=2, state="merged", date="2026-11-01"),
            pr(number=3, state="merged", date="2026-11-20"),
        ]).splitlines()
        self.assertEqual([line.split("#")[1].split("]")[0] for line in lines], ["3", "2", "1"])

    def test_escapes_markdown_in_titles(self):
        self.assertIn("fix \\[x\\] &lt;br>", render([pr(title="fix [x] <br>")]))

    def test_formats_star_counts(self):
        self.assertIn("23.2k★", render([pr()]))
        self.assertIn("150★", render([pr(stars=150)]))


class ReplaceBlock(unittest.TestCase):
    def test_replaces_only_between_markers(self):
        text = f"top\n{START}\nold\n{END}\nbottom\n"
        self.assertEqual(replace_block(text, "new"), f"top\n{START}\nnew\n{END}\nbottom\n")

    def test_missing_markers_raise(self):
        with self.assertRaises(ValueError):
            replace_block("no markers here", "new")


if __name__ == "__main__":
    unittest.main()
