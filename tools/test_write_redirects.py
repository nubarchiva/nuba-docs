"""Tests for write_redirects.py. Run from the repository root: python3 -m unittest discover -s tools"""
import os
import tempfile
import unittest

from write_redirects import load_redirects, old_page_file, page_url, write_redirects

PAGE = "---\naudience: administrator\ntags: [Administrar]\ntype: task\n---\n\n# Crear un usuario\n\nTexto.\n"


class PathsTest(unittest.TestCase):

    def test_old_page_file_is_where_zensical_writes_it_with_directory_urls(self):
        self.assertEqual("a/b/index.html", old_page_file("a/b.md"))
        self.assertEqual("a/index.html", old_page_file("a/index.md"))
        self.assertEqual("b/index.html", old_page_file("b.md"))

    def test_page_url_is_the_folder_of_the_page(self):
        self.assertEqual("a/b/", page_url("a/b.md"))
        self.assertEqual("a/", page_url("a/index.md"))
        self.assertEqual("", page_url("index.md"))


class WriteRedirectsTest(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.docs = os.path.join(self.tmp.name, "docs")
        self.site = os.path.join(self.tmp.name, "site")
        self.redirects = os.path.join(self.tmp.name, "redirects.yml")
        os.makedirs(self.site)
        self.write(self.docs, "admin/users/create-user.md", PAGE)
        self.write(self.docs, "admin/users/index.md", PAGE.replace("type: task", "type: area")
                   .replace("Crear un usuario", "Usuarios"))

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, root, path, text):
        full = os.path.join(root, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as f:
            f.write(text)

    def write_map(self, text):
        with open(self.redirects, "w", encoding="utf-8") as f:
            f.write(text)

    def run_tool(self):
        return write_redirects(self.site, self.redirects, self.docs)

    def read_site(self, path):
        with open(os.path.join(self.site, path), encoding="utf-8") as f:
            return f.read()

    def test_writes_a_relative_redirect_where_the_old_page_was(self):
        self.write_map("user-guide/create-user.md: admin/users/create-user.md\n")
        self.assertEqual([], self.run_tool())
        html = self.read_site("user-guide/create-user/index.html")
        target = "../../admin/users/create-user/"
        self.assertIn(f'<meta http-equiv="refresh" content="0; url={target}">', html)
        self.assertIn(f'<link rel="canonical" href="{target}">', html)
        self.assertIn('<meta name="robots" content="noindex">', html)
        self.assertIn('<html lang="es">', html)
        self.assertIn(f'<a href="{target}">Crear un usuario</a>', html)
        self.assertIn("location.hash", html)
        self.assertNotIn("docs.nubarchiva.es", html)

    def test_old_home_of_a_folder_is_written_as_its_index(self):
        self.write_map("user-guide/users/index.md: admin/users/index.md\n")
        self.assertEqual([], self.run_tool())
        self.assertIn('href="../../admin/users/"', self.read_site("user-guide/users/index.html"))

    def test_link_without_title_still_says_where_the_page_is(self):
        self.write(self.docs, "admin/users/create-user.md", "---\ntype: task\n---\n\nSin título.\n")
        self.write_map("user-guide/create-user.md: admin/users/create-user.md\n")
        self.assertEqual([], self.run_tool())
        self.assertIn('<a href="../../admin/users/create-user/">', self.read_site("user-guide/create-user/index.html"))

    def test_title_is_escaped_and_loses_its_markdown(self):
        self.write(self.docs, "admin/users/create-user.md", PAGE.replace("Crear un usuario", "Crear **un** <usuario>"))
        self.write_map("user-guide/create-user.md: admin/users/create-user.md\n")
        self.assertEqual([], self.run_tool())
        self.assertIn(">Crear un &lt;usuario&gt;</a>", self.read_site("user-guide/create-user/index.html"))

    def test_missing_target_fails_and_writes_nothing(self):
        self.write_map("user-guide/create-user.md: admin/users/create-user.md\nuser-guide/a.md: admin/missing.md\n")
        errors = self.run_tool()
        self.assertEqual(1, len(errors), errors)
        self.assertIn("admin/missing.md", errors[0])
        self.assertIn("no existe", errors[0])
        self.assertFalse(os.path.exists(os.path.join(self.site, "user-guide")))

    def test_old_page_still_in_docs_fails(self):
        self.write(self.docs, "user-guide/create-user.md", PAGE)
        self.write_map("user-guide/create-user.md: admin/users/create-user.md\n")
        errors = self.run_tool()
        self.assertEqual(1, len(errors), errors)
        self.assertIn("user-guide/create-user.md", errors[0])
        self.assertIn("sigue", errors[0])

    def test_redirect_over_a_built_file_fails(self):
        self.write(self.site, "user-guide/create-user/index.html", "<p>Página</p>")
        self.write_map("user-guide/create-user.md: admin/users/create-user.md\n")
        errors = self.run_tool()
        self.assertEqual(1, len(errors), errors)
        self.assertIn("user-guide/create-user/index.html", errors[0])
        self.assertEqual("<p>Página</p>", self.read_site("user-guide/create-user/index.html"))

    def test_two_old_pages_on_the_same_file_fail(self):
        self.write_map("user-guide/users.md: admin/users/index.md\nuser-guide/users/index.md: admin/users/index.md\n")
        errors = self.run_tool()
        self.assertEqual(1, len(errors), errors)
        self.assertIn("user-guide/users/index.html", errors[0])

    def test_missing_site_fails(self):
        self.write_map("user-guide/create-user.md: admin/users/create-user.md\n")
        with self.assertRaises(FileNotFoundError):
            write_redirects(os.path.join(self.tmp.name, "missing"), self.redirects, self.docs)


class LoadRedirectsTest(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.tmp.name, "redirects.yml")

    def tearDown(self):
        self.tmp.cleanup()

    def load(self, text):
        with open(self.path, "w", encoding="utf-8") as f:
            f.write(text)
        return load_redirects(self.path)

    def test_map_is_read_in_order(self):
        self.assertEqual([("b.md", "x/b.md"), ("a.md", "x/a.md")], self.load("# Nota\nb.md: x/b.md\na.md: x/a.md\n"))

    def test_empty_map_is_empty(self):
        self.assertEqual([], self.load("# Nada todavía\n"))

    def test_invalid_lines_are_rejected(self):
        for text in ("- a.md\n", "a.md: [x.md]\n", "a: x.md\n", "a.md: x\n", "/a.md: x.md\n", "a.md: ../x.md\n",
                     "a.md: x.md\na.md: y.md\n"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                self.load(text)


if __name__ == "__main__":
    unittest.main()
