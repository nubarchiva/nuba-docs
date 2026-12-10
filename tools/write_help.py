#!/usr/bin/env python3
"""Writes into a built site the page that each help identifier of help.yml asks for.

    python3 tools/write_help.py <site> [--help-map help.yml] [--docs docs]

The application asks for the help of a screen by an identifier, area.screen (users.create), at help/<identifier>/.
help.yml says which page of docs/ answers each identifier and each area. For each line, this writes at
help/<identifier>/index.html a page that leads to that page with a relative address, because the same site is also
published under /preview/, and keeps the #anchor of the address. An identifier the map does not know gets the «not
found» page, whose script (docs/assets/javascripts/help-fallback.js) leads to the page of its area.

Nothing is written if any line fails: an identifier is malformed or repeated, a screen has no line for its area, the
page does not exist in docs/, or the site already has a file where the identifier goes. Prints one line per problem
and exits with 1 if there is any, or with 2 if a path cannot be read. It runs after the site is built and does not
depend on the site generator.
"""
import html
import json
import os
import posixpath
import re
import sys

import yaml

from check_pages import _UniqueKeyLoader
from write_redirects import PAGE, _is_page, _title, page_url

IDENTIFIER = re.compile(r"[a-z][a-z0-9-]*(\.[a-z][a-z0-9-]*)?\Z")


def help_file(identifier):
    """The file of the built site that answers identifier."""
    return f"help/{identifier}/index.html"


def load_help(path):
    """Returns the lines of the help map as (identifier, page) pairs, in the order of the file.

    Raises ValueError if the file is not a map of well-formed identifiers to page paths inside docs/, or if the
    identifier of a screen has no line for its area.
    """
    with open(path, encoding="utf-8") as f:
        try:
            lines = yaml.load(f, Loader=_UniqueKeyLoader) or {}
        except yaml.YAMLError as e:
            raise ValueError(f"{path} no se puede leer: {getattr(e, 'problem', None) or e}") from e
    if not isinstance(lines, dict):
        raise ValueError(f"{path}: cada línea es «identificador: página»")
    for identifier, page in lines.items():
        if not (isinstance(identifier, str) and IDENTIFIER.match(identifier)):
            raise ValueError(f"{path}: «{identifier}» no vale como identificador; es un área o un área y una pantalla "
                             "separadas por un punto, en minúsculas y con guiones: users, users.create")
        if not _is_page(page):
            raise ValueError(f"{path}: «{identifier}: {page}» no vale; la página es la ruta de un fichero .md dentro "
                             "de docs/")
        area = identifier.split(".")[0]
        if area not in lines:
            raise ValueError(f"{path}: {identifier} no tiene la línea de su área, «{area}», adonde lleva un "
                             f"identificador de {area} que el mapa no conoce")
    return list(lines.items())


def write_help(site, help_map, docs="docs"):
    """Writes the page of each identifier of help_map into site, or none if any line fails.

    Returns the problems, one per line. Raises FileNotFoundError if site or docs are not folders.
    """
    for folder in (site, docs):
        if not os.path.isdir(folder):
            raise FileNotFoundError(f"no existe la carpeta {folder}")
    lines = load_help(help_map)
    errors = []
    for identifier, page in lines:
        if not os.path.isfile(os.path.join(docs, page)):
            errors.append(f"{identifier}: lleva a {page}, que no existe en docs/")
        if os.path.exists(os.path.join(site, help_file(identifier))):
            errors.append(f"{identifier}: el sitio ya tiene {help_file(identifier)}, donde va su página de ayuda")
    if errors:
        return errors
    for identifier, page in lines:
        full = os.path.join(site, help_file(identifier))
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as f:
            f.write(_help_page(identifier, page, _title(os.path.join(docs, page))))
    return []


def _help_page(identifier, page, title):
    href = posixpath.relpath(page_url(page) or ".", f"help/{identifier}")
    href = "./" if href == "." else href + "/"
    link = f'<a href="{html.escape(href)}">{html.escape(title or "su página de la guía")}</a>'
    return PAGE.format(title=html.escape(title or "Ayuda"), href=html.escape(href),
                       script_href=json.dumps(href).replace("<", "\\u003c"),
                       sentence=f"La ayuda de esta pantalla está en {link}.")


def main(argv):
    args = argv[1:]
    options = {"--help-map": "help.yml", "--docs": "docs"}
    for name in options:
        if name in args:
            at = args.index(name)
            if at + 1 >= len(args):
                print(f"falta la ruta tras {name}", file=sys.stderr)
                return 2
            options[name] = args[at + 1]
            del args[at:at + 2]
    if len(args) != 1:
        print(__doc__.strip().splitlines()[2].strip(), file=sys.stderr)
        return 2
    try:
        errors = write_help(args[0], options["--help-map"], options["--docs"])
    except (OSError, ValueError) as e:
        print(e, file=sys.stderr)
        return 2
    for error in errors:
        print(f"{options['--help-map']}: {error}")
    if errors:
        print(f"{len(errors)} problema(s) en la ayuda; no se ha escrito ninguna página.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
