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
the page is public. Each item of the changelog ends with the issue keys it comes from; the
entry leaves them out. The entries of the page go from the newest version to the oldest, and the new one is placed in
its turn. The page path is relative to the folder where the tool runs, the root of the repository.

An entry already on the page is not touched, because links may have been added to it by hand: the tool says so and
exits with 0. Nothing is written if the version is not in the changelog or if something that looks like an issue key
is left after removing the trailing ones: the tool says why and exits with 1. A path that cannot be read or a wrong
argument exits with 2. It uses the standard library only, so that it runs with any Python 3.11 outside the venv.
"""
import re
import sys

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
ENTRY = re.compile(r"^## (\d+\.\d+\.\d+) · ", re.MULTILINE)
KEY = r"\b[A-Z][A-Z0-9]+-\d+\b"
LOOKS_LIKE_KEY = re.compile(KEY)
# Technical names written like a key, which are not one: UTF-8, ISO-8859-1, CVE-2026-1234.
NOT_KEYS = ("UTF", "ISO", "IEC", "CVE", "CWE", "RFC", "SHA", "EN", "UNE", "ECMA")
# The keys that close an item: after a space on its last line, or alone on a line of their own, separated by commas,
# and followed by the end of the item, which is a line that does not continue it or the end of the text.
SEPARATOR = r"(?:[ \t]+|[ \t]*\n[ \t]+)"
TRAILING_KEYS = re.compile(rf"{SEPARATOR}{KEY}(?:,{SEPARATOR}{KEY})*[ \t]*(?=\n(?![ \t]+\S)|\Z)")


class NewsError(Exception):
    """The entry cannot be written; the message says why, in Spanish."""


def _is_key(text):
    return text.split("-")[0] not in NOT_KEYS


def strip_keys(text):
    """Returns text without the issue keys that close each of its items, keeping its lines as they are."""
    def strip(match):
        keys = LOOKS_LIKE_KEY.findall(match.group(0))
        return "" if all(_is_key(key) for key in keys) else match.group(0)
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


def news_entry(changelog, version):
    """Returns the entry of version for the news page, from the text of the changelog.

    Raises NewsError if the version is not in the changelog or if something that looks like an issue key is left.
    """
    release, section = _section(changelog, version)
    subsections = list(SUBSECTION.finditer(section))
    kept = [_tight(_without_institutions(m.group(0))) for m in subsections
            if m.group(0).splitlines()[0][len("### "):].strip() not in LEFT_OUT]
    kept = [text for text in kept if ITEM.search(text)]
    if not kept:
        raise NewsError(f"La versión {version} no tiene nada que publicar: todo es «Seguridad», «Defectos conocidos» "
                        "o trata de varias instituciones. Si hace falta, escribe a mano su entrada en la página.")
    intro = section[:subsections[0].start()] if subsections else section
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


def write_news(changelog_path, version, page_path):
    """Writes the entry of version into the news page in its turn. Returns False if the page already has it.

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
    entry = news_entry(changelog, version)
    older = next((m for m in entries if _number(m.group(1)) < _number(version)), None)
    if older:
        page = page[:older.start()] + entry + "\n" + page[older.start():]
    else:
        page = page.rstrip("\n") + "\n\n" + entry
    with open(page_path, "w", encoding="utf-8") as f:
        f.write(page)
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
            left_out = institution_items(f.read(), version)
        if left_out:
            print(f"Fuera, por hablar de varias instituciones ({len(left_out)}). Si alguna sirve a todas las "
                  "instalaciones, se escribe a mano sin esa parte:")
            for line in left_out:
                print(f"  - {line}")
    else:
        print(f"{page} ya tiene la entrada de la versión {version}; no se toca.")
        with open(page, encoding="utf-8") as f:
            if not re.search(rf"^## {re.escape(version)} .*\{{\s*#{re.escape(version)}\s*\}}[ \t]*$", f.read(),
                             re.MULTILINE):
                print(f"Le falta su dirección fija: añade «{{ #{version} }}» al final de su título.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
