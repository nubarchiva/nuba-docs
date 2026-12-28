"""Tests for check_theme.py. Run from the repository root: python3 -m unittest discover -s tools"""
import os
import re
import unittest

from check_theme import PACKAGE, THEME, check

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class CheckThemeTest(unittest.TestCase):

    def test_version_of_our_pieces_is_right(self):
        self.assertEqual("", check(THEME))

    def test_another_version_names_both_and_says_where_the_steps_are(self):
        problem = check("9.9.9")
        for text in ("9.9.9", THEME, "tools/check_theme.py"):
            self.assertIn(text, problem)

    def test_missing_theme_says_how_to_install_it(self):
        self.assertIn("requirements.txt", check(None))

    def test_requirements_pin_the_version_of_our_pieces(self):
        with open(os.path.join(ROOT, "requirements.txt"), encoding="utf-8") as f:
            self.assertEqual([THEME], re.findall(rf"^{PACKAGE}==(\S+)$", f.read(), re.MULTILINE))


class SearchScriptTest(unittest.TestCase):
    """Read as text: the site has no JavaScript test runner."""

    def test_script_is_loaded_by_the_site(self):
        script = "assets/javascripts/search-es.js"
        self.assertTrue(os.path.isfile(os.path.join(ROOT, "docs", script)))
        with open(os.path.join(ROOT, "mkdocs.yml"), encoding="utf-8") as f:
            self.assertRegex(f.read(), rf"\nextra_javascript:\n(  - \S+\n)*  - {re.escape(script)}\n")


if __name__ == "__main__":
    unittest.main()
