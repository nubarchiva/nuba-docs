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

    def test_page_puts_the_worker_in_front_of_the_search(self):
        """Without it the search still works, but it says nothing when a word is not in the guide."""
        script = "assets/javascripts/search-worker.js"
        self.assertTrue(os.path.isfile(os.path.join(ROOT, "docs", script)))
        with open(os.path.join(ROOT, "theme", "main.html"), encoding="utf-8") as f:
            self.assertIn(f"'{script}' | url", f.read())


class ReadingTest(unittest.TestCase):
    """The width of the page and its columns. Read as text, like the search."""

    def read(self, path):
        with open(os.path.join(ROOT, path), encoding="utf-8") as f:
            return f.read()

    def styles(self, config):
        listed = re.search(r"^extra_css:\n((?:  - \S+\n)+)", self.read(config), re.MULTILINE).group(1)
        return re.findall(r"  - (\S+)", listed)

    def test_script_is_loaded_by_the_site(self):
        self.assertRegex(self.read("mkdocs.yml"),
                         r"\nextra_javascript:\n(  - \S+\n)*  - assets/javascripts/reading\.js\n")

    def test_groups_of_the_menu_are_buttons(self):
        self.assertRegex(self.read("mkdocs.yml"),
                         r"\nextra_javascript:\n(  - \S+\n)*  - assets/javascripts/menu-groups\.js\n")

    def test_preview_repeats_the_styles_of_the_site(self):
        """The preview replaces the list of the site instead of adding to it."""
        site = self.styles("mkdocs.yml")
        self.assertIn("assets/stylesheets/reading.css", site)
        self.assertEqual(site, self.styles("mkdocs-preview.yml")[:len(site)])

    def test_page_applies_every_choice_that_the_buttons_save(self):
        """A choice that main.html does not apply is lost when the page changes."""
        saved = re.findall(r'^  (?:if .*\) )?button\("(\w+)"', self.read("docs/assets/javascripts/reading.js"), re.MULTILINE)
        applied = re.search(r"\[([^\]]+)\]\.forEach", self.read("theme/main.html")).group(1)
        self.assertEqual(["menu", "toc", "wide"], sorted(saved))
        self.assertEqual(sorted(saved), sorted(re.findall(r'"(\w+)"', applied)))


if __name__ == "__main__":
    unittest.main()
