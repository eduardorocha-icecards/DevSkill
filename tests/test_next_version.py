import tempfile
import unittest
from pathlib import Path

from scripts.next_version import next_version, read_major_version


class NextVersionTests(unittest.TestCase):
    def test_feature_increments_minor_and_resets_patch(self):
        self.assertEqual(next_version("feat/new-skill", ["v0.1.4"], 0), "v0.2.0")

    def test_fix_increments_patch(self):
        self.assertEqual(next_version("fix/skill-metadata", ["v0.1.4"], 0), "v0.1.5")

    def test_first_feature_and_fix_use_zero_release_base(self):
        self.assertEqual(next_version("feat/first", [], 0), "v0.1.0")
        self.assertEqual(next_version("fix/first", [], 0), "v0.0.1")

    def test_major_change_ignores_previous_major_tags(self):
        self.assertEqual(next_version("feat/new-major", ["v0.99.99"], 1), "v1.1.0")

    def test_versions_are_compared_numerically(self):
        self.assertEqual(
            next_version("fix/patch", ["v0.9.9", "v0.10.2"], 0),
            "v0.10.3",
        )

    def test_existing_tag_advances_from_latest_release(self):
        self.assertEqual(
            next_version("feat/retry", ["v0.1.0", "v0.2.0"], 0),
            "v0.3.0",
        )

    def test_invalid_tags_are_ignored(self):
        self.assertEqual(
            next_version("fix/patch", ["v0.2", "v0.3.0-rc.1", "release"], 0),
            "v0.0.1",
        )

    def test_ineligible_branches_do_not_produce_a_version(self):
        for branch in ("main", "chore/docs", "Feat/new", "feat/", "fix/"):
            with self.subTest(branch=branch):
                self.assertIsNone(next_version(branch, ["v0.1.0"], 0))

    def test_major_must_be_non_negative(self):
        with self.assertRaises(ValueError):
            next_version("feat/new", [], -1)

    def test_major_file_must_contain_one_valid_integer(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "MAJOR_VERSION"
            for value in ("", "-1", "01", "1.0", "1\n2"):
                with self.subTest(value=value):
                    path.write_text(value, encoding="utf-8")
                    with self.assertRaises(ValueError):
                        read_major_version(path)


if __name__ == "__main__":
    unittest.main()
