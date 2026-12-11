"""Tests for write_help.py. Run from the repository root: python3 -m unittest discover -s tools"""
import os
import tempfile
import unittest

from write_help import help_file, load_help, write_help

PAGE = "---\naudience: administrator\ntags: [Administrar]\ntype: task\n---\n\n# Crear un usuario\n\nTexto.\n"


class HelpFileTest(unittest.TestCase):

    def test_each_identifier_answers_in_its_folder_under_help(self):
        self.assertEqual("help/users.create/index.html", help_file("users.create"))
        self.assertEqual("help/users/index.html", help_file("users"))


class LoadHelpTest(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.help = os.path.join(self.tmp.name, "help.yml")

    def tearDown(self):
        self.tmp.cleanup()

    def load(self, text):
        with open(self.help, "w", encoding="utf-8") as f:
            f.write(text)
        return load_help(self.help)

    def test_map_is_read_in_order(self):
        self.assertEqual([("users", "admin/users/index.md"), ("users.create", "admin/users/create-user.md")],
                         self.load("users: admin/users/index.md\nusers.create: admin/users/create-user.md\n"))

    def test_empty_map_is_empty(self):
        self.assertEqual([], self.load("# nada todavía\n"))

    def test_malformed_identifiers_are_rejected(self):
        for key in ("Users", "users.Create", "users.create.now", "users_create", ".create", "users.", "1users",
                    "users..create"):
            with self.subTest(key=key), self.assertRaises(ValueError) as raised:
                self.load(f"users: admin/users/index.md\n{key}: admin/users/create-user.md\n")
            self.assertIn(key, str(raised.exception))

    def test_identifier_of_a_screen_needs_its_area(self):
        with self.assertRaises(ValueError) as raised:
            self.load("users.create: admin/users/create-user.md\n")
        self.assertIn("users.create", str(raised.exception))
        self.assertIn("«users»", str(raised.exception))

    def test_repeated_identifier_is_rejected(self):
        with self.assertRaises(ValueError) as raised:
            self.load("users: admin/users/index.md\nusers: admin/users/create-user.md\n")
        self.assertIn("users", str(raised.exception))

    def test_target_must_be_a_page_inside_docs(self):
        for target in ("admin/users/", "/admin/users/index.md", "../index.md", "", "[a.md]"):
            with self.subTest(target=target), self.assertRaises(ValueError):
                self.load(f"users: {target}\n")

    def test_a_map_that_is_not_a_map_is_rejected(self):
        with self.assertRaises(ValueError):
            self.load("- users\n")


class WriteHelpTest(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.docs = os.path.join(self.tmp.name, "docs")
        self.site = os.path.join(self.tmp.name, "site")
        self.help = os.path.join(self.tmp.name, "help.yml")
        os.makedirs(self.site)
        self.write(self.docs, "admin/users/create-user.md", PAGE)
        self.write(self.docs, "admin/users/index.md", PAGE.replace("type: task", "type: area")
                   .replace("Crear un usuario", "Usuarios y auditoría"))

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, root, path, text):
        full = os.path.join(root, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as f:
            f.write(text)

    def write_map(self, text):
        with open(self.help, "w", encoding="utf-8") as f:
            f.write(text)

    def run_tool(self):
        return write_help(self.site, self.help, self.docs)

    def read_site(self, path):
        with open(os.path.join(self.site, path), encoding="utf-8") as f:
            return f.read()

    def test_each_identifier_leads_to_its_page_with_a_relative_address(self):
        self.write_map("users: admin/users/index.md\nusers.create: admin/users/create-user.md\n")
        self.assertEqual([], self.run_tool())
        html = self.read_site("help/users.create/index.html")
        target = "../../admin/users/create-user/"
        self.assertIn(f'<meta http-equiv="refresh" content="0; url={target}">', html)
        self.assertIn('<meta name="robots" content="noindex">', html)
        self.assertIn(f'<a href="{target}">Crear un usuario</a>', html)
        self.assertIn("location.hash", html)
        self.assertNotIn("docs.nubarchiva.es", html)
        self.assertNotIn("cambiado de dirección", html)
        self.assertIn('href="../../admin/users/"', self.read_site("help/users/index.html"))

    def test_identifier_can_lead_to_the_home(self):
        self.write(self.docs, "index.md", PAGE.replace("Crear un usuario", "Documentación"))
        self.write_map("users: index.md\n")
        self.assertEqual([], self.run_tool())
        self.assertIn('href="../../"', self.read_site("help/users/index.html"))

    def test_missing_page_fails_and_writes_nothing(self):
        self.write_map("users: admin/users/index.md\nusers.delete: admin/users/delete-user.md\n")
        errors = self.run_tool()
        self.assertEqual(1, len(errors), errors)
        self.assertIn("users.delete", errors[0])
        self.assertIn("admin/users/delete-user.md", errors[0])
        self.assertFalse(os.path.exists(os.path.join(self.site, "help")))

    def test_identifier_over_a_built_file_fails(self):
        self.write(self.site, "help/users/index.html", "<p>página</p>")
        self.write_map("users: admin/users/index.md\n")
        errors = self.run_tool()
        self.assertEqual(1, len(errors), errors)
        self.assertIn("help/users/index.html", errors[0])
        self.assertEqual("<p>página</p>", self.read_site("help/users/index.html"))

    def test_missing_site_fails(self):
        self.write_map("users: admin/users/index.md\n")
        with self.assertRaises(FileNotFoundError):
            write_help(os.path.join(self.tmp.name, "nada"), self.help, self.docs)


class FallbackScriptTest(unittest.TestCase):
    """The script the theme loads on every page, also on the «not found» page that GitHub Pages serves for an
    address of help/ the map does not know. Read as text: the site has no JavaScript test runner."""

    def test_script_is_loaded_by_the_site_and_inherited_by_the_preview(self):
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        script = "assets/javascripts/help-fallback.js"
        self.assertTrue(os.path.isfile(os.path.join(root, "docs", script)))
        with open(os.path.join(root, "mkdocs.yml"), encoding="utf-8") as f:
            self.assertIn(f"extra_javascript:\n  - {script}\n", f.read())
        with open(os.path.join(root, "mkdocs-preview.yml"), encoding="utf-8") as f:
            self.assertNotIn("extra_javascript", f.read(), "la vista previa la sustituiría en lugar de heredarla")


if __name__ == "__main__":
    unittest.main()
