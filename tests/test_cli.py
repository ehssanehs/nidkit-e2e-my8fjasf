"""End-to-end tests for the ``python -m nidkit`` CLI."""

import subprocess
import sys
import unittest
from pathlib import Path

import nidkit

REPO_ROOT = Path(__file__).resolve().parent.parent


class TestCli(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, "-m", "nidkit", *args],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
        )

    def test_version_flag(self):
        result = self.run_cli("--version")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, nidkit.__version__ + "\n")
        self.assertEqual(result.stderr, "")

    def test_version_is_expected_value(self):
        self.assertEqual(nidkit.__version__, "0.1.0")

    def test_slug_flag(self):
        result = self.run_cli("--slug", "Hello, World!")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "hello-world\n")
        self.assertEqual(result.stderr, "")

    def test_slug_flag_collapses_whitespace(self):
        result = self.run_cli("--slug", "  Multiple   Spaces  ")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "multiple-spaces\n")

    def test_slug_flag_strips_existing_hyphens(self):
        result = self.run_cli("--slug", "---already--slugged---")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "already-slugged\n")

    def test_slug_flag_empty_string(self):
        result = self.run_cli("--slug", "")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "\n")
        self.assertEqual(result.stderr, "")

    def test_slug_flag_punctuation_only(self):
        result = self.run_cli("--slug", "!!!")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "\n")
        self.assertEqual(result.stderr, "")

    def test_version_takes_precedence_when_first(self):
        result = self.run_cli("--version", "--slug", "Hello, World!")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, nidkit.__version__ + "\n")

    def test_version_takes_precedence_when_last(self):
        result = self.run_cli("--slug", "Hello, World!", "--version")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, nidkit.__version__ + "\n")

    def test_no_arguments_is_usage_error(self):
        result = self.run_cli()
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertIn("usage: nidkit", result.stderr)

    def test_help_flag(self):
        result = self.run_cli("--help")
        self.assertEqual(result.returncode, 0)
        self.assertIn("usage: nidkit", result.stdout)
        self.assertIn("--version", result.stdout)
        self.assertIn("--slug", result.stdout)
        self.assertEqual(result.stderr, "")


if __name__ == "__main__":
    unittest.main()
