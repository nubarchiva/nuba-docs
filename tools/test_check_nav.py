"""Tests for check_nav.py. Run from the repository root: python3 -m unittest discover -s tools"""
import contextlib
import io
import os
import tempfile
import unittest

from check_nav import check, main


class CheckNavTest(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.config = os.path.join(self.tmp.name, "mkdocs.yml")
        for page in ("index.md", "admin/index.md", "admin/users/create-user.md"):
            self.write("docs/" + page, "# Página\n")
        self.write("docs/assets/logo.svg", "<svg/>")

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, path, text):
        full = os.path.join(self.tmp.name, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as f:
            f.write(text)

    def nav(self, extra=""):
        self.write("mkdocs.yml", "site_name: Guía\nmarkdown_extensions:\n  - pymdownx.emoji:\n"
                                 "      emoji_index: !!python/name:zensical.extensions.emoji.twemoji\n"
                                 "nav:\n  - Inicio: index.md\n  - Administrar:\n      - admin/index.md\n"
                                 "      - Usuarios:\n          - Crear un usuario: admin/users/create-user.md\n" + extra)

    def test_menu_with_every_page_is_right(self):
        self.nav()
        self.assertEqual([], check(self.config))

    def test_page_out_of_the_menu(self):
        self.nav()
        self.write("docs/admin/users/delete-user.md", "# Borrar\n")
        self.assertEqual(["admin/users/delete-user.md: la página no está en el menú; añádela a nav en mkdocs.yml"],
                         check(self.config))

    def test_menu_names_a_page_that_does_not_exist(self):
        self.nav("  - Novedades: news/index.md\n")
        self.assertEqual(["news/index.md: el menú la nombra y no está en docs/"], check(self.config))

    def test_address_of_another_site_is_not_a_page(self):
        self.nav("  - Código: https://github.com/nubarchiva/nuba-docs\n")
        self.assertEqual([], check(self.config))

    def test_entry_without_page_is_named_by_its_title(self):
        self.nav("  - Novedades:\n  - Portal: []\n")
        self.assertEqual(["«Novedades»: el menú tiene una entrada que no lleva a ninguna página",
                          "«Portal»: el menú tiene una entrada que no lleva a ninguna página"], check(self.config))

    def area(self, loose=0, grouped=0):
        """An area of the menu with its home page, loose tasks and, if grouped, a group with that many more."""
        def entries(name, count, indent):
            for n in range(count):
                self.write(f"docs/portal/{name}-{n}.md", "# Tarea\n")
            return "".join(f"{' ' * indent}- Tarea {n}: portal/{name}-{n}.md\n" for n in range(count))
        self.write("docs/portal/index.md", "# Portal\n")
        self.nav("  - Portal:\n      - portal/index.md\n" + entries("loose", loose, 6)
                 + ("      - Imágenes:\n" + entries("grouped", grouped, 10) if grouped else ""))

    def test_area_and_group_at_their_limit_are_right(self):
        self.area(loose=9, grouped=8)
        self.assertEqual([], check(self.config))

    def test_area_that_grows_without_groups(self):
        self.area(loose=11)
        self.assertEqual(["«Portal»: tiene 11 entradas seguidas en el menú, y el tope son 10; reparte sus páginas en grupos "
                          "en nav, en mkdocs.yml"], check(self.config))

    def test_a_group_counts_as_an_entry_of_its_area(self):
        self.area(loose=10, grouped=2)
        self.assertEqual(1, len(check(self.config)))

    def test_group_that_grows(self):
        self.area(grouped=9)
        self.assertEqual(["«Imágenes»: tiene 9 entradas seguidas en el menú, y el tope de un grupo son 8; repártelas en más "
                          "grupos en nav, en mkdocs.yml"], check(self.config))

    def test_configuration_without_menu_is_not_a_clean_one(self):
        self.write("mkdocs.yml", "site_name: Guía\n")
        with self.assertRaises(ValueError):
            check(self.config)

    def test_exit_code(self):
        self.nav()
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(0, main(["check_nav.py", self.config]))
            self.write("docs/loose.md", "# Suelta\n")
            self.assertEqual(1, main(["check_nav.py", self.config]))
            self.assertEqual(2, main(["check_nav.py", os.path.join(self.tmp.name, "nada.yml")]))


if __name__ == "__main__":
    unittest.main()
