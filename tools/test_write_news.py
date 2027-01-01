"""Tests for write_news.py. Run from the repository root: python3 -m unittest discover -s tools"""
import io
import os
import re
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout

from write_news import (Guide, NewsError, PORTAL_AREAS, PRODUCT_AREAS, area_of, grouped, institution_items, main,
                        news_entry, strip_keys, unlinked_areas, unlinked_items, unplaced_items, with_area_links,
                        with_index, write_news)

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

    def test_trailing_keys_separated_only_by_spaces_go(self):
        self.assertEqual("- Una cosa.\n", strip_keys("- Una cosa. ABC-10788 ABC-10795\n"))
        self.assertEqual("- Una cosa.\n- Otra.\n", strip_keys("- Una cosa. ABC-10788\n  ABC-10795\n- Otra.\n"))

    def test_word_like_a_key_before_keys_separated_by_spaces_stays(self):
        self.assertEqual("- Se convierten a MPEG-4\n", strip_keys("- Se convierten a MPEG-4 ABC-10900\n"))
        self.assertEqual("- Admiten JPEG-2000\n- Otra.\n", strip_keys("- Admiten JPEG-2000\n  ABC-10900\n- Otra.\n"))
        self.assertEqual("- Una cosa.\n", strip_keys("- Una cosa. ABC-1, OPS-2\n"))

    def test_technical_name_just_before_the_keys_stays_and_the_keys_go(self):
        self.assertEqual("- Sale en UTF-8\n", strip_keys("- Sale en UTF-8 ABC-10900\n"))
        self.assertEqual("- Sale en ISO-8601\n", strip_keys("- Sale en ISO-8601, ABC-1 ABC-2\n"))
        self.assertEqual("- Con SHA-256\n- Otra.\n", strip_keys("- Con SHA-256\n  ABC-1\n- Otra.\n"))

    def test_key_alone_on_its_line_takes_the_line(self):
        self.assertEqual("- Una cosa que\n  sigue.\n- Otra.\n",
                         strip_keys("- Una cosa que\n  sigue.\n  ABC-10639\n- Otra.\n"))

    def test_lines_keep_their_layout(self):
        text = "- Primera línea larga\n  y segunda. ABC-1\n"
        self.assertEqual("- Primera línea larga\n  y segunda.\n", strip_keys(text))

    def test_technical_names_that_look_like_keys_stay(self):
        text = "- Texto en UTF-8 e ISO-8859-1, con CVE-2026-1234. ABC-1\n"
        self.assertEqual("- Texto en UTF-8 e ISO-8859-1, con CVE-2026-1234.\n", strip_keys(text))


class UrgentCorrectionTest(unittest.TestCase):
    """A correction of a published version, 2.26.18.1: the changelog of its installation links to news/#2.26.18.1."""

    CORRECTED = CHANGELOG.replace("## 2.26.18 - 2026-12-03", "## 2.26.18.1 - 2026-12-05\n\n### Corregido\n\n"
                                  "- Lo urgente. ABC-10800\n\n## 2.26.18 - 2026-12-03")

    def run_main(self, changelog, version, page):
        with tempfile.TemporaryDirectory() as folder:
            paths = [os.path.join(folder, name) for name in ("CHANGELOG.md", "index.md", "mkdocs.yml")]
            for path, text in zip(paths, (changelog, page, "nav:\n")):
                with open(path, "w", encoding="utf-8") as f:
                    f.write(text)
            out, err = io.StringIO(), io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                code = main(["write_news.py", "--changelog", paths[0], "--version", version, "--page", paths[1],
                             "--guide", paths[2]])
            with open(paths[1], encoding="utf-8") as f:
                return code, err.getvalue(), f.read()

    def test_it_has_its_own_entry_and_address_over_the_version_it_corrects(self):
        _, _, page = self.run_main(self.CORRECTED, "2.26.18", PAGE)
        code, _, page = self.run_main(self.CORRECTED, "2.26.18.1", page)
        self.assertEqual(code, 0)
        self.assertIn("- **2026**: [2.26.18.1](#2.26.18.1) · [2.26.18](#2.26.18)\n", page)
        self.assertIn("## 2.26.18.1 · 5 de diciembre de 2026 { #2.26.18.1 }\n\n### Corregido\n", page)
        self.assertLess(page.index("## 2.26.18.1 ·"), page.index("## 2.26.18 ·"))
        self.assertEqual(page.count("Lo urgente."), 1)

    def test_the_corrected_version_is_still_written_when_the_correction_is_there(self):
        _, _, page = self.run_main(self.CORRECTED, "2.26.18.1", PAGE)
        code, _, page = self.run_main(self.CORRECTED, "2.26.18", page)
        self.assertEqual(code, 0)
        self.assertLess(page.index("## 2.26.18.1 ·"), page.index("## 2.26.18 ·"))

    def test_without_its_section_nothing_is_written_and_it_says_what_to_write_by_hand(self):
        code, err, page = self.run_main(CHANGELOG, "2.26.18.1", PAGE)
        self.assertEqual((code, page), (1, PAGE))
        self.assertIn("{ #2.26.18.1 }", err)
        self.assertIn("Corrección urgente de la [2.26.18](#2.26.18).", err)

    def test_with_only_what_is_left_out_nothing_is_written_either(self):
        code, err, page = self.run_main(self.CORRECTED.replace("### Corregido\n\n- Lo urgente", "### Seguridad\n\n"
                                                               "- Lo urgente"), "2.26.18.1", PAGE)
        self.assertEqual((code, page), (1, PAGE))
        self.assertIn("no queda nada que publicar", err)
        self.assertNotIn("Lo urgente", err)


class NewsEntryTest(unittest.TestCase):

    def test_entry_has_the_date_in_spanish_and_its_sections_in_order(self):
        entry = news_entry(CHANGELOG, "2.26.18")
        self.assertTrue(entry.startswith("## 2.26.18 · 3 de diciembre de 2026 { #2.26.18 }\n\n### Añadido\n\n"), entry)
        self.assertLess(entry.index("### Añadido"), entry.index("### Corregido"))
        self.assertIn("- Una cosa nueva que ocupa\n  dos líneas.\n", entry)
        self.assertIn("- Una con la clave sola en su línea, que sigue en la de\n  abajo.\n- Claves", entry)
        self.assertIn("- Un vídeo MP4 en UTF-8 ya no falla.\n", entry)
        self.assertNotIn("ABC-", entry)
        self.assertNotIn("Lo de la anterior", entry)
        self.assertNotIn("presentación", entry)
        self.assertTrue(entry.endswith("- Un vídeo MP4 en UTF-8 ya no falla.\n"), entry)

    def test_last_version_of_the_changelog_ends_at_the_end(self):
        self.assertEqual("## 2.26.17 · 22 de noviembre de 2026 { #2.26.17 }\n\n### Añadido\n\n- Lo de la anterior.\n",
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

    def test_entry_has_a_fixed_address_that_is_its_version(self):
        # The changelog of each installation links to news/#2.26.18: the address does not depend on the date.
        heading = news_entry(CHANGELOG, "2.26.18").splitlines()[0]
        self.assertTrue(heading.endswith(" { #2.26.18 }"), heading)
        self.assertEqual(news_entry(CHANGELOG.replace("2026-12-03", "2026-12-04"), "2.26.18").splitlines()[0],
                         "## 2.26.18 · 4 de diciembre de 2026 { #2.26.18 }")

    def test_items_for_all_the_institutions_are_left_out(self):
        changelog = CHANGELOG.replace("### Corregido\n\n", "### Corregido\n\n- Quien mantiene las plantillas para "
                                      "todas las instituciones las abre. ABC-5\n")
        entry = news_entry(changelog, "2.26.18")
        self.assertNotIn("todas las instituciones", entry)
        self.assertIn("### Corregido\n\n- Un vídeo MP4 en UTF-8 ya no falla.\n", entry)

    def test_item_about_each_institution_stays(self):
        # «única en cada institución» holds as well with one institution.
        changelog = CHANGELOG.replace("### Corregido\n\n", "### Corregido\n\n- La abreviatura es única en cada "
                                      "institución. ABC-6\n")
        self.assertIn("- La abreviatura es única en cada institución.\n", news_entry(changelog, "2.26.18"))

    def test_institutions_split_between_two_lines_are_left_out(self):
        # The changelogs are cut at 120 columns, so the words may fall on two lines.
        changelog = CHANGELOG.replace("### Corregido\n\n", "### Corregido\n\n- Con varias\n  instituciones, algo. "
                                      "ABC-8\n- En una instalación con\n  instituciones, otra. ABC-9\n- Para todas "
                                      "las\n  instituciones. ABC-10\n")
        entry = news_entry(changelog, "2.26.18")
        self.assertNotIn("instituciones", entry)
        self.assertEqual(3, len(institution_items(changelog, "2.26.18")))

    def test_version_with_nothing_to_publish_gives_only_its_title(self):
        # cs-version guide sees an entry that is only a title and takes the guide to main without it.
        changelog = "## 1.2.0 - 2026-12-20\n\n### Seguridad\n\n- Algo. ABC-1\n\n### Añadido\n\n- Con varias " \
                    "instituciones, algo. ABC-2\n"
        self.assertEqual("## 1.2.0 · 20 de diciembre de 2026 { #1.2.0 }\n\n\n", news_entry(changelog, "1.2.0"))

    def test_last_item_left_out_keeps_the_blank_line_before_the_next_subsection(self):
        changelog = CHANGELOG.replace("  ABC-10657\n", "  ABC-10657\n- Con varias instituciones, algo. ABC-7\n")
        self.assertIn("- Claves partidas entre líneas.\n\n### Corregido", news_entry(changelog, "2.26.18"))

    def test_blank_line_between_items_of_a_subsection_goes(self):
        # A blank line inside a list makes Markdown space all its items apart, unlike the other subsections.
        changelog = CHANGELOG.replace("- Otra con dos claves.", "\n- Otra con dos claves.")
        self.assertIn("  dos líneas.\n- Otra con dos claves.\n", news_entry(changelog, "2.26.18"))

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

    def test_entry_is_written_with_keys_separated_by_spaces(self):
        changelog = CHANGELOG.replace("- Un vídeo MP4", "- Un vídeo MP4 ABC-10788 ABC-10795\n- Otro vídeo MP4")
        self.assertNotIn("ABC-", news_entry(changelog, "2.26.18"))

    def test_key_of_another_project_also_fails(self):
        changelog = CHANGELOG.replace("- Un vídeo MP4", "- Como en OPS-12, un vídeo MP4")
        with self.assertRaises(NewsError) as raised:
            news_entry(changelog, "2.26.18")
        self.assertIn("OPS-12", str(raised.exception))


class AreaTest(unittest.TestCase):
    """Each line of the changelog goes under the area of the guide it is about, by the words that name its screen."""

    def assert_area(self, area, line, areas=PRODUCT_AREAS):
        self.assertEqual(area, area_of(line, areas), line)

    def test_lines_go_to_the_area_that_names_their_screen(self):
        self.assert_area("Digitalizaciones", "- En el gestor de digitalizaciones, «Regenerar miniatura» rehace la suya.")
        self.assert_area("Digitalizaciones", "- Con Poppler instalado en el servidor, tienen miniatura más PDF.")
        self.assert_area("Importación y exportación", "- La importación por hoja de cálculo admite hojas .xlsx.")
        self.assert_area("Usuarios y auditoría", "- La ficha de un usuario de Administración dice su fecha de alta.")
        self.assert_area("Mi perfil", "- «Cambiar mi contraseña», en el menú, pide la contraseña actual.")
        self.assert_area("Autoridades", "- Una autoridad sin descripciones se puede eliminar.")
        self.assert_area("Publicación en el OPAC", "- En la ficha de una descripción, quien puede editarla ve si la "
                         "encuentra quien visita el catálogo público.")

    def test_words_split_between_lines_count(self):
        self.assert_area("Digitalizaciones", "- Se lanza desde el gestor de\n  digitalizaciones.")

    def test_area_named_first_wins_and_description_last(self):
        # A line of the changelog starts by where the change is seen. «Descripción» is named in lines of most areas.
        self.assert_area("Importación y exportación", "- Volver a importar una hoja con las digitalizaciones.")
        self.assert_area("Ingresos", "- Una remisión importa sus descripciones con su propio origen.")
        self.assert_area("Ingresos", "- Al terminar «Crear descripciones» en una remisión, se ve el resultado.")
        self.assert_area("Digitalizaciones", "- «Regenerar miniaturas» deja descargar la lista en un CSV.")
        self.assert_area("Digitalizaciones", "- «Regenerar miniaturas» deja descargar un CSV con una celda por fichero.")
        self.assert_area("Digitalizaciones", "- Con un componente propio, junto al importador, una miniatura.")
        self.assert_area("Páginas del portal", "- Las entradas del portal salen en la administración: «Plantillas de "
                         "página» e «Imágenes y vídeos del portal».", PORTAL_AREAS)

    def test_line_without_area_has_none(self):
        self.assertIsNone(area_of("- Una cosa nueva.", PRODUCT_AREAS))

    def test_line_about_the_whole_application_goes_to_the_other_changes_on_purpose(self):
        # Not as an area of its own: whoever reads would find two places for what is not of one area.
        self.assert_area("Otros cambios", "- En los diálogos que piden confirmar, como exportar a PDF, algo.")
        text, unplaced = grouped("### Cambiado\n\n- En los diálogos, algo.\n- Una cosa nueva.\n", PRODUCT_AREAS)
        self.assertEqual("### Cambiado\n\n#### Otros cambios\n\n- En los diálogos, algo.\n- Una cosa nueva.\n", text)
        self.assertEqual(["Una cosa nueva."], unplaced)

    def test_lines_of_2_26_19_left_in_the_other_changes_go_to_their_area(self):
        self.assert_area("Consultar el catálogo", "- Las facetas, el cuadro de clasificación y lo demás que se carga "
                         "después de la página ya no dan «Error de aplicación» cuando su petición llega sin la cookie.")
        self.assert_area("Consultar el catálogo", "- En los resultados y en la búsqueda avanzada, en el móvil, los "
                         "botones «Filtrar», «Menú contenido» y «Menú archivos» se leen.")

    def test_portal_lines_of_1_1_7_left_in_the_other_changes_go_to_their_area(self):
        for area, line in (
                ("Editor de páginas", "- Una fila que pasa de 12, escrita a mano en «Editar YAML», sale marcada en el "
                                      "lienzo con un aviso."),
                ("Bloques", "- Una altura o un tiempo escritos a mano se conservan como «Personalizada», sin redondear."),
                ("Bloques", "- Las tres formas se detienen con el ratón encima o con el foco dentro, dejan de pasar "
                            "solas al usarlas."),
                ("Bloques", "- En el portal, una «Imagen con pie» con «Nada» al pulsarla ya no es un enlace para el "
                            "teclado."),
                ("Bloques", "- En «Visual», el sitio de esa colección en la página lleva una marca con lo que le "
                            "falta."),
                ("Bloques", "- En «Visual», pulsar el título o una imagen del carrusel lleva a su opción."),
                ("Editor de páginas", "- Los botones «Más acciones» de cada sección, fila y columna del lienzo son tres "
                                      "puntos sin recuadro."),
                ("Editor de páginas", "- El diálogo de quitar algo con contenido dice que se recupera con «Deshacer»."),
                ("Editor de páginas", "- Dividir una columna cuyo ancho solo está escrito para el móvil reparte ese "
                                      "ancho.")):
            self.assert_area(area, line, PORTAL_AREAS)

    def test_lines_about_the_whole_application_go_to_the_other_changes_without_being_pending(self):
        for line in ("- En el móvil, las páginas sin barra de menú, como la entrada, enseñan la cabecera.",
                     "- En Administración, las opciones de cada bloque van por orden alfabético.",
                     "- En Administración, «Descargar ficheros de Log» ya no lista los enlaces rotos.",
                     "- La cabecera del aspecto por defecto sale siempre como se rehízo en 2.26.17.",
                     "- En Administración, un bloque del que no puedes abrir ninguna opción ya no sale.",
                     "- El pie ya no lleva los sellos de conformidad WAI-AA y XHTML 1.0.",
                     "- En los formularios que se abren en un diálogo, el tabulador recorre los botones en orden.",
                     "- En Variables de configuración, «Restaurar valor por defecto» escribe su valor sin corchetes.",
                     "- Quien recorre la aplicación con el teclado ve dónde está: un contorno bien visible."):
            self.assert_area("Otros cambios", line)
        _, unplaced = grouped("### Corregido\n\n- El pie ya no lleva los sellos.\n", PRODUCT_AREAS)
        self.assertEqual([], unplaced)

    def test_administration_alone_is_not_the_whole_application(self):
        # Its menu holds several areas of the guide: a line that names only one of its screens is left pending.
        self.assertIsNone(area_of("- En Administración, «Añadir archivo» pide el código del archivo.", PRODUCT_AREAS))
        # Nor is the focus: whatever has it is of one area.
        self.assertIsNone(area_of("- Las acciones de cada nodo del árbol de entidades se ven también con el foco.",
                                  PRODUCT_AREAS))

    def test_words_of_the_whole_application_count_only_without_an_area(self):
        self.assert_area("Importación y exportación", "- En Administración, «Hojas de cálculo plantilla» avisa antes.")
        self.assert_area("Usuarios y auditoría", "- En el móvil, la ficha de un usuario se lee entera.")

    def test_areas_of_the_product_are_those_of_the_guide_in_its_order(self):
        # The names come from the sidebar of the guide: if an area changes its name or its place there, so must this.
        with open(os.path.join(os.path.dirname(__file__), "..", "mkdocs.yml"), encoding="utf-8") as f:
            sections = re.findall(r"^ +- ([^:\n]+):\s*$", f.read(), re.MULTILINE)
        areas = [name for name in PRODUCT_AREAS.words if name != "Otros cambios"]
        self.assertEqual(areas, [name for name in sections if name in areas])
        self.assertEqual("Otros cambios", list(PRODUCT_AREAS.words)[-1])

    def test_portal_has_its_own_areas(self):
        self.assert_area("Editor de páginas", "- En el editor, quitar un bloque pregunta antes.", PORTAL_AREAS)
        self.assert_area("Bloques", "- Con dos bloques «Fondos y colecciones», cada uno abre su visor.", PORTAL_AREAS)
        self.assert_area("Plantillas", "- «Ver» una plantilla antes de elegirla.", PORTAL_AREAS)


class GroupedTest(unittest.TestCase):

    def test_items_go_under_their_area_in_the_order_of_the_guide(self):
        subsection = ("### Añadido\n\n- El gestor de digitalizaciones abre antes.\n- La importación admite .xlsx.\n"
                      "- Una cosa nueva.\n- Una miniatura\n  partida.\n- La ficha de un usuario dice su alta.\n\n")
        text, unplaced = grouped(subsection, PRODUCT_AREAS)
        self.assertEqual("### Añadido\n\n"
                         "#### Digitalizaciones\n\n- El gestor de digitalizaciones abre antes.\n- Una miniatura\n"
                         "  partida.\n\n"
                         "#### Usuarios y auditoría\n\n- La ficha de un usuario dice su alta.\n\n"
                         "#### Importación y exportación\n\n- La importación admite .xlsx.\n\n"
                         "#### Otros cambios\n\n- Una cosa nueva.\n\n", text)
        self.assertEqual(["Una cosa nueva."], unplaced)

    def test_last_subsection_keeps_its_end(self):
        text, _ = grouped("### Corregido\n\n- Una miniatura.\n", PRODUCT_AREAS)
        self.assertEqual("### Corregido\n\n#### Digitalizaciones\n\n- Una miniatura.\n", text)

    def test_every_line_stays_as_it_is(self):
        subsection = "### Cambiado\n\n- Una miniatura con `ffmpeg` y\n  «Regenerar».\n- Otra [enlace](../a.md).\n"
        text, _ = grouped(subsection, PRODUCT_AREAS)
        for line in subsection.splitlines()[2:]:
            self.assertIn(line + "\n", text)


class GroupedEntryTest(unittest.TestCase):

    def test_entry_with_areas_groups_each_subsection(self):
        changelog = CHANGELOG.replace("- Otra con dos claves.", "- Otra sobre miniaturas.")
        entry = news_entry(changelog, "2.26.18", PRODUCT_AREAS)
        self.assertIn("### Añadido\n\n#### Digitalizaciones\n\n- Otra sobre miniaturas.\n\n#### Otros cambios\n\n"
                      "- Una cosa nueva que ocupa\n  dos líneas.\n", entry)
        self.assertIn("### Corregido\n\n#### Digitalizaciones\n\n- Un vídeo MP4 en UTF-8 ya no falla.\n", entry)
        self.assertNotIn("ABC-", entry)

    def test_unplaced_items_are_listed(self):
        self.assertEqual(["Una cosa nueva que ocupa dos líneas.", "Otra con dos claves.",
                          "Una con la clave sola en su línea, que sigue en la de abajo.",
                          "Claves partidas entre líneas."],
                         unplaced_items(CHANGELOG, "2.26.18", PRODUCT_AREAS))


INDEX = "<!-- versions:begin -->\n\nIr a una versión:\n\n{lines}\n\n<!-- versions:end -->\n"


class IndexTest(unittest.TestCase):

    def test_index_goes_after_the_introduction_with_each_version_by_year(self):
        page = (PAGE + "\n## 2.27.1 · 2 de enero de 2027 { #2.27.1 }\n\n- Algo.\n\n"
                "## 2.26.18 · 3 de diciembre de 2026 { #2.26.18 }\n\n- Algo.\n\n"
                "## 2.26.17 · 22 de noviembre de 2026 { #2.26.17 }\n\n- Algo.\n")
        indexed = with_index(page)
        lines = "- **2027**: [2.27.1](#2.27.1)\n- **2026**: [2.26.18](#2.26.18) · [2.26.17](#2.26.17)"
        self.assertEqual(PAGE + "\n" + INDEX.format(lines=lines) + "\n## 2.27.1", indexed[:indexed.index(" · 2 de")])

    def test_index_is_rewritten_not_added_again(self):
        page = PAGE + "\n## 2.26.18 · 3 de diciembre de 2026 { #2.26.18 }\n\n- Algo.\n"
        once = with_index(page)
        self.assertEqual(once, with_index(once))
        twice = with_index(once.replace("## 2.26.18", "## 2.26.19 · 9 de diciembre de 2026 { #2.26.19 }\n\n- Más."
                                        "\n\n## 2.26.18"))
        self.assertEqual(1, twice.count("versions:begin"))
        self.assertIn("- **2026**: [2.26.19](#2.26.19) · [2.26.18](#2.26.18)\n", twice)

    def test_page_without_entries_has_no_index(self):
        self.assertEqual(PAGE, with_index(PAGE))


PORTAL_CHANGELOG = """# Novedades del portal de difusión de nubarchiva

Qué cambia en cada versión del módulo.

## Próxima versión

### Añadido

- Lo que aún no ha salido. ABC-900

## 1.1.6 - 2026-12-03

### Añadido

- Cada plantilla guarda la página de la que toma su contenido. ABC-10565
- Quien mantiene las plantillas para todas las instituciones abre «Plantillas de página». ABC-10567
- Las imágenes del portal admiten su propia cuota, con
  `resource.store.quota.portal.tenant.maxMb`. ABC-10650

### Corregido

- Si un bloque no se puede mostrar, la página se ve sin él. ABC-10667

### Seguridad

- Algo que no se cuenta. ABC-10700

## 1.1.5 - 2026-11-22

### Añadido

- Lo de la anterior. ABC-10500
"""

PORTAL_PAGE = """---
type: news
hide:
  - navigation
  - toc
---

# Novedades del portal de difusión

Lo que cambia en cada versión del portal de difusión.
"""


class PortalNewsTest(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.changelog = os.path.join(self.tmp.name, "CHANGELOG.md")
        self.page = os.path.join(self.tmp.name, "diffusion-portal.md")
        for path, text in ((self.changelog, PORTAL_CHANGELOG), (self.page, PORTAL_PAGE)):
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)

    def tearDown(self):
        self.tmp.cleanup()

    def test_portal_entry_does_not_go_into_the_page_of_the_product(self):
        product_page = os.path.join(self.tmp.name, "index.md")
        with open(product_page, "w", encoding="utf-8") as f:
            f.write(PAGE)
        with self.assertRaises(NewsError) as raised:
            write_news(self.changelog, "1.1.6", product_page)
        self.assertIn("Novedades del portal de difusión", str(raised.exception))
        with open(product_page, encoding="utf-8") as f:
            self.assertEqual(PAGE, f.read())

    def test_portal_entry_comes_from_its_changelog_into_its_page(self):
        self.assertTrue(write_news(self.changelog, "1.1.6", self.page))
        with open(self.page, encoding="utf-8") as f:
            page = f.read()
        index = INDEX.format(lines="- **2026**: [1.1.6](#1.1.6)")
        self.assertTrue(page.startswith(PORTAL_PAGE + "\n" + index + "\n## 1.1.6 · 3 de diciembre de 2026 { #1.1.6 }"
                                        "\n\n### Añadido\n\n#### Plantillas\n\n- Cada plantilla guarda la página "
                                        "de la que toma su contenido.\n\n### Corregido\n\n"), page)
        self.assertNotIn("ABC-", page)
        self.assertNotIn("todas las instituciones", page)
        self.assertNotIn("tenant", page)
        self.assertNotIn("Seguridad", page)
        self.assertNotIn("aún no ha salido", page)
        self.assertNotIn("Lo de la anterior", page)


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
        index = INDEX.format(lines="- **2026**: [2.26.18](#2.26.18)")
        self.assertTrue(page.startswith(PAGE + "\n" + index + "\n## 2.26.18 · 3 de diciembre de 2026 { #2.26.18 }\n"),
                        page)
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

    def test_entry_already_on_the_page_without_its_address_is_not_touched(self):
        # An entry written before the fixed addresses, or by hand, keeps what it has: the address is added by hand.
        page = PAGE + "\n## 2.26.18 · 3 de diciembre de 2026\n\nEscrita a mano.\n"
        self.write(self.page, page)
        self.assertFalse(write_news(self.changelog, "2.26.18", self.page))
        self.assertEqual(page, self.read_page())

    def test_entry_titled_only_with_its_version_is_not_written_again(self):
        page = PAGE + "\n## 2.26.18\n\nEscrita a mano.\n"
        self.write(self.page, page)
        self.assertFalse(write_news(self.changelog, "2.26.18", self.page))
        self.assertEqual(page, self.read_page())

    def test_new_entry_goes_before_an_older_one_without_its_address(self):
        self.write(self.page, PAGE + "\n## 2.26.17 · 22 de noviembre de 2026\n\nEscrita a mano.\n")
        self.assertTrue(write_news(self.changelog, "2.26.18", self.page))
        self.assertEqual(["2.26.18", "2.26.17"], self.versions())

    def test_entry_goes_grouped_by_the_areas_of_the_page(self):
        self.write(self.changelog, CHANGELOG.replace("- Otra con dos claves.", "- Otra sobre miniaturas."))
        write_news(self.changelog, "2.26.18", self.page)
        self.assertIn("### Añadido\n\n#### Digitalizaciones\n\n- Otra sobre miniaturas.\n", self.read_page())

    def test_page_of_another_module_is_not_grouped(self):
        self.write(self.page, PAGE.replace("# Novedades", "# Novedades de otro módulo"))
        self.write(self.changelog, CHANGELOG.replace("# Novedades de nubarchiva", "# Novedades de otro módulo de "
                                                     "nubarchiva"))
        write_news(self.changelog, "2.26.18", self.page)
        self.assertIn("### Añadido\n\n- Una cosa nueva", self.read_page())
        self.assertNotIn("####", self.read_page())

    def test_version_with_nothing_to_publish_adds_only_its_title(self):
        # cs-version guide sees that only a title was added and takes the guide to main without it: the index of
        # versions does not change either, so that nothing else is published.
        write_news(self.changelog, "2.26.18", self.page)
        before = self.read_page()
        self.write(self.changelog, CHANGELOG.replace("## 2.26.18", "## 2.26.20 - 2026-12-24\n\n### Seguridad\n\n"
                                                     "- Algo. ABC-1\n\n## 2.26.18"))
        self.assertTrue(write_news(self.changelog, "2.26.20", self.page))
        added = self.read_page().replace(before[:before.index("## 2.26.18 ")], "", 1)
        self.assertTrue(re.match(r"## 2\.26\.20 · 24 de diciembre de 2026 \{ #2\.26\.20 \}\n+## 2\.26\.18 ", added), added)
        self.assertNotIn("[2.26.20]", self.read_page())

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

    def test_entry_already_there_without_its_address_says_it_is_missing(self):
        self.write(self.page, PAGE + "\n## 2.26.18 · 3 de diciembre de 2026\n\nEscrita a mano.\n")
        code, said = self.run_main("--changelog", self.changelog, "--version", "2.26.18", "--page", self.page)
        self.assertEqual(0, code, said)
        self.assertIn("{ #2.26.18 }", said)

    def test_unplaced_items_are_listed_after_writing(self):
        code, said = self.run_main("--changelog", self.changelog, "--version", "2.26.18", "--page", self.page)
        self.assertEqual(0, code, said)
        self.assertIn("Otros cambios", said)
        self.assertIn("  - Claves partidas entre líneas.", said)

    def test_entry_already_there_out_of_the_index_says_it_is_missing(self):
        page = PAGE + "\n## 2.26.18 · 3 de diciembre de 2026 { #2.26.18 }\n\nEscrita a mano.\n"
        self.write(self.page, page)
        code, said = self.run_main("--changelog", self.changelog, "--version", "2.26.18", "--page", self.page)
        self.assertEqual(0, code, said)
        self.assertIn("[2.26.18](#2.26.18)", said)
        self.assertEqual(page, self.read_page())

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


GUIDE_NAV = """site_name: Guía

nav:
  - Inicio: index.md
  - Trabajar en el archivo:
      - archivist/index.md
      - Digitalizaciones:
          - archivist/digitizations/index.md
          - Previsualizar un fichero: archivist/digitizations/preview-file.md
          - Regenerar la miniatura: archivist/digitizations/regenerate-file-thumbnail.md
          - Regenerar las de una carpeta: archivist/digitizations/regenerate-thumbnails.md
          - Cambiar la miniatura: archivist/digitizations/change-file-thumbnail.md
  - Administrar:
      - admin/index.md
      - Usuarios y auditoría:
          - admin/users/index.md
          - Encontrar un usuario: admin/users/find-user.md
          - Dar un rol de «Otros roles»: admin/users/other-roles.md
          - Pedir una contraseña nueva: admin/users/assign-temporary-password.md
      - Portal de difusión:
          - admin/diffusion-portal/index.md
          - Montar un carrusel: admin/diffusion-portal/carousel.md
          - Poner un vídeo: admin/diffusion-portal/video.md
  - Novedades:
      - news/index.md
      - Novedades del portal de difusión: news/diffusion-portal.md

extra:
  generator: false
"""

GUIDE_PAGES = {
    "archivist/digitizations/index.md": "# Digitalizaciones\n",
    "archivist/digitizations/preview-file.md": "# Previsualizar un fichero\n\n## Abrir la previsualización\n",
    "archivist/digitizations/regenerate-file-thumbnail.md": "# Regenerar la miniatura de un fichero\n",
    "archivist/digitizations/regenerate-thumbnails.md": "# Regenerar las miniaturas de una carpeta\n",
    "archivist/digitizations/change-file-thumbnail.md": ("---\naudience: archivist\n---\n\n"
                                                         "# Cambiar la miniatura de un fichero\n\n"
                                                         "## Poner una imagen propia { #propia }\n"),
    "admin/users/index.md": "# Usuarios y auditoría\n",
    "admin/users/find-user.md": "# Encontrar un usuario\n\n## Fichero\n",
    "admin/users/other-roles.md": "# Dar un rol de «Otros roles»\n",
    "admin/users/assign-temporary-password.md": ("# Pedir a un usuario una contraseña nueva\n\n"
                                                 "## Asignar una contraseña temporal\n\n"
                                                 "## Exigir un cambio de contraseña\n"),
    "admin/diffusion-portal/index.md": "# Portal de difusión\n",
    "admin/diffusion-portal/carousel.md": "# Montar un carrusel de imágenes\n",
    "admin/diffusion-portal/video.md": "# Poner un vídeo\n",
}


class GuideTestCase(unittest.TestCase):
    """A guide with a few pages in a folder of its own, as the repository has it: mkdocs.yml and docs/."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.mkdocs = os.path.join(self.tmp.name, "mkdocs.yml")
        self.docs = os.path.join(self.tmp.name, "docs")
        for path, text in [("mkdocs.yml", GUIDE_NAV), ("docs/news/index.md", PAGE),
                           ("docs/news/diffusion-portal.md", PORTAL_PAGE)] + [
                ("docs/" + path, text) for path, text in GUIDE_PAGES.items()]:
            path = os.path.join(self.tmp.name, path)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
        self.guide = Guide.load(self.mkdocs)

    def tearDown(self):
        self.tmp.cleanup()


class GuidePageTest(GuideTestCase):
    """Each line of the news leads to the page of the guide that explains what changes, found by the titles of the
    pages of its area: better without a link than with a wrong one."""

    def assert_page(self, page, line, section="Digitalizaciones"):
        self.assertEqual(page, self.guide.page_of(line, section), line)

    def test_label_that_is_the_beginning_of_a_title(self):
        self.assert_page("archivist/digitizations/change-file-thumbnail.md", "- En el gestor de digitalizaciones, "
                         "«Cambiar miniatura…» sustituye a «Regenerar miniatura» en el «⋮» de un fichero.")

    def test_label_that_is_the_title_without_its_verb(self):
        self.assert_page("admin/diffusion-portal/carousel.md", "- Una página con uno de esos tres bloques pasa a "
                         "«Carrusel de imágenes» al instalar la versión.", "Portal de difusión")
        self.assert_page("admin/diffusion-portal/video.md", "- En el editor del portal, el «Vídeo» de YouTube se pone "
                         "pegando su dirección.", "Portal de difusión")

    def test_label_that_is_quoted_in_a_title(self):
        self.assert_page("admin/users/other-roles.md", "- Una instalación puede poner aparte algunos roles: van "
                         "juntos en una última columna, «Otros roles», donde se dan y se quitan.",
                         "Usuarios y auditoría")

    def test_label_that_is_a_heading_of_the_page(self):
        self.assert_page("admin/users/assign-temporary-password.md", "- «Exigir cambio de contraseña», en la ficha "
                         "del usuario: la próxima vez que entre, tendrá que sustituirla.", "Usuarios y auditoría")

    def test_link_by_a_heading_leads_to_it_and_says_it(self):
        link = self.guide.linker(os.path.join(self.docs, "news", "index.md"))
        self.assertEqual("[Pedir a un usuario una contraseña nueva: exigir un cambio de contraseña]"
                         "(../admin/users/assign-temporary-password.md#exigir-un-cambio-de-contrasena)",
                         link("- «Exigir cambio de contraseña», en la ficha del usuario.", "Usuarios y auditoría"))
        self.assertEqual("[Cambiar la miniatura de un fichero: poner una imagen propia]"
                         "(../archivist/digitizations/change-file-thumbnail.md#propia)",
                         link("- «Poner una imagen propia» ya avisa.", "Digitalizaciones"))

    def test_line_without_a_label_has_none(self):
        # «Previsualizar un fichero» is said of the manager, and «ampliar una imagen» of a block and of a gallery.
        self.assert_page(None, "- En el gestor de digitalizaciones, la previsualización de un fichero es una ventana "
                         "grande con sus datos.")

    def test_first_label_of_the_line_decides(self):
        # The first label is what the line is about: «Ayuda» has no page, and «Encontrar un usuario» is where it leads.
        self.assert_page(None, "- «Ayuda», en la lista de usuarios, lleva a «Encontrar un usuario».",
                         "Usuarios y auditoría")

    def test_label_of_several_pages_has_none(self):
        self.assert_page(None, "- «Regenerar miniatura» rehace la del fichero.")

    def test_label_of_a_later_sentence_does_not_count(self):
        self.assert_page(None, "- El gestor abre antes. «Cambiar miniatura…» también.")

    def test_one_word_label_is_not_a_heading(self):
        # A heading of one word, such as «Fichero», names a part of the page, not what the line is about.
        self.assert_page(None, "- El aviso ya no repite «Fichero».", "Usuarios y auditoría")

    def test_page_of_another_area_does_not_count(self):
        self.assert_page(None, "- «Cambiar miniatura…» deja usar una imagen propia.", "Usuarios y auditoría")
        self.assert_page(None, "- «Cambiar miniatura…» deja usar una imagen propia.", "Otros cambios")

    def test_front_page_of_an_area_is_not_linked(self):
        self.assert_page(None, "- En «Digitalizaciones», algo cambia.")

    def test_title_of_the_page_is_its_first_heading(self):
        self.assertEqual("Cambiar la miniatura de un fichero",
                         self.guide.title("archivist/digitizations/change-file-thumbnail.md"))


LINKED_CHANGELOG = """# Novedades de nubarchiva

## 2.26.19 - 2026-12-13

### Añadido

- En el gestor de digitalizaciones, «Cambiar miniatura…» deja usar una imagen propia. ABC-1, ABC-2
- Un DjVu recibe la miniatura de su primera
  página. ABC-3
- En los diálogos, el tabulador va en orden. ABC-4
- Una cosa nueva. ABC-5
"""


class LinkedEntryTest(GuideTestCase):

    def entry(self, page="news/index.md"):
        return news_entry(LINKED_CHANGELOG, "2.26.19", PRODUCT_AREAS, self.guide.linker(os.path.join(self.docs, page)))

    def test_line_with_a_page_ends_with_its_link(self):
        self.assertIn("- En el gestor de digitalizaciones, «Cambiar miniatura…» deja usar una imagen propia.\n"
                      "  En la guía: [Cambiar la miniatura de un fichero]"
                      "(../archivist/digitizations/change-file-thumbnail.md).\n", self.entry())

    def test_line_without_a_clear_page_stays_as_it_is(self):
        entry = self.entry()
        self.assertIn("- Un DjVu recibe la miniatura de su primera\n  página.\n\n#### Otros cambios", entry)
        self.assertEqual(1, entry.count("En la guía"))
        self.assertNotIn("ABC-", entry)

    def test_lines_with_an_area_and_without_a_link_are_listed(self):
        self.assertEqual(["Un DjVu recibe la miniatura de su primera página."],
                         unlinked_items(LINKED_CHANGELOG, "2.26.19", PRODUCT_AREAS,
                                        self.guide.linker(os.path.join(self.docs, "news/index.md"))))

    def test_page_outside_the_guide_gets_no_links(self):
        self.assertIsNone(self.guide.linker(os.path.join(self.tmp.name, "index.md")))

    def test_entry_written_into_the_page_of_the_guide_has_its_links(self):
        page = os.path.join(self.docs, "news", "index.md")
        changelog = os.path.join(self.tmp.name, "CHANGELOG.md")
        with open(changelog, "w", encoding="utf-8") as f:
            f.write(LINKED_CHANGELOG)
        self.assertTrue(write_news(changelog, "2.26.19", page, self.guide))
        with open(page, encoding="utf-8") as f:
            self.assertIn("(../archivist/digitizations/change-file-thumbnail.md).\n", f.read())

    def test_guide_that_is_not_there_exits_with_2(self):
        changelog = os.path.join(self.tmp.name, "CHANGELOG.md")
        with open(changelog, "w", encoding="utf-8") as f:
            f.write(LINKED_CHANGELOG)
        out = io.StringIO()
        with redirect_stdout(out), redirect_stderr(out):
            code = main(["write_news.py", "--changelog", changelog, "--version", "2.26.19", "--page",
                         os.path.join(self.docs, "news", "index.md"), "--guide", os.path.join(self.tmp.name, "no.yml")])
        self.assertEqual(2, code, out.getvalue())
        with open(os.path.join(self.docs, "news", "index.md"), encoding="utf-8") as f:
            self.assertEqual(PAGE, f.read())

    def test_page_outside_the_guide_is_written_and_says_it_has_no_links(self):
        changelog, page = os.path.join(self.tmp.name, "CHANGELOG.md"), os.path.join(self.tmp.name, "index.md")
        for path, text in ((changelog, LINKED_CHANGELOG), (page, PAGE)):
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
        out = io.StringIO()
        with redirect_stdout(out), redirect_stderr(out):
            code = main(["write_news.py", "--changelog", changelog, "--version", "2.26.19", "--page", page,
                         "--guide", self.mkdocs])
        self.assertEqual(0, code, out.getvalue())
        self.assertIn("sin enlaces", out.getvalue())

    def test_main_says_which_lines_have_no_link(self):
        changelog = os.path.join(self.tmp.name, "CHANGELOG.md")
        with open(changelog, "w", encoding="utf-8") as f:
            f.write(LINKED_CHANGELOG)
        out = io.StringIO()
        with redirect_stdout(out), redirect_stderr(out):
            code = main(["write_news.py", "--changelog", changelog, "--version", "2.26.19", "--page",
                         os.path.join(self.docs, "news", "index.md"), "--guide", self.mkdocs])
        said = out.getvalue()
        self.assertEqual(0, code, said)
        self.assertIn("  - Un DjVu recibe la miniatura de su primera página.", said)
        self.assertIn("  - Una cosa nueva.", said)
        self.assertNotIn("tabulador", said)


AREAS_CHANGELOG = """# Novedades de nubarchiva

## 2.26.19 - 2026-12-13

### Añadido

- En el gestor de digitalizaciones, «Cambiar miniatura…» deja usar una imagen propia. ABC-1
- Una remisión se acepta antes. ABC-2
- En los diálogos, el tabulador va en orden. ABC-3

### Corregido

- Un usuario bloqueado ya ve el aviso. ABC-4
"""

PORTAL_AREAS_CHANGELOG = """# Novedades del portal de difusión de nubarchiva

## 1.1.8 - 2026-12-13

### Añadido

- Cada plantilla guarda su página. ABC-1
"""


class AreaHeadingLinkTest(GuideTestCase):
    """The heading of each area of an entry leads to the front page of that area in the guide, taken from the guide
    itself, so that every line with an area leads at least to its area."""

    def write_entry(self, changelog_text, version, page):
        changelog = os.path.join(self.tmp.name, "CHANGELOG.md")
        with open(changelog, "w", encoding="utf-8") as f:
            f.write(changelog_text)
        page = os.path.join(self.docs, "news", page)
        self.assertTrue(write_news(changelog, version, page, self.guide))
        with open(page, encoding="utf-8") as f:
            return f.read()

    def test_front_page_of_an_area_comes_from_the_guide(self):
        self.assertEqual("archivist/digitizations/index.md", self.guide.front("Digitalizaciones"))
        self.assertEqual("admin/users/index.md", self.guide.front("Usuarios y auditoría"))
        self.assertIsNone(self.guide.front("Ingresos"))

    def test_heading_of_an_area_with_a_front_page_leads_to_it(self):
        page = self.write_entry(AREAS_CHANGELOG, "2.26.19", "index.md")
        self.assertIn("\n#### [Digitalizaciones](../archivist/digitizations/index.md)\n\n- En el gestor", page)
        self.assertIn("### Corregido\n\n#### [Usuarios y auditoría](../admin/users/index.md)\n\n- Un usuario", page)

    def test_area_without_a_front_page_and_other_changes_have_no_link(self):
        page = self.write_entry(AREAS_CHANGELOG, "2.26.19", "index.md")
        self.assertIn("\n#### Ingresos\n\n- Una remisión", page)
        self.assertIn("\n#### Otros cambios\n\n- En los diálogos", page)

    def test_links_of_each_line_stay(self):
        page = self.write_entry(AREAS_CHANGELOG, "2.26.19", "index.md")
        self.assertIn("  En la guía: [Cambiar la miniatura de un fichero]"
                      "(../archivist/digitizations/change-file-thumbnail.md).\n", page)

    def test_areas_of_the_portal_without_a_page_of_their_own_have_no_link(self):
        page = self.write_entry(PORTAL_AREAS_CHANGELOG, "1.1.8", "diffusion-portal.md")
        self.assertIn("\n#### Plantillas\n\n- Cada plantilla", page)

    def test_entries_already_on_the_page_get_their_area_links_too(self):
        old = "\n## 2.26.18 · 3 de diciembre de 2026 { #2.26.18 }\n\n### Añadido\n\n#### Digitalizaciones\n\n- Algo.\n"
        with open(os.path.join(self.docs, "news", "index.md"), "a", encoding="utf-8") as f:
            f.write(old)
        page = self.write_entry(AREAS_CHANGELOG, "2.26.19", "index.md")
        self.assertEqual(2, page.count("#### [Digitalizaciones](../archivist/digitizations/index.md)"), page)
        self.assertNotIn("#### Digitalizaciones\n", page)

    def test_linking_twice_changes_nothing(self):
        front = self.guide.front_linker(os.path.join(self.docs, "news", "index.md"))
        once = with_area_links("#### Digitalizaciones\n\n- Algo.\n", PRODUCT_AREAS, front)
        self.assertEqual("#### [Digitalizaciones](../archivist/digitizations/index.md)\n\n- Algo.\n", once)
        self.assertEqual(once, with_area_links(once, PRODUCT_AREAS, front))

    def test_only_headings_of_areas_are_linked(self):
        front = self.guide.front_linker(os.path.join(self.docs, "news", "index.md"))
        text = "#### Portal de difusión de otra cosa\n\nDigitalizaciones\n"
        self.assertEqual(text, with_area_links(text, PRODUCT_AREAS, front))

    def test_page_outside_the_guide_has_no_front_links(self):
        self.assertIsNone(self.guide.front_linker(os.path.join(self.tmp.name, "index.md")))

    def test_areas_without_a_front_page_are_listed(self):
        front = self.guide.front_linker(os.path.join(self.docs, "news", "index.md"))
        entry = news_entry(AREAS_CHANGELOG, "2.26.19", PRODUCT_AREAS)
        self.assertEqual(["Ingresos"], unlinked_areas(entry, PRODUCT_AREAS, front))

    def test_main_says_which_areas_have_no_link(self):
        changelog = os.path.join(self.tmp.name, "CHANGELOG.md")
        with open(changelog, "w", encoding="utf-8") as f:
            f.write(AREAS_CHANGELOG)
        out = io.StringIO()
        with redirect_stdout(out), redirect_stderr(out):
            code = main(["write_news.py", "--changelog", changelog, "--version", "2.26.19", "--page",
                         os.path.join(self.docs, "news", "index.md"), "--guide", self.mkdocs])
        said = out.getvalue()
        self.assertEqual(0, code, said)
        self.assertIn("  - Ingresos", said)
        self.assertNotIn("  - Otros cambios", said)
        self.assertNotIn("  - Digitalizaciones", said)


if __name__ == "__main__":
    unittest.main()
