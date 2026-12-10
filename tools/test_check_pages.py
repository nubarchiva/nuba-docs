"""Tests for check_pages.py. Run from the repository root: python3 -m unittest discover -s tools"""
import os
import tempfile
import unittest

from check_pages import check

TASK = "---\naudience: archivist\ntype: task\n---\n\n# Publicar una descripción\n\nTexto.\n"


class CheckPagesTest(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.docs = self.tmp.name
        self.write("index.md", "# Inicio\n")

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, path, text):
        full = os.path.join(self.docs, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as f:
            f.write(text)

    def errors(self):
        return check(self.docs)

    def assert_one_error(self, path, *fragments):
        errors = self.errors()
        self.assertEqual(1, len(errors), errors)
        self.assertTrue(errors[0].startswith(path + ":"), errors[0])
        for fragment in fragments:
            self.assertIn(fragment, errors[0])

    def test_valid_pages_pass(self):
        self.write("user-guide/publish.md", TASK)
        self.write("user-guide/portal/index.md", "---\naudience: administrator\ntype: area\n---\n\n# Portal\n")
        self.write("user-guide/roles.md", "---\naudience: administrator\ntype: concept\nsince: 2.26.18\n---\n\n# Qué ve cada rol\n")
        self.write("user-guide/columns.md", "---\naudience: administrator\ntype: reference\n---\n\n# Columnas de la hoja\n")
        self.write("user-guide/visit.md", "---\naudience: visitor\ntype: task\n---\n\n# Buscar en el catálogo\n")
        self.write("user-guide/nodes.md", "---\naudience: operator\ntype: task\n---\n\n# Comprobar si cada nodo mide\n")
        self.assertEqual([], self.errors())

    def test_site_home_needs_no_header(self):
        self.assertEqual([], self.errors())

    def test_page_without_header_fails(self):
        self.write("user-guide/publish.md", "# Publicar una descripción\n")
        self.assert_one_error("user-guide/publish.md", "cabecera")

    def test_unclosed_header_fails(self):
        self.write("user-guide/publish.md", "---\naudience: archivist\ntype: task\n\n# Publicar\n")
        self.assert_one_error("user-guide/publish.md", "cabecera")

    def test_header_that_is_not_a_mapping_fails(self):
        self.write("user-guide/publish.md", "---\n- archivist\n---\n\n# Publicar\n")
        self.assert_one_error("user-guide/publish.md", "cabecera")

    def test_missing_field_fails(self):
        self.write("user-guide/publish.md", "---\ntype: task\n---\n\n# Publicar una descripción\n")
        self.assert_one_error("user-guide/publish.md", "audience")

    def test_unknown_field_fails(self):
        self.write("user-guide/publish.md", TASK.replace("type: task", "type: task\naudiance: visitor"))
        self.assert_one_error("user-guide/publish.md", "audiance")

    def test_status_field_fails(self):
        self.write("user-guide/publish.md", TASK.replace("type: task", "type: task\nstatus: new"))
        self.assert_one_error("user-guide/publish.md", "status")

    def test_unknown_audience_fails(self):
        self.write("user-guide/publish.md", TASK.replace("archivist", "librarian"))
        self.assert_one_error("user-guide/publish.md", "librarian", "visitor, archivist, administrator, operator")

    def test_list_of_audiences_fails(self):
        self.write("user-guide/publish.md", TASK.replace("archivist", "[archivist, administrator]"))
        self.assert_one_error("user-guide/publish.md", "audience")

    def test_unknown_type_fails(self):
        self.write("user-guide/publish.md", TASK.replace("type: task", "type: howto"))
        self.assert_one_error("user-guide/publish.md", "howto", "task, concept, reference, area, audience, news")

    def test_malformed_since_fails(self):
        self.write("user-guide/publish.md", TASK.replace("type: task", "type: task\nsince: v2.26"))
        self.assert_one_error("user-guide/publish.md", "since", "v2.26")

    def test_area_outside_index_fails(self):
        self.write("user-guide/portal.md", "---\naudience: administrator\ntype: area\n---\n\n# Portal\n")
        self.assert_one_error("user-guide/portal.md", "index.md")

    def test_index_that_is_not_an_area_fails(self):
        self.write("user-guide/portal/index.md", "---\naudience: administrator\ntype: task\n---\n\n# Mantener el portal\n")
        self.assert_one_error("user-guide/portal/index.md", "area")

    def test_task_titled_with_a_noun_fails(self):
        self.write("user-guide/publish.md", TASK.replace("# Publicar una descripción", "# Publicación en el OPAC"))
        self.assert_one_error("user-guide/publish.md", "Publicación", "infinitivo")

    def test_task_titled_with_an_infinitive_and_a_pronoun_passes(self):
        self.write("user-guide/publish.md", TASK.replace("# Publicar una descripción", "# Darse de alta"))
        self.assertEqual([], self.errors())

    def test_task_without_title_fails(self):
        self.write("user-guide/publish.md", "---\naudience: archivist\ntype: task\n---\n\nTexto sin título.\n")
        self.assert_one_error("user-guide/publish.md", "título")

    def test_concept_titled_with_a_noun_passes(self):
        self.write("user-guide/roles.md", "---\naudience: administrator\ntype: concept\n---\n\n# Roles y permisos\n")
        self.assertEqual([], self.errors())

    def test_assets_are_ignored(self):
        self.write("assets/notes.md", "Sin cabecera.\n")
        self.assertEqual([], self.errors())

    def test_errors_of_several_pages_are_all_reported_in_path_order(self):
        self.write("user-guide/b.md", "# Publicar\n")
        self.write("user-guide/a.md", "# Publicar\n")
        errors = self.errors()
        self.assertEqual(2, len(errors), errors)
        self.assertTrue(errors[0].startswith("user-guide/a.md:"))
        self.assertTrue(errors[1].startswith("user-guide/b.md:"))

    def test_audience_home_and_news_pass(self):
        self.write("archivist/index.md", "---\naudience: archivist\ntype: audience\n---\n\n# Trabajar en el archivo\n")
        self.write("news.md", "---\ntype: news\n---\n\n# Novedades\n")
        self.assertEqual([], self.errors())

    def test_news_with_an_audience_fails(self):
        self.write("news.md", "---\naudience: archivist\ntype: news\n---\n\n# Novedades\n")
        self.assert_one_error("news.md", "audience")

    def test_audience_home_outside_index_fails(self):
        self.write("archivist.md", "---\naudience: archivist\ntype: audience\n---\n\n# Trabajar en el archivo\n")
        self.assert_one_error("archivist.md", "index.md")

    def test_repeated_field_fails(self):
        self.write("user-guide/publish.md", TASK.replace("type: task", "type: task\naudience: visitor"))
        self.assert_one_error("user-guide/publish.md", "audience", "dos veces")

    def test_empty_field_reports_it_empty(self):
        self.write("user-guide/publish.md", TASK.replace("type: task", "type:"))
        errors = self.errors()
        self.assertEqual(1, len(errors), errors)
        self.assertNotIn("None", errors[0])

    def test_header_with_trailing_spaces_bom_and_dots_passes(self):
        self.write("user-guide/publish.md", "\ufeff---  \naudience: archivist\ntype: task\n...\n\n# Publicar\n")
        self.assertEqual([], self.errors())

    def test_task_titles_with_pronouns_accents_and_punctuation_pass(self):
        for title in ("Darme de alta", "Ponerte al día", "Enviárselo al OPAC", "Publicar: lo básico", "Ir al catálogo",
                      "Publicar/despublicar una página", "**Publicar** una página"):
            with self.subTest(title=title):
                self.write("user-guide/publish.md", TASK.replace("Publicar una descripción", title))
                self.assertEqual([], self.errors())

    def test_heading_inside_a_code_block_is_not_the_title(self):
        self.write("user-guide/publish.md", "---\naudience: archivist\ntype: task\n---\n\n"
                   "````\n```\n# nada\n```\n# Instalar\n````\n")
        self.assert_one_error("user-guide/publish.md", "título")

    def test_underlined_title_is_checked(self):
        self.write("user-guide/publish.md", "---\naudience: archivist\ntype: task\n---\n\nPublicación\n===\n")
        self.assert_one_error("user-guide/publish.md", "Publicación", "infinitivo")
        self.write("user-guide/publish.md", "---\naudience: archivist\ntype: task\n---\n\nPublicar una página\n===\n")
        self.assertEqual([], self.errors())

    def test_hide_passes_with_known_values_only(self):
        self.write("news.md", "---\ntype: news\nhide: [navigation, toc]\n---\n\n# Novedades\n")
        self.assertEqual([], self.errors())
        self.write("news.md", "---\ntype: news\nhide: [footer]\n---\n\n# Novedades\n")
        self.assert_one_error("news.md", "hide")

    def test_page_not_in_utf8_is_reported(self):
        with open(os.path.join(self.docs, "publish.md"), "wb") as f:
            f.write(TASK.replace("ó", "o").encode("utf-8") + b"\xe1\n")
        self.assert_one_error("publish.md", "UTF-8")

    def test_field_named_with_a_list_is_reported(self):
        self.write("user-guide/publish.md", TASK.replace("type: task", "type: task\n? [a, b]\n: x"))
        self.assert_one_error("user-guide/publish.md", "cabecera")

    def test_missing_docs_folder_fails(self):
        with self.assertRaises(FileNotFoundError):
            check(os.path.join(self.docs, "missing"))


if __name__ == "__main__":
    unittest.main()
