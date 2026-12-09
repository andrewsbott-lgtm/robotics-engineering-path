"""Tests for the robotics-path index in README.md."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from check_index import check_text  # noqa: E402


class IndexTests(unittest.TestCase):
    def setUp(self) -> None:
        self.readme = (ROOT / "README.md").read_text(encoding="utf-8")

    def test_readme_index_is_consistent(self) -> None:
        self.assertEqual(check_text(self.readme), [])

    def test_bottom_list_drift_is_reported(self) -> None:
        drifted = self.readme.replace(
            "20. https://github.com/huggingface/lerobot",
            "20. https://github.com/huggingface/not-a-real-repo",
            1,
        )
        errors = check_text(drifted)
        self.assertTrue(errors)
        self.assertTrue(any("All 20 links" in error for error in errors))

    def test_course_link_must_point_at_the_article(self) -> None:
        swapped = self.readme.replace(
            "https://movez.substack.com/p/how-to-become-a-robotics-engineer",
            "https://x.com/0xMovez/status/2129225587289890865",
        )
        errors = check_text(swapped)
        self.assertTrue(any("6-month course" in error for error in errors))

    def test_missing_so101_note_is_reported(self) -> None:
        stripped = self.readme.replace("SO-101", "SO-100-only")
        errors = check_text(stripped)
        self.assertTrue(any("SO-101" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
