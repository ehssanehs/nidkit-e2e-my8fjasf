"""Unit tests for nidkit.slugify."""

import unittest

from nidkit import slugify


class TestSlugify(unittest.TestCase):
    def test_happy_path(self):
        self.assertEqual(slugify("Hello World"), "hello-world")

    def test_hello_world_with_punctuation(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_multiple_spaces_collapsed(self):
        self.assertEqual(slugify("  Multiple   Spaces  "), "multiple-spaces")

    def test_whitespace_collapsed(self):
        self.assertEqual(slugify("  Hello \t\n  World  "), "hello-world")

    def test_punctuation_only(self):
        self.assertEqual(slugify("!!!"), "")
        self.assertEqual(slugify("!!! ??? ..."), "")

    def test_empty_input(self):
        self.assertEqual(slugify(""), "")

    def test_non_ascii_input(self):
        self.assertEqual(slugify("Café au lait"), "cafe-au-lait")

    def test_already_slugged_input(self):
        self.assertEqual(slugify("---already--slugged---"), "already-slugged")

    def test_leading_and_trailing_hyphens_stripped(self):
        self.assertEqual(slugify("--Hello World--"), "hello-world")

    def test_digits_preserved(self):
        self.assertEqual(slugify("A1 B2"), "a1-b2")
        self.assertEqual(slugify("Python 3.10 Release"), "python-3-10-release")


if __name__ == "__main__":
    unittest.main()
