#!/usr/bin/env python3
"""Checks the header of every page of the guide, as GUIA-DE-ESTILO.md describes it.

    python3 tools/check_pages.py [docs]

Each page under docs/ starts with a YAML header that says who it is for (audience) and what kind of page it is
(type), and may say since which version it holds (since). The site home, docs/index.md, and docs/assets/ are left
out. Prints one line per problem and exits with 1 if there is any.

It runs before the site is built and does not depend on the site generator: it reads the Markdown files only.
"""
import os
import re
import sys

import yaml

AUDIENCES = ("visitor", "archivist", "administrator", "operator")
TYPES = ("task", "concept", "reference", "area")
REQUIRED = ("audience", "type")
OPTIONAL = ("since",)
VERSION = re.compile(r"\d+\.\d+\.\d+")
# A Spanish infinitive, alone or with an attached pronoun: «Publicar», «Darse», «Moverlo».
INFINITIVE = re.compile(r"[a-záéíóúñ]*(ar|er|ir|ír)(se|lo|la|los|las|le|les)?", re.IGNORECASE)
HEADER = re.compile(r"\A---\n(.*?\n)---\n", re.DOTALL)
TITLE = re.compile(r"^# (.+)$", re.MULTILINE)


def check(docs):
    """Returns the problems found in the pages under docs, one per line, prefixed by the page path."""
    errors = []
    for path in sorted(_pages(docs)):
        with open(os.path.join(docs, path), encoding="utf-8") as f:
            text = f.read()
        errors.extend(f"{path}: {problem}" for problem in _check_page(path, text))
    return errors


def _pages(docs):
    for root, dirs, files in os.walk(docs):
        rel_root = os.path.relpath(root, docs)
        if rel_root == "assets" or rel_root.startswith("assets" + os.sep):
            continue
        for name in files:
            path = os.path.normpath(os.path.join(rel_root, name)).replace(os.sep, "/")
            if name.endswith(".md") and path != "index.md":
                yield path


def _check_page(path, text):
    match = HEADER.match(text)
    if not match:
        return ["no empieza por la cabecera entre dos líneas «---» (GUIA-DE-ESTILO.md, «La cabecera de la página»)"]
    try:
        header = yaml.safe_load(match.group(1))
    except yaml.YAMLError as e:
        return [f"la cabecera no se puede leer: {e}"]
    if not isinstance(header, dict):
        return ["la cabecera tiene que ser una lista de campos «nombre: valor»"]

    problems = []
    for field in REQUIRED:
        if field not in header:
            problems.append(f"falta el campo «{field}» en la cabecera")
    for field in header:
        if field not in REQUIRED + OPTIONAL:
            problems.append(f"la cabecera lleva el campo «{field}», que no existe; valen "
                            f"{', '.join(REQUIRED + OPTIONAL)}")
    audience = header.get("audience")
    if "audience" in header and audience not in AUDIENCES:
        problems.append(f"«audience: {audience}» no vale; un solo público de estos: {', '.join(AUDIENCES)}")
    kind = header.get("type")
    if "type" in header and kind not in TYPES:
        problems.append(f"«type: {kind}» no vale; un tipo de estos: {', '.join(TYPES)}")
    if "since" in header and not VERSION.fullmatch(str(header["since"])):
        problems.append(f"«since: {header['since']}» no es una versión como 2.26.18")

    is_index = path == "index.md" or path.endswith("/index.md")
    if kind == "area" and not is_index:
        problems.append("una portada de área se llama index.md, en la carpeta de su área")
    if is_index and kind in TYPES and kind != "area":
        problems.append(f"un index.md es la portada de su área: su tipo es «area», no «{kind}»")
    if kind == "task":
        title = TITLE.search(text[match.end():])
        if not title:
            problems.append("una tarea necesita un título «# …»")
        else:
            first = title.group(1).split()[0]
            if not INFINITIVE.fullmatch(first):
                problems.append(f"el título de una tarea empieza por un infinitivo, y «{first}» no lo es")
    return problems


def main(argv):
    docs = argv[1] if len(argv) > 1 else "docs"
    errors = check(docs)
    for error in errors:
        print(f"{docs}/{error}")
    if errors:
        print(f"{len(errors)} problema(s) en la cabecera de las páginas.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
