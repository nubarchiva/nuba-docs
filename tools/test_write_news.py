"""Tests for write_news.py. Run from the repository root: python3 -m unittest discover -s tools"""
import io
import os
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout

from write_news import NewsError, institution_items, main, news_entry, strip_keys, write_news

CHANGELOG = """# Novedades de nubarchiva

Texto de presentación que no se copia.

## 2.26.18 - 2026-12-03

### Añadido

- Una cosa nueva que ocupa
  dos líneas. ABC-10649
- Otra con dos claves. ABC-10576, ABC-10658
- Una con la clave sola en su línea, que sigue en la de
  abajo.
  ABC-10639
- Claves partidas entre líneas. ABC-10658,
  ABC-10657

### Corregido

- Un vídeo MP4 en UTF-8 ya no falla. ABC-10617

### Defectos conocidos

- Un fallo que se conoce, como el de ABC-10680, y no se cuenta. ABC-10679

### Seguridad

- Una contraseña ya no sale en el log. ABC-10700

## 2.26.17 - 2026-11-22

### Añadido

- Lo de la anterior. ABC-10500
"""

PAGE = """---
type: news
hide:
  - navigation
  - toc
---

# Novedades

Lo que cambia en cada versión.
"""


class StripKeysTest(unittest.TestCase):

    def test_trailing_keys_go_without_leaving_spaces_or_commas(self):
        self.assertEqual("- Una cosa.\n", strip_keys("- Una cosa. ABC-10649\n"))
        self.assertEqual("- Una cosa.\n", strip_keys("- Una cosa. ABC-10576, ABC-10658\n"))

    def test_keys_split_between_lines_go(self):
        self.assertEqual("- Una cosa.\n- Otra.\n", strip_keys("- Una cosa. ABC-10658,\n  ABC-10657\n- Otra.\n"))

    def test_key_alone_on_its_line_takes_the_line(self):
        self.assertEqual("- Una cosa que\n  sigue.\n- Otra.\n",
                         strip_keys("- Una cosa que\n  sigue.\n  ABC-10639\n- Otra.\n"))

    def test_lines_keep_their_layout(self):
        text = "- Primera línea larga\n  y segunda. ABC-1\n"
        self.assertEqual("- Primera línea larga\n  y segunda.\n", strip_keys(text))

    def test_technical_names_that_look_like_keys_stay(self):
        text = "- Texto en UTF-8 e ISO-8859-1, con CVE-2026-1234. ABC-1\n"
        self.assertEqual("- Texto en UTF-8 e ISO-8859-1, con CVE-2026-1234.\n", strip_keys(text))


class NewsEntryTest(unittest.TestCase):

    def test_entry_has_the_date_in_spanish_and_its_sections_in_order(self):
        entry = news_entry(CHANGELOG, "2.26.18")
        self.assertTrue(entry.startswith("## 2.26.18 · 3 de diciembre de 2026\n\n### Añadido\n\n"), entry)
        self.assertLess(entry.index("### Añadido"), entry.index("### Corregido"))
        self.assertIn("- Una cosa nueva que ocupa\n  dos líneas.\n", entry)
        self.assertIn("- Una con la clave sola en su línea, que sigue en la de\n  abajo.\n- Claves", entry)
        self.assertIn("- Un vídeo MP4 en UTF-8 ya no falla.\n", entry)
        self.assertNotIn("ABC-", entry)
        self.assertNotIn("Lo de la anterior", entry)
        self.assertNotIn("presentación", entry)
        self.assertTrue(entry.endswith("- Un vídeo MP4 en UTF-8 ya no falla.\n"), entry)

    def test_last_version_of_the_changelog_ends_at_the_end(self):
        self.assertEqual("## 2.26.17 · 22 de noviembre de 2026\n\n### Añadido\n\n- Lo de la anterior.\n",
                         news_entry(CHANGELOG, "2.26.17"))

    def test_items_about_several_institutions_are_left_out(self):
        changelog = CHANGELOG.replace("### Corregido\n\n", "### Corregido\n\n- Con varias instituciones, cada una\n"
                                      "  ve las suyas. ABC-1\n- En una instalación con `multi-tenancy.web`, algo. "
                                      "ABC-2\n")
        changelog = changelog.replace("## 2.26.17 - 2026-11-22\n", "### Cambiado\n\n- Con instituciones, lo ve. ABC-3"
                                      "\n\n### Eliminado\n\n- En una instalación sin instituciones, se va. ABC-4\n\n"
                                      "## 2.26.17 - 2026-11-22\n")
        entry = news_entry(changelog, "2.26.18")
        self.assertNotIn("varias instituciones", entry)
        self.assertNotIn("Con instituciones", entry)
        self.assertIn("- En una instalación sin instituciones, se va.\n", entry)   # one institution: it stays
        self.assertEqual(institution_items(changelog, "2.26.18"),
                         ["Con varias instituciones, cada una", "En una instalación con `multi-tenancy.web`, algo. ABC-2",
                          "Con instituciones, lo ve. ABC-3"])
        self.assertNotIn("multi-tenancy", entry)
        self.assertNotIn("### Cambiado", entry)   # a subsection left empty goes too
        self.assertIn("### Corregido\n\n- Un vídeo MP4 en UTF-8 ya no falla.\n", entry)

    def test_known_defects_and_security_are_left_out(self):
        # The page is public and comes out with the version, before the installations have it.
        entry = news_entry(CHANGELOG, "2.26.18")
        self.assertNotIn("Defectos conocidos", entry)
        self.assertNotIn("Un fallo que se conoce", entry)
        self.assertNotIn("Seguridad", entry)
        self.assertNotIn("contraseña", entry)

    def test_missing_version_fails(self):
        with self.assertRaises(NewsError) as raised:
            news_entry(CHANGELOG, "2.26.19")
        self.assertIn("2.26.19", str(raised.exception))

    def test_key_that_cannot_be_removed_fails(self):
        changelog = CHANGELOG.replace("- Un vídeo MP4", "- Como en ABC-10701, un vídeo MP4")
        with self.assertRaises(NewsError) as raised:
            news_entry(changelog, "2.26.18")
        self.assertIn("ABC-10701", str(raised.exception))
        self.assertIn("a mano", str(raised.exception))
        self.assertNotIn("Quítala", str(raised.exception))

    def test_key_of_another_project_also_fails(self):
        changelog = CHANGELOG.replace("- Un vídeo MP4", "- Como en OPS-12, un vídeo MP4")
        with self.assertRaises(NewsError) as raised:
            news_entry(changelog, "2.26.18")
        self.assertIn("OPS-12", str(raised.exception))


class WriteNewsTest(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.changelog = os.path.join(self.tmp.name, "CHANGELOG.md")
        self.page = os.path.join(self.tmp.name, "index.md")
        self.write(self.changelog, CHANGELOG)
        self.write(self.page, PAGE)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, path, text):
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)

    def read_page(self):
        with open(self.page, encoding="utf-8") as f:
            return f.read()

    def versions(self):
        return [line.split()[1] for line in self.read_page().splitlines() if line.startswith("## ")]

    def test_first_entry_goes_after_the_introduction(self):
        self.assertTrue(write_news(self.changelog, "2.26.18", self.page))
        page = self.read_page()
        self.assertTrue(page.startswith(PAGE + "\n## 2.26.18 · 3 de diciembre de 2026\n"), page)
        self.assertTrue(page.endswith("- Un vídeo MP4 en UTF-8 ya no falla.\n"), page)

    def test_entries_go_from_the_newest_to_the_oldest(self):
        self.write(self.changelog, CHANGELOG.replace("## 2.26.18", "## 2.26.20 - 2026-12-20\n\n### Añadido\n\n"
                                                     "- La última.\n\n## 2.26.9 - 2026-10-01\n\n### Añadido\n\n"
                                                     "- Una vieja.\n\n## 2.26.18"))
        for version in ("2.26.18", "2.26.9", "2.26.20", "2.26.17"):
            self.assertTrue(write_news(self.changelog, version, self.page))
        self.assertEqual(["2.26.20", "2.26.18", "2.26.17", "2.26.9"], self.versions())
        self.assertNotIn("\n\n\n", self.read_page())

    def test_entry_already_on_the_page_is_not_touched(self):
        write_news(self.changelog, "2.26.18", self.page)
        edited = self.read_page().replace("- Una contraseña ya no sale en el log.",
                                          "- Una contraseña ya no sale en el log. [Ver la página](../a.md)")
        self.write(self.page, edited)
        self.assertFalse(write_news(self.changelog, "2.26.18", self.page))
        self.assertEqual(edited, self.read_page())

    def test_failure_writes_nothing(self):
        with self.assertRaises(NewsError):
            write_news(self.changelog, "2.26.19", self.page)
        self.assertEqual(PAGE, self.read_page())


class MainTest(WriteNewsTest):

    def run_main(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = main(["write_news.py", *args])
        return code, out.getvalue() + err.getvalue()

    def test_written_entry_exits_with_0(self):
        code, said = self.run_main("--changelog", self.changelog, "--version", "2.26.18", "--page", self.page)
        self.assertEqual(0, code, said)
        self.assertIn("2.26.18", said)

    def test_entry_already_there_exits_with_0_and_says_so(self):
        self.run_main("--changelog", self.changelog, "--version", "2.26.18", "--page", self.page)
        code, said = self.run_main("--changelog", self.changelog, "--version", "2.26.18", "--page", self.page)
        self.assertEqual(0, code, said)
        self.assertIn("ya tiene", said)

    def test_missing_version_exits_with_1(self):
        code, said = self.run_main("--changelog", self.changelog, "--version", "2.26.19", "--page", self.page)
        self.assertEqual(1, code, said)
        self.assertIn("2.26.19", said)
        self.assertEqual(PAGE, self.read_page())

    def test_bad_arguments_exit_with_2(self):
        for args in ((), ("--version", "2.26.18"), ("--changelog", self.changelog, "--version", "2.26"),
                     ("--changelog", self.changelog, "--version"),
                     ("--changelog", os.path.join(self.tmp.name, "no"), "--version", "2.26.18", "--page", self.page),
                     ("--changelog", self.changelog, "--version", "2.26.18", "--page",
                      os.path.join(self.tmp.name, "no.md"))):
            with self.subTest(args=args):
                self.assertEqual(2, self.run_main(*args)[0])
        self.assertEqual(PAGE, self.read_page())


if __name__ == "__main__":
    unittest.main()
