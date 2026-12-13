#!/usr/bin/env python3
"""Writes into a news page the entry of a version, from the changelog of the product or of a module.

    python3 tools/write_news.py --changelog <CHANGELOG.md> --version <x.y.z> [--page docs/news/index.md]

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
of an item comes from the words that name its screen or its task (PRODUCT_AREAS, PORTAL_AREAS); an item without one
goes last, under «Otros cambios», and the tool lists it, so that whoever publishes the version moves it by hand if it
has an area. A page of another module, with no areas of its own, gets its items as they come. Under the introduction,
the page keeps an index with each version, by year, that leads to its entry: the tool writes it again with each entry
it writes, except with one that has nothing to publish, which gets only its title for whoever calls to take it out.

Each item of the changelog ends with the issue keys it comes from; the entry leaves them out. The entries of the page go from the newest version to the oldest, and the new one is placed in
its turn. The page path is relative to the folder where the tool runs, the root of the repository.

An entry already on the page is not touched, because links may have been added to it by hand: the tool says so and
exits with 0. Nothing is written if the version is not in the changelog or if something that looks like an issue key
is left after removing the trailing ones: the tool says why and exits with 1. A path that cannot be read or a wrong
argument exits with 2. It uses the standard library only, so that it runs with any Python 3.11 outside the venv.
"""
import re
import sys
from collections import namedtuple

MONTHS = ("enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre",
          "noviembre", "diciembre")
VERSION = re.compile(r"\d+\.\d+\.\d+\Z")
# A version of the changelog, «## 2.26.18 - 2026-12-03», also with the version between brackets.
RELEASE = re.compile(r"^## \[?(\d+\.\d+\.\d+)\]? - (\d{4})-(\d{2})-(\d{2})[ \t]*$", re.MULTILINE)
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
ENTRY = re.compile(r"^## (\d+\.\d+\.\d+)(?=[ \t]|$)", re.MULTILINE)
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
Areas = namedtuple("Areas", "words broad")

PRODUCT_AREAS = Areas(
    words={
        "Consultar el catálogo": r"visitantes?|catálogo público",
        "Búsqueda": r"lista de resultados|búsquedas? experta",
        "Descripción": r"descripci(ón|ones)|puntos? de acceso",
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
        # What is about the whole application goes with what has no area, so that there is one place for both.
        "Otros cambios": r"los diálogos|skin|«Buscar opción»|desplegables con buscador|pie de cada página",
    },
    broad=("Descripción",))
# The portal is one area of the guide: its news go by the parts of the page editor that its pages explain.
PORTAL_AREAS = Areas(
    words={
        "Editor de páginas": r"editor|panel|«Publicar»|guardar",
        "Páginas del portal": r"importa\w*|descarga\w*|administración",
        "Bloques": r"bloques?|carrusel(es)?|caja de búsqueda|Fondos y colecciones|cuadrícula|mosaico|galería|"
                   r"texto enriquecido|imágenes ampliadas|ampliar|tira de imágenes",
        "Imágenes y vídeos": r"«Imágenes y vídeos del portal»|cuotas?",
        "Plantillas": r"plantillas?",
    },
    broad=())
# The areas of each news page, by its title. A page of another module has none.
AREAS_OF_PAGE = {"Novedades": PRODUCT_AREAS, "Novedades del portal de difusión": PORTAL_AREAS}
UNPLACED = "Otros cambios"
# The index of versions under the introduction of a news page, between these two marks, which do not show.
INDEX_BEGIN, INDEX_END = "<!-- versions:begin -->", "<!-- versions:end -->"
INDEX_BLOCK = re.compile(rf"{re.escape(INDEX_BEGIN)}.*?{re.escape(INDEX_END)}\n*", re.DOTALL)
# An entry with its fixed address, which the index can lead to, and the year of its date.
ADDRESSED_ENTRY = re.compile(r"^## (\d+\.\d+\.\d+)\b(?:.*? de (\d{4})\b)?.*\{\s*#\1\s*\}[ \t]*$", re.MULTILINE)


class NewsError(Exception):
    """The entry cannot be written; the message says why, in Spanish."""


def area_of(item, areas):
    """The name of the area that item is about, among areas, or None: the one named first, the broad ones last. If two
    are named at the same place, the longer name wins: «gestor de digitalizaciones» over «gestor»."""
    text = " ".join(item.split())
    for names in ([name for name in areas.words if name not in areas.broad], areas.broad):
        found = [(match.start(), -len(match.group(0)), name) for name in names
                 for match in [re.search(rf"(?<!\w)({areas.words[name]})(?!\w)", text, re.IGNORECASE)] if match]
        if found:
            return min(found)[2]
    return None


def grouped(subsection, areas):
    """Returns the subsection with its items under the heading of their area, in the order of areas and, in each,
    in their own order, and the first line of the items without an area, which go last under «Otros cambios». The
    text before the first item and the line breaks that close the subsection stay as they are."""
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
        groups[area or UNPLACED].append(text)
        if not area:
            unplaced.append(" ".join(text[2:].split()))
    parts = [f"#### {name}\n\n" + "".join(items) for name, items in groups.items() if items]
    return subsection[:first.start()] + "\n".join(parts).rstrip("\n") + end, unplaced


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


def _section(changelog, version):
    release = next((m for m in RELEASE.finditer(changelog) if m.group(1) == version), None)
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


def _kept(changelog, version, areas):
    """The release of version, the text of its section before the first subsection, its subsections that the page
    publishes, grouped by areas if any, and the first line of the items without an area."""
    release, section = _section(changelog, version)
    subsections = list(SUBSECTION.finditer(section))
    kept = [_tight(_without_institutions(m.group(0))) for m in subsections
            if m.group(0).splitlines()[0][len("### "):].strip() not in LEFT_OUT]
    kept = [text for text in kept if ITEM.search(text)]
    unplaced = []
    if areas:
        for at, text in enumerate(kept):
            kept[at], left = grouped(text, areas)
            unplaced += left
    intro = section[:subsections[0].start()] if subsections else section
    return release, intro, kept, unplaced


def unplaced_items(changelog, version, areas):
    """The items of version that go under «Otros cambios» because none of areas names them, without their keys and in
    one line each, so that whoever publishes the version can move them to their area by hand."""
    return [strip_keys("- " + line).strip()[2:] for line in _kept(changelog, version, areas)[3]]


def news_entry(changelog, version, areas=None):
    """Returns the entry of version for the news page, from the text of the changelog, with the items of each
    subsection grouped by areas, PRODUCT_AREAS or PORTAL_AREAS, or as they come without them.

    Raises NewsError if the version is not in the changelog or if something that looks like an issue key is left.
    A version with nothing to publish gives only its title, and whoever calls decides what to do with it.
    """
    release, intro, kept, _ = _kept(changelog, version, areas)
    body = strip_keys(intro + "".join(kept)).strip("\n")
    for line in body.splitlines():
        keys = [key for key in LOOKS_LIKE_KEY.findall(line) if _is_key(key)]
        if keys:
            raise NewsError(f"En la versión {version} del changelog queda {', '.join(keys)}, que parece la clave de "
                            f"un issue y no está al final de la entrada: «{line.strip()}». Escribe a mano la entrada "
                            "de esta versión en la página: la herramienta no toca una entrada que ya está.")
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


def write_news(changelog_path, version, page_path):
    """Writes the entry of version into the news page in its turn, and its index of versions again. Returns False if
    the page already has the entry: then nothing is touched, and main says if the index lacks it.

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
    entry = news_entry(changelog, version, areas_of(page))
    older = next((m for m in entries if _number(m.group(1)) < _number(version)), None)
    if older:
        page = page[:older.start()] + entry + "\n" + page[older.start():]
    else:
        page = page.rstrip("\n") + "\n\n" + entry
    # An entry with nothing to publish adds only its title, which whoever publishes the version takes out.
    nothing = not entry.split("\n", 1)[1].strip()
    with open(page_path, "w", encoding="utf-8") as f:
        f.write(page if nothing else with_index(page))
    return True


def main(argv):
    args = argv[1:]
    options = {"--changelog": None, "--version": None, "--page": "docs/news/index.md"}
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
    try:
        written = write_news(options["--changelog"], version, page)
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
