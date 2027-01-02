#!/usr/bin/env python3
"""Writes into a news page the entry of a version, from the changelog of the product or of a module.

    python3 tools/write_news.py --changelog <CHANGELOG.md> --version <x.y.z> [--page <page>] [--guide <mkdocs.yml>]

The news of the product are docs/news/index.md, and those of a module, such as the diffusion portal, a page of its own
in docs/news/, written from the changelog of the module with the same rules. The changelog follows Keep a Changelog in
Spanish: each version is a section «## 2.26.18 - 2026-12-03» with its «###» subsections. The entry copies those
subsections, in their order and with their lines as they are, under the heading
«## 2.26.18 · 3 de diciembre de 2026 { #2.26.18 }». The «{ #2.26.18 }» gives the entry the fixed address
news/#2.26.18, which does not depend on its date: the changelog of each installation links to it, and
tools/check_pages.py fails on an entry without it. It leaves out «Defectos conocidos», the faults not yet fixed, because
the page is public.

Inside each subsection, the items go under a «####» heading with the area of the guide they are about, such as
«Digitalizaciones», in the order of the guide, so that whoever reads finds what touches their work together. The area
of an item comes from the words that name its screen or its task (PRODUCT_AREAS, PORTAL_AREAS); an item about the whole
application goes last, under «Otros cambios», on purpose, and one without an area goes there too, and the tool lists
it, so that whoever publishes the version moves it by hand if it has an area. A page of another module, with no areas
of its own, gets its items as they come. Under the introduction, the page keeps an index with each version, by year,
that leads to its entry: the tool writes it again with each entry it writes, except with one that has nothing to
publish, which gets only its title for whoever calls to take it out.

An item of an area ends with a link to the page of the guide that explains what changes, «En la guía: [title](page).»,
when the titles of the pages of that area in the sidebar of the guide (Guide, from mkdocs.yml) name it clearly; an item
without a clear page goes without a link, because a wrong link is worse than none, and the tool lists it. The page of
the news must be inside the guide for its items to get links. The guide is the mkdocs.yml of the repository of the
tool, or the one of --guide.

The heading of each area, «#### Digitalizaciones», leads to the front page of that area in the guide, the index.md of
the section of the sidebar with its name, so that every line with an area leads at least to its area. An area without
a section of its own, such as those of the portal, goes without a link, and the tool lists it; «Otros cambios» has no
area, and goes without one on purpose. The headings of the entries already on the page are linked too, because only
their heading changes.

Each item of the changelog ends with the issue keys it comes from; the entry leaves them out. The entries of the page go from the newest version to the oldest, and the new one is placed in
its turn. The page path is relative to the folder where the tool runs, the root of the repository.

An urgent correction of a published version has four numbers, 2.26.19.1, and an entry of its own, because the changelog
of the installation that gets it links to news/#2.26.19.1. If the changelog has nothing to tell of it, without its
section or with one of things left out, nothing is written: the tool says which entry to write by hand.

Apart from the heading of its areas, an entry already on the page is not touched, because links may have been added
to it by hand: the tool says so and exits with 0. Nothing is written if the version is not in the changelog or if
something that looks like an issue key is left after removing the trailing ones: the tool says why and exits with 1.
A path that cannot be read or a wrong argument exits with 2. It uses the standard library only, so that it runs with any Python 3.11 outside the venv.
"""
import os
import re
import sys
import unicodedata
from collections import namedtuple

MONTHS = ("enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre",
          "noviembre", "diciembre")
# The number of a version, of three parts or, in an urgent correction of a published one, of four: 2.26.19.1.
NUMBER = r"\d+\.\d+\.\d+(?:\.\d+)?"
VERSION = re.compile(rf"{NUMBER}\Z")
# A version of the changelog, «## 2.26.18 - 2026-12-03», also with the version between brackets.
RELEASE = re.compile(rf"^## \[?({NUMBER})\]? - (\d{{4}})-(\d{{2}})-(\d{{2}})[ \t]*$", re.MULTILINE)
# Where a version of the changelog ends: the next «## » or the reference definitions at its foot.
SECTION_END = re.compile(r"^(## |\[[^\]\n]+\]:[ \t])", re.MULTILINE)
# The heading of an entry of the news page.
# A subsection of a version: from its «### » heading to the next one.
SUBSECTION = re.compile(r"^### .*?(?=^### |\Z)", re.MULTILINE | re.DOTALL)
# Left out of a public page that comes out with the version, before the installations have it: the faults not yet
# corrected and the security corrections.
LEFT_OUT = ("Defectos conocidos", "Seguridad")
# An item of a subsection: a line that starts with «- » and the indented lines that follow it.
ITEM = re.compile(r"^- .*?(?=^\S|\Z)", re.MULTILINE | re.DOTALL)
# Items left out because they are about working with several institutions, which the guide does not cover
# (GUIA-DE-ESTILO.md, «Dónde va cada página»).
# An installation «sin instituciones» is one institution, and an entry about it stays.
# The words may fall on two lines of the changelog, so any run of spaces and line breaks separates them.
SEVERAL_INSTITUTIONS = re.compile(r"(varias|todas\s+las|con)\s+instituciones|multi-?tenan|tenant", re.IGNORECASE)
# Blank lines between the end of an item and the next one.
BLANK_BEFORE_ITEM = re.compile(r"\n\n+(?=- )")
# The title of a changelog or of a news page.
TITLE = re.compile(r"^# (.+)$", re.MULTILINE)
# Also one written by hand with another title, such as «## 2.26.18», so that it is not written twice.
ENTRY = re.compile(rf"^## ({NUMBER})(?=[ \t]|$)", re.MULTILINE)
KEY = r"\b[A-Z][A-Z0-9]+-\d+\b"
LOOKS_LIKE_KEY = re.compile(KEY)
# Technical names written like a key, which are not one: UTF-8, ISO-8859-1, CVE-2026-1234.
NOT_KEYS = ("UTF", "ISO", "IEC", "CVE", "CWE", "RFC", "SHA", "EN", "UNE", "ECMA")
# The keys that close an item: after a space on its last line, or alone on a line of their own, separated by commas or
# only by spaces or line breaks, and followed by the end of the item, which is a line that does not continue it or the
# end of the text.
SEPARATOR = r"(?:[ \t]+|[ \t]*\n[ \t]+)"
TRAILING_KEYS = re.compile(rf"{SEPARATOR}{KEY}(?:,?{SEPARATOR}{KEY})*[ \t]*(?=\n(?![ \t]+\S)|\Z)")
TRAILING_PIECE = re.compile(rf"(?P<comma>,?){SEPARATOR}(?P<key>{KEY})")

# The areas of the guide that the news of a product are grouped by: each name, in the order of the guide, with the words
# that name its screens and its tasks, in a regular expression over the text of an item with its line breaks as
# spaces, matched whole and ignoring case. An item goes under the area named first in its text, because a line of the
# changelog starts by where the change is seen: «Al importar una hoja, las digitalizaciones…» is about importing. The
# broad areas, whose words also appear in lines about other areas, count only if no other area is named: «Al terminar
# «Crear descripciones» en una remisión» is about submissions.
# The words of «general» name what is about the whole application, such as the header, the footer or the dialogs: an
# item with them goes under «Otros cambios» on purpose, and is not listed as pending, but only if no area is named, so
# that «En Administración, «Hojas de cálculo plantilla»…» is about importing. «section» is the section of the sidebar
# of the guide whose pages explain the items, if it is not the area itself.
Areas = namedtuple("Areas", "words broad general section", defaults=("", None))

PRODUCT_AREAS = Areas(
    words={
        "Consultar el catálogo": r"visitantes?|catálogo público|facetas?|búsquedas? avanzadas?",
        "Búsqueda": r"lista de resultados|búsquedas? experta|búsquedas? mal formadas?",
        "Descripción": r"descripci(ón|ones)|puntos? de acceso|campos? repetidos?",
        "Autoridades": r"autoridad(es)?",
        "Solicitudes y préstamos": r"solicitud(es)?|préstamos?|devoluci(ón|ones)",
        "Ingresos": r"remisi(ón|ones)|ingresos?",
        "Valoraciones": r"valoraci(ón|ones)|estudios? de tipo|expurgos?",
        "Informes": r"informes? de actividades",
        "Digitalizaciones": r"digitalizaci(ón|ones)|miniaturas?|adjuntos?|gestor de ficheros|PDF|MP4|vídeos?|Poppler|"
                            r"ffmpeg|pdftoppm|prlimit|DjVu\w*|ddjvu|JPEG|JBIG2|fotos?|subir varios ficheros|"
                            r"estadísticas de una carpeta",
        "Publicación en el OPAC": r"quien visita el catálogo público|abrir su catálogo público|"
                                  r"publica\w* en el (OPAC|catálogo público)",
        "Mi perfil": r"«Cambiar mi contraseña»|«?mi perfil»?",
        "Usuarios y auditoría": r"usuarios?|contraseñas?|(bloqueo de|desbloquear) (la|su|una) cuenta|"
                                r"cuenta bloqueada|roles|auditoría|al entrar",
        "Configuración de la descripción": r"campos? de (un|los) formularios?|listas? de valores|"
                                           r"formulario por defecto",
        "Portal de difusión": r"portal de difusión",
        "Importación y exportación": r"importa(r|n|da|do|das|dos|ción|ciones)?|exporta\w*|hojas? de cálculo|"
                                     r"hojas? generadas?|hojas? plantilla|«Comprobar (hoja|fichero)»|\.xlsx?|OAI(-PMH)?|Archivo 3000",
        "Métricas": r"métricas?|medici(ón|ones)",
        # What is about the whole application goes with what has no area, so that there is one place for both. These
        # words win as any area, by where they are named; those of «general», only if no area is named.
        "Otros cambios": r"los diálogos|skin|«Buscar opción»|desplegables con buscador|pie de cada página",
    },
    broad=("Descripción",),
    # «Administración» alone is not here: it holds several areas of the guide, and «En Administración, «Añadir
    # archivo»…» is about the configuration of the description. Only its menu as a whole is.
    general=r"opciones de cada bloque|bloque del que no puedes abrir|«Descargar ficheros de Log»|móvil|cabeceras?|"
            r"aspecto por defecto|pie|diálogos?|tabulador|recorre la aplicación|lectores? de pantalla|"
            r"variables de configuración|«Error de aplicación»|página de fallo|acceso denegado")
# The portal is one area of the guide: its news go by the parts of the page editor that its pages explain.
PORTAL_AREAS = Areas(
    words={
        "Editor de páginas": r"editor|panel|«Publicar»|guardar|lienzo|«Deshacer»|«Vista previa»|"
                             r"«Elegir enlace»|dividir una columna",
        "Páginas del portal": r"importa\w*|descarga\w*|administración|«Más acciones» de una página",
        "Bloques": r"bloques?|carrusel(es)?|caja de búsqueda|Fondos y colecciones|cuadrícula|mosaico|galería|"
                   r"texto enriquecido|imágenes ampliadas|ampliar|tira de imágenes|«Imagen con pie»|«Vídeo»|"
                   r"alturas?|pasar solas|pestaña de elementos|colecci(ón|ones)",
        "Imágenes y vídeos": r"«Imágenes y vídeos del portal»|cuotas?|diálogo de imagen|campo de imagen|"
                             r"«Subir carpeta»",
        "Plantillas": r"plantillas?",
    },
    broad=(),
    section="Portal de difusión")
# The areas of each news page, by its title. A page of another module has none.
AREAS_OF_PAGE = {"Novedades": PRODUCT_AREAS, "Novedades del portal de difusión": PORTAL_AREAS}
UNPLACED = "Otros cambios"
# The guide of the repository the tool is in, wherever it runs from.
GUIDE = os.path.relpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "mkdocs.yml"))
# The index of versions under the introduction of a news page, between these two marks, which do not show.
INDEX_BEGIN, INDEX_END = "<!-- versions:begin -->", "<!-- versions:end -->"
INDEX_BLOCK = re.compile(rf"{re.escape(INDEX_BEGIN)}.*?{re.escape(INDEX_END)}\n*", re.DOTALL)
# The plain heading of an area inside an entry, «#### Digitalizaciones»; one that is already a link does not match the
# name of any area.
AREA_HEADING = re.compile(r"^#### (.+?)[ \t]*$", re.MULTILINE)
# An entry with its fixed address, which the index can lead to, and the year of its date.
ADDRESSED_ENTRY = re.compile(rf"^## ({NUMBER})(?=[ \t])(?:.*? de (\d{{4}})\b)?.*\{{\s*#\1\s*\}}[ \t]*$",
                             re.MULTILINE)


class NewsError(Exception):
    """The entry cannot be written; the message says why, in Spanish."""


def _named(words, text):
    return re.search(rf"(?<!\w)({words})(?!\w)", text, re.IGNORECASE)


def area_of(item, areas):
    """The name of the area that item is about, among areas, or None: the one named first, the broad ones last, and
    «Otros cambios» for an item about the whole application. If two are named at the same place, the longer name
    wins: «gestor de digitalizaciones» over «gestor»."""
    text = " ".join(item.split())
    for names in ([name for name in areas.words if name not in areas.broad], areas.broad):
        found = [(match.start(), -len(match.group(0)), name) for name in names
                 for match in [_named(areas.words[name], text)] if match]
        if found:
            return min(found)[2]
    return UNPLACED if areas.general and _named(areas.general, text) else None


# Words left out when comparing a line with the titles of the guide: «Ver las estadísticas de una carpeta» names
# «Ver estadísticas».
STOP_WORDS = frozenset("a al como con de del e el en la las lo los mi mis o para por que se su sus tu un una unas unos "
                       "y".split())
# Long enough to take «miniaturas» for «miniatura», and «estadísticas» for «estadística».
STEM = 6
LABEL = re.compile(r"«([^«»]+)»")
FIRST_SENTENCE = re.compile(r"(?<=\.)\s")
HEADING = re.compile(r"^(#{1,2}) (.+?)(?:\s*\{\s*#([^\s}]+)[^}]*\})?[ \t]*$", re.MULTILINE)


def _anchor(heading):
    """The anchor Zensical gives a heading without its own: in lower case, without accents and with hyphens."""
    plain = "".join(c for c in unicodedata.normalize("NFD", heading.lower()) if unicodedata.category(c) != "Mn")
    return re.sub(r"[\s-]+", "-", re.sub(r"[^\w\s-]", "", plain)).strip("-")


def _stems(text):
    plain = "".join(c for c in unicodedata.normalize("NFD", text.lower()) if unicodedata.category(c) != "Mn")
    return [word[:STEM] for word in re.findall(r"\w+", plain) if word not in STOP_WORDS]


class Guide:
    """The pages of the user guide by section of its sidebar, read from mkdocs.yml and docs/, to find the page that
    explains a line of the news.

    The page of a line is found only by the first label, «…», of its first sentence, which says what changes, and only
    among the pages of its area: the page whose title is that label, that title without its verb («Carrusel de
    imágenes» for «Montar un carrusel de imágenes»), its beginning («Cambiar miniatura» for «Cambiar la miniatura de un
    fichero») or a title that quotes it, or whose heading of two words or more is it or begins with it. A label of no
    page, or of several, leaves the line without a link, and so does a line without a label: a title written in the
    text, such as «ampliar una imagen», is also said of other screens. Better without a link than with a wrong one.
    """

    def __init__(self, docs, sections, fronts=None):
        self.docs = docs
        self.sections = sections
        self.fronts = fronts or {}
        self._pages = {}

    @classmethod
    def load(cls, mkdocs):
        """Reads the sidebar of mkdocs.yml: each section with the pages under it, at any depth, without the front page
        of each area, its index.md, which is kept apart as the front page of the section right above it. The pages are
        in docs/, next to mkdocs.yml."""
        with open(mkdocs, encoding="utf-8") as f:
            text = f.read()
        nav = re.search(r"^nav:[ \t]*\n((?:[ \t]+.*\n|[ \t]*\n)*)", text, re.MULTILINE)
        sections, fronts, open_sections = {}, {}, []
        for line in (nav.group(1) if nav else "").splitlines():
            entry = re.match(r"^( *)- (?:([^:]+):)?\s*(\S+\.md)?\s*$", line)
            if not entry:
                continue
            indent, title, path = len(entry.group(1)), entry.group(2), entry.group(3)
            open_sections = [(at, name) for at, name in open_sections if at < indent]
            if title and not path:
                open_sections.append((indent, title.strip()))
            elif path and os.path.basename(path) == "index.md":
                if open_sections:
                    fronts.setdefault(open_sections[-1][1], path)
            elif path:
                for _, name in open_sections:
                    sections.setdefault(name, []).append(((title or "").strip(), path))
        return cls(os.path.join(os.path.dirname(os.path.abspath(mkdocs)), "docs"), sections, fronts)

    def front(self, section):
        """The front page of section, its index.md as a path inside docs/, or None if it has none."""
        return self.fronts.get(section)

    def _headings(self, path):
        if path not in self._pages:
            with open(os.path.join(self.docs, path), encoding="utf-8") as f:
                found = HEADING.findall(f.read())
            self._pages[path] = ([text for level, text, _ in found if level == "#"][:1],
                                 [(text, anchor or _anchor(text)) for level, text, anchor in found if level == "##"])
        return self._pages[path]

    def title(self, path):
        """The title of the page: its first heading."""
        return self._headings(path)[0][0]

    def page_of(self, item, section):
        """The page of section that explains item, as a path inside docs/, or None if none is clear."""
        found = self._place_of(item, section)
        return found[0] if found else None

    def _place_of(self, item, section):
        """The page of section that explains item and, if a heading of it names the label and not its title, that
        heading with its anchor; or None."""
        pages = self.sections.get(section, [])
        first = FIRST_SENTENCE.split(" ".join(item.split()).removeprefix("- "), maxsplit=1)[0]
        label = LABEL.search(first)
        if not label:
            return None
        words = _stems(label.group(1))
        found = {path: place for nav, path in pages for place in [self._names(words, path, nav)] if place}
        return (*found.popitem(),) if len(found) == 1 else None

    def _titles(self, path, nav):
        return self._headings(path)[0] + ([nav] if nav else [])

    def _names(self, label, path, nav):
        """«title» if a title of the page names label, the (heading, anchor) of the heading that names it, or None."""
        if not label:
            return None
        for title in self._titles(path, nav):
            words = _stems(title)
            if label in (words, words[1:]) or label in [_stems(quoted) for quoted in LABEL.findall(title)]:
                return "title"
            if len(label) >= 2 and words[:len(label)] == label:
                return "title"
        if len(label) < 2:
            return None
        return next(((heading, anchor) for heading, anchor in self._headings(path)[1]
                     if _stems(heading)[:len(label)] == label), None)

    def _target(self, page):
        """The function that gives the address of a page of the guide from the news page page, or None if page is not
        in the guide, whose links would not lead anywhere."""
        docs, page = os.path.realpath(self.docs), os.path.realpath(page)
        if os.path.commonpath([docs, page]) != docs:
            return None
        return lambda path: os.path.relpath(os.path.join(docs, path), os.path.dirname(page)).replace(os.sep, "/")

    def front_linker(self, page):
        """The function that gives the address of the front page of an area from the news page page, or None for an
        area without one; None instead of the function if page is not in the guide."""
        target = self._target(page)
        if not target:
            return None
        return lambda area: target(self.front(area)) if self.front(area) else None

    def linker(self, page):
        """The function that gives the link of a line of section from the news page page, or None if page is not in
        the guide, whose links would not lead anywhere."""
        to = self._target(page)
        if not to:
            return None

        def link(item, section):
            found = self._place_of(item, section)
            if not found:
                return None
            path, place = found
            target = to(path)
            if place == "title":
                return f"[{self.title(path)}]({target})"
            heading, anchor = place
            return f"[{self.title(path)}: {heading[0].lower() + heading[1:]}]({target}#{anchor})"
        return link


def _link_of(text, area, areas, link):
    """The link of an item of area to its page of the guide, or None: the items of «Otros cambios» have none."""
    if not link or not area or area == UNPLACED:
        return None
    return link(text, areas.section or area)


def grouped(subsection, areas, link=None):
    """Returns the subsection with its items under the heading of their area, in the order of areas and, in each,
    in their own order, and the first line of the items without an area, which go last under «Otros cambios». The
    text before the first item and the line breaks that close the subsection stay as they are. With link, the function
    of Guide.linker, an item with a page of the guide ends with a line that leads to it, after its keys."""
    first = ITEM.search(subsection)
    if not first:
        return subsection, []
    end = subsection[len(subsection.rstrip("\n")):]
    groups = {name: [] for name in areas.words}
    groups.setdefault(UNPLACED, [])
    unplaced = []
    for item in ITEM.finditer(subsection):
        text = item.group(0).rstrip("\n") + "\n"
        area = area_of(text, areas)
        page = _link_of(text, area, areas, link)
        if page:
            text = strip_keys(text).rstrip("\n") + f"\n  En la guía: {page}.\n"
        groups[area or UNPLACED].append(text)
        if not area:
            unplaced.append(" ".join(text[2:].split()))
    parts = [f"#### {name}\n\n" + "".join(items) for name, items in groups.items() if items]
    return subsection[:first.start()] + "\n".join(parts).rstrip("\n") + end, unplaced


def _area_headings(text, areas):
    """The plain headings of areas in text, «#### Digitalizaciones», without «Otros cambios», which has no area."""
    return [m for m in AREA_HEADING.finditer(text) if m.group(1) in areas.words and m.group(1) != UNPLACED]


def with_area_links(text, areas, front):
    """Returns text with the plain heading of each area that has a front page as a link to it, «#### [Digitalizaciones]
    (../archivist/digitizations/index.md)»; front is the function of Guide.front_linker. The headings already linked,
    those of an area without a front page and «Otros cambios» stay as they are."""
    def link(match):
        target = front(match.group(1))
        return f"#### [{match.group(1)}]({target})" if target else match.group(0)
    for match in reversed(_area_headings(text, areas)):
        text = text[:match.start()] + link(match) + text[match.end():]
    return text


def unlinked_areas(text, areas, front):
    """The areas of text whose heading goes without a link because the guide has no front page for them, in order and
    once each, so that whoever publishes the version knows; «Otros cambios» is not listed."""
    names = [m.group(1) for m in _area_headings(text, areas) if not front(m.group(1))]
    return list(dict.fromkeys(names))


def _is_key(text):
    return text.split("-")[0] not in NOT_KEYS


def _project(key):
    return key.rsplit("-", 1)[0]


def strip_keys(text):
    """Returns text without the issue keys that close each of its items, keeping its lines as they are.

    Of the words written like a key at the end of an item, only the last ones are keys: going back from the last one,
    each one that is a key, after a comma or of the same project as the one after it. A word before them, such as
    MPEG-4 or UTF-8, stays."""
    def strip(match):
        pieces = list(TRAILING_PIECE.finditer(match.group(0)))
        cut = None
        for i in range(len(pieces) - 1, -1, -1):
            key = pieces[i].group("key")
            if not _is_key(key):
                break
            if cut is not None:
                after = pieces[i + 1]
                if not after.group("comma") and _project(key) != _project(after.group("key")):
                    break
            cut = i
        return match.group(0) if cut is None else match.group(0)[:pieces[cut].start()]
    return TRAILING_KEYS.sub(strip, text)


def _corrected(version):
    """The published version that an urgent correction, of four numbers, corrects, or None for any other version."""
    parts = version.split(".")
    return ".".join(parts[:3]) if len(parts) == 4 else None


def _by_hand(version):
    """What to write by hand for an urgent correction with nothing to tell in the changelog: its entry is where the
    changelog of the installation that gets it leads."""
    corrected = _corrected(version)
    return (f"Si es el de su etiqueta, la corrección no tiene nada que contar ahí, y su entrada se escribe a mano, porque el "
            f"changelog de la instalación que la recibe enlaza a ella: el título «## {version} · <día> de <mes> de <año> "
            f"{{ #{version} }}», encima del de la {corrected}; debajo, «Corrección urgente de la "
            f"[{corrected}](#{corrected}).», con «sin cambios en el uso» solo si es verdad; y «[{version}](#{version})» en "
            f"el índice de versiones.")


def _section(changelog, version):
    release = next((m for m in RELEASE.finditer(changelog) if m.group(1) == version), None)
    if not release and _corrected(version):
        raise NewsError(f"La versión {version} no está en el changelog: falta su apartado «## {version} - AAAA-MM-DD». "
                        f"Comprueba que el changelog es el de su etiqueta, porque el de develop no lo tiene. "
                        f"{_by_hand(version)}")
    if not release:
        raise NewsError(f"La versión {version} no está en el changelog: falta su apartado «## {version} - AAAA-MM-DD».")
    end = SECTION_END.search(changelog, release.end())
    return release, changelog[release.end():end.start() if end else len(changelog)]


def institution_items(changelog, version):
    """The first line of each item of the version left out because it is about several institutions, so that whoever
    publishes it can write by hand, without that part, one that serves every installation."""
    return [item.group(0).splitlines()[0][2:].strip() for item in ITEM.finditer(_section(changelog, version)[1])
            if SEVERAL_INSTITUTIONS.search(item.group(0))]


def _without_institutions(subsection):
    """The subsection without the items about working with several institutions. The blank lines that close an item
    left out stay, because they separate the item before it from the next subsection."""
    def keep(item):
        text = item.group(0)
        return text[len(text.rstrip("\n")) + 1:] if SEVERAL_INSTITUTIONS.search(text) else text
    return ITEM.sub(keep, subsection)


def _tight(subsection):
    """The subsection without blank lines between its items, which would make Markdown space all of them apart."""
    first = subsection.find("\n- ") + 1
    return subsection[:first] + BLANK_BEFORE_ITEM.sub("\n", subsection[first:]) if first else subsection


def _kept(changelog, version, areas, link=None):
    """The release of version, the text of its section before the first subsection, its subsections that the page
    publishes, grouped by areas if any, with the links of link, and the first line of the items without an area."""
    release, section = _section(changelog, version)
    subsections = list(SUBSECTION.finditer(section))
    kept = [_tight(_without_institutions(m.group(0))) for m in subsections
            if m.group(0).splitlines()[0][len("### "):].strip() not in LEFT_OUT]
    kept = [text for text in kept if ITEM.search(text)]
    unplaced = []
    if areas:
        for at, text in enumerate(kept):
            kept[at], left = grouped(text, areas, link)
            unplaced += left
    intro = section[:subsections[0].start()] if subsections else section
    return release, intro, kept, unplaced


def unplaced_items(changelog, version, areas):
    """The items of version that go under «Otros cambios» because none of areas names them, without their keys and in
    one line each, so that whoever publishes the version can move them to their area by hand."""
    return [strip_keys("- " + line).strip()[2:] for line in _kept(changelog, version, areas)[3]]


def unlinked_items(changelog, version, areas, link):
    """The items of version with an area and without a page of the guide, without their keys and in one line each, so
    that whoever publishes the version adds the link by hand if they have one. The items of «Otros cambios» are not
    listed: they have no page of their own."""
    items = [item.group(0) for text in _kept(changelog, version, areas)[2] for item in ITEM.finditer(text)]
    return [" ".join(strip_keys(item).split())[2:] for item in items
            if area_of(item, areas) not in (None, UNPLACED) and not _link_of(item, area_of(item, areas), areas, link)]


def news_entry(changelog, version, areas=None, link=None):
    """Returns the entry of version for the news page, from the text of the changelog, with the items of each
    subsection grouped by areas, PRODUCT_AREAS or PORTAL_AREAS, or as they come without them, and with link, the
    function of Guide.linker, each item with its page of the guide.

    Raises NewsError if the version is not in the changelog or if something that looks like an issue key is left.
    A version with nothing to publish gives only its title, and whoever calls decides what to do with it.
    """
    release, intro, kept, _ = _kept(changelog, version, areas, link)
    body = strip_keys(intro + "".join(kept)).strip("\n")
    for line in body.splitlines():
        keys = [key for key in LOOKS_LIKE_KEY.findall(line) if _is_key(key)]
        if keys:
            raise NewsError(f"En la versión {version} del changelog queda {', '.join(keys)}, que parece la clave de "
                            f"un issue y no está al final de la entrada: «{line.strip()}». Escribe a mano la entrada "
                            "de esta versión en la página: la herramienta no toca una entrada que ya está.")
    if not body and _corrected(version):
        raise NewsError(f"Del changelog de la versión {version} no queda nada que publicar. {_by_hand(version)}")
    year, month, day = (int(part) for part in release.group(2, 3, 4))
    if not 1 <= month <= 12:
        raise NewsError(f"La fecha de la versión {version} en el changelog no vale: {release.group(2, 3, 4)}.")
    return f"## {version} · {day} de {MONTHS[month - 1]} de {year} {{ #{version} }}\n\n{body}\n"


def with_index(page):
    """Returns page with its index of versions under the introduction, written again from the entries with a fixed
    address, by year from the newest; a page without one has no index. An entry without a date goes in a line of its
    own, at the end."""
    page = INDEX_BLOCK.sub("", page)
    entries = list(ADDRESSED_ENTRY.finditer(page))
    if not entries:
        return page
    years = {}
    for entry in entries:
        years.setdefault(entry.group(2), []).append(f"[{entry.group(1)}](#{entry.group(1)})")
    lines = [f"- **{year}**: " + " · ".join(links) for year, links in years.items() if year]
    lines += ["- " + " · ".join(years[None])] if None in years else []
    index = f"{INDEX_BEGIN}\n\nIr a una versión:\n\n" + "\n".join(lines) + f"\n\n{INDEX_END}\n\n"
    first = ENTRY.search(page).start()
    return page[:first] + index + page[first:]


def _number(version):
    return tuple(int(part) for part in version.split("."))


def _title(text):
    title = TITLE.search(text)
    return title.group(1).strip() if title else None


def _check_page_of(changelog, page, version):
    """Fails if the changelog is of another product than the page: «Novedades de nubarchiva» goes into «Novedades», and
    «Novedades del portal de difusión de nubarchiva» into «Novedades del portal de difusión». A changelog or a page
    without a title is not checked."""
    changelog_title, page_title = _title(changelog), _title(page)
    if not changelog_title or not page_title:
        return
    expected = changelog_title.removesuffix(" de nubarchiva")
    if expected != page_title:
        raise NewsError(f"La versión {version} es de «{changelog_title}», que va en la página «{expected}», y esta es "
                        f"«{page_title}». Pasa la página con --page.")


def areas_of(page):
    """The areas the entries of a news page are grouped by, from its title, or None for a page of another module."""
    return AREAS_OF_PAGE.get(_title(page))


def write_news(changelog_path, version, page_path, guide=None):
    """Writes the entry of version into the news page in its turn, and its index of versions again, with the links of
    its items to the pages of guide if the page is in it, and the heading of each area of every entry to its front
    page. Returns False if the page already has the entry: then nothing is touched, and main says if the index lacks
    it.

    Raises NewsError if the entry cannot be written, and OSError if a file cannot be read or written.
    """
    with open(page_path, encoding="utf-8") as f:
        page = f.read()
    entries = list(ENTRY.finditer(page))
    if any(m.group(1) == version for m in entries):
        return False
    with open(changelog_path, encoding="utf-8") as f:
        changelog = f.read()
    _check_page_of(changelog, page, version)
    areas = areas_of(page)
    entry = news_entry(changelog, version, areas, guide.linker(page_path) if guide else None)
    older = next((m for m in entries if _number(m.group(1)) < _number(version)), None)
    if older:
        page = page[:older.start()] + entry + "\n" + page[older.start():]
    else:
        page = page.rstrip("\n") + "\n\n" + entry
    # An entry with nothing to publish adds only its title, which whoever publishes the version takes out.
    nothing = not entry.split("\n", 1)[1].strip()
    if not nothing:
        page = with_index(page)
        front = guide.front_linker(page_path) if guide and areas else None
        if front:
            page = with_area_links(page, areas, front)
    with open(page_path, "w", encoding="utf-8") as f:
        f.write(page)
    return True


def main(argv):
    args = argv[1:]
    options = {"--changelog": None, "--version": None, "--page": "docs/news/index.md", "--guide": GUIDE}
    usage = __doc__.strip().splitlines()[2].strip()
    for name in options:
        if name in args:
            at = args.index(name)
            if at + 1 >= len(args):
                print(f"falta el valor tras {name}", file=sys.stderr)
                return 2
            options[name] = args[at + 1]
            del args[at:at + 2]
    if args or not options["--changelog"] or not options["--version"]:
        print(f"uso: {usage}", file=sys.stderr)
        return 2
    version, page = options["--version"], options["--page"]
    if not VERSION.match(version):
        print(f"«{version}» no es una versión como 2.26.18", file=sys.stderr)
        return 2
    if not os.path.isfile(options["--guide"]):
        print(f"No está la guía en «{options['--guide']}»: pasa su mkdocs.yml con --guide.", file=sys.stderr)
        return 2
    try:
        guide = Guide.load(options["--guide"])
        if not guide.linker(page):
            print(f"{page} no está en la carpeta docs/ de la guía de {options['--guide']}: la entrada sale sin "
                  "enlaces. Si es una página de la guía, pásala con --page desde la raíz del repositorio o pasa la "
                  "guía con --guide.", file=sys.stderr)
        written = write_news(options["--changelog"], version, page, guide)
    except NewsError as e:
        print(f"{e} No se ha escrito nada en {page}.", file=sys.stderr)
        return 1
    except OSError as e:
        print(f"No se puede leer o escribir {e.filename}: {e.strerror}.", file=sys.stderr)
        return 2
    if written:
        print(f"Escrita en {page} la entrada de la versión {version}.")
        with open(options["--changelog"], encoding="utf-8") as f:
            changelog = f.read()
        with open(page, encoding="utf-8") as f:
            areas = areas_of(f.read())
        unplaced = unplaced_items(changelog, version, areas) if areas else []
        if unplaced:
            print(f"En «{UNPLACED}», por no reconocer de qué área de la guía son ({len(unplaced)}). Si alguna tiene "
                  "área, se mueve a mano bajo la suya:")
            for line in unplaced:
                print(f"  - {line}")
        link = guide.linker(page)
        unlinked = unlinked_items(changelog, version, areas, link) if areas and link else []
        if unlinked:
            print(f"Sin enlace a la guía, por no encontrar una página que lo explique claramente ({len(unlinked)}), "
                  "cada una por su primera frase. Si alguna tiene página, se añade a mano «En la guía: "
                  "[título](página).» al final:")
            for line in unlinked:
                print(f"  - {FIRST_SENTENCE.split(line, maxsplit=1)[0]}")
        front = guide.front_linker(page)
        no_front = unlinked_areas(news_entry(changelog, version, areas), areas, front) if areas and front else []
        if no_front:
            print(f"Títulos de área sin enlace, por no tener portada en la guía ({len(no_front)}). Si alguna la "
                  "tiene, se enlaza a mano «#### [Área](página)»:")
            for name in no_front:
                print(f"  - {name}")
        left_out = institution_items(changelog, version)
        if left_out:
            print(f"Fuera, por hablar de varias instituciones ({len(left_out)}). Si alguna sirve a todas las "
                  "instalaciones, se escribe a mano sin esa parte:")
            for line in left_out:
                print(f"  - {line}")
    else:
        print(f"{page} ya tiene la entrada de la versión {version}; no se toca.")
        with open(page, encoding="utf-8") as f:
            text = f.read()
        if not re.search(rf"^## {re.escape(version)} .*\{{\s*#{re.escape(version)}\s*\}}[ \t]*$", text, re.MULTILINE):
            print(f"Le falta su dirección fija: añade «{{ #{version} }}» al final de su título.")
        elif f"[{version}](#{version})" not in text:
            print(f"El índice de versiones de arriba no lleva a ella: añade a mano «[{version}](#{version})» en la línea "
                  f"de su año o, si no la tiene, en una nueva, «- **<año>**: [{version}](#{version})».")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
