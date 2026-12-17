"""Tests for scripts/update_oss_activity.py."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path
from unittest import mock

from scripts import update_oss_activity as mod


class UpdateOssActivityTest(unittest.TestCase):
    def test_search_paginates_past_first_hundred(self) -> None:
        page1 = [{"number": i} for i in range(100)]
        page2 = [{"number": i} for i in range(100, 147)]
        with mock.patch.object(
            mod,
            "_fetch_json",
            side_effect=[
                {"total_count": 147, "items": page1},
                {"total_count": 147, "items": page2},
            ],
        ) as fake_fetch:
            got = mod._search_all_pages("author:brixtonpham is:pr is:merged", token=None)
        self.assertEqual(len(got), 147)
        self.assertEqual(fake_fetch.call_count, 2)

    def test_render_oss_block_ranks_by_stars_and_uses_merged_links(self) -> None:
        prs = [
            {
                "repo": f"org/repo-{i}",
                "number": i,
                "title": f"fix {i}",
                "url": f"https://github.com/org/repo-{i}/pull/{i}",
                "merged": True,
                "updated_at": f"2026-12-{10 + i:02d}T00:00:00Z",
            }
            for i in range(1, 9)
        ]
        stars = {f"org/repo-{i}": i * 1000 for i in range(1, 9)}
        html = mod.render_oss_block(prs, username="brixtonpham", repo_stars=stars)
        self.assertIn("repo-8", html)
        self.assertIn("is:merged", html)
        self.assertIn(">2 more</a>", html)
        self.assertLess(html.index("repo-8"), html.index("repo-7"))

    def test_update_readme_uses_safe_two_space_indent(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            readme = Path(tmp) / "README.md"
            readme.write_text(
                "<p>\n  <!-- OSS-WORK:START -->\n  old\n  <!-- OSS-WORK:END -->\n</p>\n",
                encoding="utf-8",
            )
            changed = mod.update_readme(readme, "new block")
            self.assertTrue(changed)
            text = readme.read_text(encoding="utf-8")
            self.assertIn("<!-- OSS-WORK:START -->\n  new block\n  <!-- OSS-WORK:END -->", text)
            self.assertNotIn("\n    new block", text)


if __name__ == "__main__":
    unittest.main()
