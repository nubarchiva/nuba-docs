"""Tests for check_pages.py. Run from the repository root: python3 -m unittest discover -s tools"""
import contextlib
import io
import os
import tempfile
import unittest
from unittest import mock

from check_pages import check, main

TASK = "---\naudience: archivist\ntags: [Trabajar en el archivo]\ntype: task\n---\n\n# Publicar una descripción\n\nTexto.\n"


# The index of versions of a news page with the 2.26.18, as tools/write_news.py writes it.
NEWS_INDEX = ("<!-- versions:begin -->\n\nIr a una versión:\n\n- **2026**: [2.26.18](#2.26.18)\n\n"
              "<!-- versions:end -->\n\n")


class CheckPagesTest(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.docs = self.tmp.name
        self.limits = None
        self.write("index.md", "# Inicio\n")

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, path, text):
        full = os.path.join(self.docs, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as f:
            f.write(text)

    def errors(self):
        return check(self.docs, self.limits)[0]

    def warnings(self):
        return check(self.docs, self.limits)[1]

    def assert_one_warning(self, path, *fragments):
        self.assertEqual([], self.errors())
        warnings = self.warnings()
        self.assertEqual(1, len(warnings), warnings)
        self.assertTrue(warnings[0].startswith(path + ":"), warnings[0])
        for fragment in fragments:
            self.assertIn(fragment, warnings[0])

    def assert_one_error(self, path, *fragments):
        errors = self.errors()
        self.assertEqual(1, len(errors), errors)
        self.assertTrue(errors[0].startswith(path + ":"), errors[0])
        for fragment in fragments:
            self.assertIn(fragment, errors[0])

    def test_valid_pages_pass(self):
        self.write("user-guide/publish.md", TASK)
        self.write("user-guide/portal/index.md", "---\naudience: administrator\ntags: [Administrar]\ntype: area\n---\n\n# Portal\n")
        self.write("user-guide/roles.md", "---\naudience: administrator\ntags: [Administrar]\ntype: concept\nsince: 2.26.18\n---\n\n# Qué ve cada rol\n")
        self.write("user-guide/columns.md", "---\naudience: administrator\ntags: [Administrar]\ntype: reference\n---\n\n# Columnas de la hoja\n")
        self.write("user-guide/visit.md", "---\naudience: visitor\ntags: [Consultar el catálogo]\ntype: task\n---\n\n# Buscar en el catálogo\n")
        self.write("user-guide/nodes.md", "---\naudience: operator\ntags: [Mantener la instalación]\ntype: task\n---\n\n# Comprobar si cada nodo mide\n")
        self.assertEqual([], self.errors())

    def test_site_home_needs_no_header(self):
        self.assertEqual([], self.errors())

    def test_page_without_header_fails(self):
        self.write("user-guide/publish.md", "# Publicar una descripción\n")
        self.assert_one_error("user-guide/publish.md", "cabecera")

    def test_unclosed_header_fails(self):
        self.write("user-guide/publish.md", "---\naudience: archivist\ntags: [Trabajar en el archivo]\ntype: task\n\n# Publicar\n")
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
        self.write("user-guide/portal.md", "---\naudience: administrator\ntags: [Administrar]\ntype: area\n---\n\n# Portal\n")
        self.assert_one_error("user-guide/portal.md", "index.md")

    def test_index_that_is_not_an_area_fails(self):
        self.write("user-guide/portal/index.md", "---\naudience: administrator\ntags: [Administrar]\ntype: task\n---\n\n# Mantener el portal\n")
        self.assert_one_error("user-guide/portal/index.md", "area")

    def test_task_titled_with_a_noun_fails(self):
        self.write("user-guide/publish.md", TASK.replace("# Publicar una descripción", "# Publicación en el OPAC"))
        self.assert_one_error("user-guide/publish.md", "Publicación", "infinitivo")

    def test_task_titled_with_an_infinitive_and_a_pronoun_passes(self):
        self.write("user-guide/publish.md", TASK.replace("# Publicar una descripción", "# Darse de alta"))
        self.assertEqual([], self.errors())

    def test_task_without_title_fails(self):
        self.write("user-guide/publish.md", "---\naudience: archivist\ntags: [Trabajar en el archivo]\ntype: task\n---\n\nTexto sin título.\n")
        self.assert_one_error("user-guide/publish.md", "título")

    def test_concept_titled_with_a_noun_passes(self):
        self.write("user-guide/roles.md", "---\naudience: administrator\ntags: [Administrar]\ntype: concept\n---\n\n# Roles y permisos\n")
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
        self.write("archivist/index.md", "---\naudience: archivist\ntags: [Trabajar en el archivo]\ntype: audience\n---\n\n# Trabajar en el archivo\n")
        self.write("news.md", "---\ntype: news\n---\n\n# Novedades\n")
        self.assertEqual([], self.errors())

    def test_news_in_the_index_of_its_folder_passes(self):
        self.write("news/index.md", "---\ntype: news\nhide: [navigation, toc]\n---\n\n# Novedades\n")
        self.assertEqual([], self.errors())

    def test_news_of_a_module_in_its_folder_passes(self):
        self.write("news/diffusion-portal.md", "---\ntype: news\nhide: [navigation, toc]\n---\n\n# Novedades del portal\n")
        self.assertEqual([], self.errors())

    def test_news_entries_with_their_fixed_address_pass(self):
        self.write("news/index.md", "---\ntype: news\n---\n\n# Novedades\n\n" + NEWS_INDEX + "## 2.26.18 · 3 de "
                   "diciembre de 2026 { #2.26.18 }\n\n### Añadido\n\n- Algo.\n")
        self.assertEqual([], self.errors())

    def test_urgent_correction_is_not_the_version_it_corrects(self):
        entry = "## 2.26.18{0} · 3 de diciembre de 2026 {{ #2.26.18{0} }}\n\n- Algo.\n\n"
        self.write("news/index.md", "---\ntype: news\n---\n\n# Novedades\n\n" + NEWS_INDEX.replace(
            "[2.26.18](", "[2.26.18.1](#2.26.18.1) · [2.26.18](") + entry.format(".1") + entry.format(""))
        self.assertEqual([], self.errors())

    def test_news_entry_without_its_fixed_address_fails(self):
        # The changelog of each installation links to news/#2.26.18: an entry without it leaves that link dead.
        self.write("news/index.md", "---\ntype: news\n---\n\n# Novedades\n\n## 2.26.18 · 3 de diciembre de 2026\n")
        self.assert_one_error("news/index.md", "2.26.18", "{ #2.26.18 }")

    def test_news_entry_with_its_address_without_spaces_passes(self):
        self.write("news/index.md", "---\ntype: news\n---\n\n# Novedades\n\n" + NEWS_INDEX + "## 2.26.18 · 3 de "
                   "diciembre de 2026 {#2.26.18}\n")
        self.assertEqual([], self.errors())

    def test_news_entry_titled_another_way_without_its_address_fails(self):
        self.write("news/index.md", "---\ntype: news\n---\n\n# Novedades\n\n## 2.26.19\n\n## 2.26.18 - 3 de "
                   "diciembre\n")
        errors = self.errors()
        self.assertEqual(2, len(errors), errors)
        self.assertIn("2.26.19", errors[0])
        self.assertIn("2.26.18", errors[1])

    def test_news_entry_written_twice_fails(self):
        entry = "## 2.26.18 · 3 de diciembre de 2026 { #2.26.18 }\n\n- Algo.\n\n"
        self.write("news/index.md", "---\ntype: news\n---\n\n# Novedades\n\n" + NEWS_INDEX + entry + entry)
        self.assert_one_error("news/index.md", "2.26.18", "dos veces")

    def test_news_entry_with_the_address_of_another_version_fails(self):
        self.write("news/diffusion-portal.md", "---\ntype: news\n---\n\n# Novedades\n\n## 1.1.6 · 3 de diciembre de "
                   "2026 { #1.1.5 }\n")
        self.assert_one_error("news/diffusion-portal.md", "1.1.6", "{ #1.1.6 }")

    def test_news_index_that_leads_to_every_version_passes(self):
        self.write("news/index.md", "---\ntype: news\n---\n\n# Novedades\n\n<!-- versions:begin -->\n\nIr a una "
                   "versión:\n\n- **2026**: [2.26.18](#2.26.18)\n\n<!-- versions:end -->\n\n## 2.26.18 · 3 de "
                   "diciembre de 2026 { #2.26.18 }\n")
        self.assertEqual([], self.errors())

    def test_news_without_its_index_fails(self):
        # Without it, whoever reads has to scroll the whole page to reach an older version.
        self.write("news/index.md", "---\ntype: news\n---\n\n# Novedades\n\n## 2.26.18 · 3 de diciembre de 2026 "
                   "{ #2.26.18 }\n")
        self.assert_one_error("news/index.md", "índice", "versions:begin")

    def test_news_index_without_its_end_mark_fails(self):
        self.write("news/index.md", "---\ntype: news\n---\n\n# Novedades\n\n"
                   + NEWS_INDEX.replace("<!-- versions:end -->", "") + "## 2.26.18 · 3 de diciembre de 2026 { #2.26.18 }\n")
        self.assert_one_error("news/index.md", "índice", "versions:end")

    def test_news_index_without_a_version_fails(self):
        # An entry written by hand after the index: whoever reads would not find it without scrolling the whole page.
        self.write("news/index.md", "---\ntype: news\n---\n\n# Novedades\n\n<!-- versions:begin -->\n\nIr a una "
                   "versión:\n\n- **2026**: [2.26.18](#2.26.18)\n\n<!-- versions:end -->\n\n## 2.26.19 · 9 de "
                   "diciembre de 2026 { #2.26.19 }\n\n## 2.26.18 · 3 de diciembre de 2026 { #2.26.18 }\n")
        self.assert_one_error("news/index.md", "2.26.19", "índice")

    def test_news_in_the_index_of_another_folder_fails(self):
        self.write("archivist/index.md", "---\ntype: news\n---\n\n# Novedades\n")
        self.assert_one_error("archivist/index.md", "portada")

    def test_news_with_an_audience_fails(self):
        self.write("news.md", "---\naudience: archivist\ntype: news\n---\n\n# Novedades\n")
        self.assert_one_error("news.md", "audience")

    def test_audience_home_outside_index_fails(self):
        self.write("archivist.md", "---\naudience: archivist\ntags: [Trabajar en el archivo]\ntype: audience\n---\n\n# Trabajar en el archivo\n")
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
        self.write("user-guide/publish.md", "\ufeff---  \naudience: archivist\ntags: [Trabajar en el archivo]\ntype: task\n...\n\n# Publicar\n")
        self.assertEqual([], self.errors())

    def test_task_titles_with_pronouns_accents_and_punctuation_pass(self):
        for title in ("Darme de alta", "Ponerte al día", "Enviárselo al OPAC", "Publicar: lo básico", "Ir al catálogo",
                      "Publicar/despublicar una página", "**Publicar** una página"):
            with self.subTest(title=title):
                self.write("user-guide/publish.md", TASK.replace("Publicar una descripción", title))
                self.assertEqual([], self.errors())

    def test_heading_inside_a_code_block_is_not_the_title(self):
        self.write("user-guide/publish.md", "---\naudience: archivist\ntags: [Trabajar en el archivo]\ntype: task\n---\n\n"
                   "````\n```\n# nada\n```\n# Instalar\n````\n")
        self.assert_one_error("user-guide/publish.md", "título")

    def test_underlined_title_is_checked(self):
        self.write("user-guide/publish.md", "---\naudience: archivist\ntags: [Trabajar en el archivo]\ntype: task\n---\n\nPublicación\n===\n")
        self.assert_one_error("user-guide/publish.md", "Publicación", "infinitivo")
        self.write("user-guide/publish.md", "---\naudience: archivist\ntags: [Trabajar en el archivo]\ntype: task\n---\n\nPublicar una página\n===\n")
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

    # The tab of each reader, in «tags»

    def test_page_without_tags_names_the_tab_it_needs(self):
        self.write("user-guide/publish.md", TASK.replace("tags: [Trabajar en el archivo]\n", ""))
        self.assert_one_error("user-guide/publish.md", "tags", "Trabajar en el archivo")

    def test_tags_of_another_reader_name_the_tab_it_needs(self):
        self.write("user-guide/publish.md", TASK.replace("Trabajar en el archivo", "Administrar"))
        self.assert_one_error("user-guide/publish.md", "Administrar", "Trabajar en el archivo")

    def test_tags_with_two_tabs_fail(self):
        self.write("user-guide/publish.md", TASK.replace("[Trabajar en el archivo]",
                                                          "[Trabajar en el archivo, Administrar]"))
        self.assert_one_error("user-guide/publish.md", "tags")

    def test_tags_as_text_fail(self):
        self.write("user-guide/publish.md", TASK.replace("[Trabajar en el archivo]", "Trabajar en el archivo"))
        self.assert_one_error("user-guide/publish.md", "tags")

    def test_tags_in_block_style_pass(self):
        self.write("user-guide/publish.md", TASK.replace("[Trabajar en el archivo]", "\n  - Trabajar en el archivo"))
        self.assertEqual([], self.errors())

    def test_news_with_tags_fails(self):
        self.write("news.md", "---\ntype: news\ntags: [Trabajar en el archivo]\n---\n\n# Novedades\n")
        self.assert_one_error("news.md", "tags")

    # The 600 words of a page

    def test_page_of_600_words_passes(self):
        self.write("user-guide/publish.md", TASK.replace("Texto.", words(600 - 4)))
        self.assertEqual([], self.errors())

    def test_page_over_600_words_fails(self):
        self.write("user-guide/publish.md", TASK.replace("Texto.", words(600 - 3)))
        self.assert_one_error("user-guide/publish.md", "601 palabras", "600")

    def test_words_are_counted_between_spaces_like_wc(self):
        self.write("user-guide/publish.md", TASK.replace("Texto.", "uno\tdos\n\ntres - **cuatro**, «cinco» " * 120))
        self.assert_one_error("user-guide/publish.md", "724 palabras")

    def test_header_does_not_count_as_words(self):
        self.write("user-guide/publish.md", TASK.replace("type: task", "type: task\n# " + words(700)))
        self.assertEqual([], self.errors())

    def test_news_has_no_word_limit(self):
        self.write("news.md", "---\ntype: news\n---\n\n# Novedades\n\n" + words(900))
        self.assertEqual([], self.errors())

    def test_page_listed_in_limits_may_pass_600_words(self):
        self.write("user-guide/publish.md", TASK.replace("Texto.", words(700)))
        self.write_limits("words:\n  user-guide/publish.md: Se funde con otra página\n")
        self.assertEqual([], self.errors())

    def test_page_listed_in_limits_that_already_fits_only_warns(self):
        self.write("user-guide/publish.md", TASK)
        self.write_limits("words:\n  user-guide/publish.md: Se funde con otra página\n")
        self.assert_one_warning("user-guide/publish.md", "ya cumple", "tools/limits.yml")

    def test_missing_page_listed_in_limits_only_warns(self):
        self.write_limits("words:\n  user-guide/gone.md: Se funde con otra página\n")
        self.assert_one_warning("user-guide/gone.md", "no existe", "tools/limits.yml")

    def test_page_over_600_words_fails_beside_a_stale_exception(self):
        self.write("user-guide/publish.md", TASK.replace("Texto.", words(700)))
        self.write("user-guide/other.md", TASK)
        self.write_limits("words:\n  user-guide/other.md: Se funde con otra página\n")
        self.assert_one_error("user-guide/publish.md", "704 palabras")
        self.assertEqual(1, len(self.warnings()), self.warnings())

    # The eight tasks of a home page

    def test_home_with_eight_tasks_passes(self):
        self.write_tasks("portal", 8)
        self.write_home("portal/index.md", links("sub/task{}.md", 8))
        self.assertEqual([], self.errors())

    def test_home_with_nine_tasks_fails(self):
        self.write_tasks("portal", 9)
        self.write_home("portal/index.md", links("sub/task{}.md", 9))
        self.assert_one_error("portal/index.md", "9 tareas", "ocho")

    def test_home_counts_each_task_once_and_ignores_anchors(self):
        self.write_tasks("portal", 9)
        self.write_home("portal/index.md", links("sub/task{}.md", 8) + "\n[otra vez](sub/task0.md#antes)\n"
                        "[y otra](./sub/task1.md \"Título\")\n[y otra más](<sub/task2.md>)\n")
        self.assertEqual([], self.errors())

    def test_home_counts_only_tasks_of_its_folder(self):
        self.write_tasks("portal", 3)
        self.write_tasks("other", 9)
        self.write("portal/roles.md", "---\naudience: administrator\ntags: [Administrar]\ntype: concept\n---\n\n# Roles\n")
        self.write_home("portal/index.md", links("sub/task{}.md", 3) + links("../other/sub/task{}.md", 9)
                        + "[Roles](roles.md)\n[Fuera](https://example.org/task.md)\n[No está](sub/missing.md)\n")
        self.assertEqual([], self.errors())

    def test_links_inside_code_blocks_are_not_counted(self):
        self.write_tasks("portal", 9)
        self.write_home("portal/index.md", links("sub/task{}.md", 8) + "```\n[Nueve](sub/task8.md)\n```\n")
        self.assertEqual([], self.errors())

    def test_reference_links_are_counted(self):
        self.write_tasks("portal", 9)
        self.write_home("portal/index.md", links("sub/task{}.md", 8) + "[Nueve][n]\n\n[n]: sub/task8.md\n")
        self.assert_one_error("portal/index.md", "9 tareas")

    def test_audience_home_has_the_same_limit(self):
        self.write_tasks("archivist", 9)
        self.write("archivist/index.md", "---\naudience: archivist\ntags: [Trabajar en el archivo]\ntype: audience\n"
                   "---\n\n# Trabajar en el archivo\n\n" + links("sub/task{}.md", 9))
        self.assert_one_error("archivist/index.md", "9 tareas")

    def test_home_listed_in_limits_may_pass_eight_tasks(self):
        self.write_tasks("portal", 9)
        self.write_home("portal/index.md", links("sub/task{}.md", 9))
        self.write_limits("tasks:\n  portal/index.md: Se funde en otra iteración\n")
        self.assertEqual([], self.errors())

    def test_home_listed_in_limits_that_already_fits_only_warns(self):
        self.write_tasks("portal", 2)
        self.write_home("portal/index.md", links("sub/task{}.md", 2))
        self.write_limits("tasks:\n  portal/index.md: Se funde en otra iteración\n")
        self.assert_one_warning("portal/index.md", "ya cumple", "tools/limits.yml")

    def test_stale_exception_is_printed_as_a_warning_and_the_build_goes_on(self):
        self.write("user-guide/publish.md", TASK)
        self.write_limits("words:\n  user-guide/publish.md: Se funde con otra página\n")
        out, err = io.StringIO(), io.StringIO()
        with mock.patch.dict(os.environ, {"GITHUB_ACTIONS": "true"}), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = main(["check_pages.py", self.docs, "--limits", self.limits])
        self.assertEqual(0, code)
        self.assertIn(f"aviso: {self.docs}/user-guide/publish.md: ya cumple", err.getvalue())
        self.assertIn("::warning file=tools/limits.yml::", out.getvalue())

    def test_page_over_a_limit_still_stops_the_build(self):
        self.write("user-guide/publish.md", TASK.replace("Texto.", words(700)))
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(1, main(["check_pages.py", self.docs]))

    def test_limits_with_an_unknown_list_are_rejected(self):
        self.write_limits("lines:\n  user-guide/publish.md: Motivo\n")
        with self.assertRaises(ValueError):
            self.errors()

    def test_limits_without_a_reason_are_rejected(self):
        self.write_limits("words:\n  user-guide/publish.md:\n")
        with self.assertRaises(ValueError):
            self.errors()

    def test_empty_limits_file_passes(self):
        self.write_limits("# Sin excepciones\n")
        self.assertEqual([], self.errors())

    def write_limits(self, text):
        self.limits = os.path.join(self.tmp.name, "limits.yml")
        with open(self.limits, "w", encoding="utf-8") as f:
            f.write(text)

    def write_tasks(self, folder, count):
        for i in range(count):
            self.write(f"{folder}/sub/task{i}.md", "---\naudience: administrator\ntags: [Administrar]\ntype: task\n"
                       f"---\n\n# Publicar la página {i}\n")

    def write_home(self, path, body):
        self.write(path, "---\naudience: administrator\ntags: [Administrar]\ntype: area\n---\n\n# Portal\n\n" + body)


def words(count):
    return " ".join(["palabra"] * count)


def links(pattern, count):
    return "".join(f"- [Tarea {i}]({pattern.format(i)})\n" for i in range(count))


if __name__ == "__main__":
    unittest.main()
