#!/usr/bin/env python3
"""Checks that the menu of the site and its pages match: Zensical builds without a word a page that the menu leaves out
and a menu that names a page that does not exist. It also checks that every level of the menu can be read at a glance.

    python3 tools/check_nav.py [mkdocs.yml]

Reads nav from mkdocs.yml and the pages from docs/, next to it. An entry of nav is a page, as a file path inside docs/,
an address of another site or a list of entries, each alone or under its title. A list with an index.md is an area, and
one without it, inside an area, is a group: it only orders the menu. An area has ten entries at most, without its home
page, and a group eight. An area that passes its limit is split into groups.

Prints one line per problem and exits with 1 if there is any, or with 2 if mkdocs.yml or docs/ cannot be read. It runs
before the site is built.
"""
import os
import sys

import yaml

AREA_ENTRIES = 10
GROUP_ENTRIES = 8


class _ConfigLoader(yaml.SafeLoader):
    """Safe loader that takes the Python names of mkdocs.yml, such as the emoji index, as plain text."""


_ConfigLoader.add_multi_constructor("tag:yaml.org,2002:python/name:", lambda loader, suffix, node: suffix)


def check(config):
    """Returns the problems between the nav of config and the pages of docs/, one per line.

    Raises FileNotFoundError if config or docs/ do not exist and ValueError if config has no nav.
    """
    with open(config, encoding="utf-8") as f:
        try:
            settings = yaml.load(f, Loader=_ConfigLoader)
        except yaml.YAMLError as e:
            raise ValueError(f"{config} no se puede leer: {e}") from e
    if not isinstance(settings, dict) or not isinstance(settings.get("nav"), list):
        raise ValueError(f"{config} no tiene el menú, nav")
    docs = os.path.join(os.path.dirname(os.path.abspath(config)), "docs")
    if not os.path.isdir(docs):
        raise FileNotFoundError(f"no existe la carpeta de páginas {docs}")
    pages = _pages(docs)
    menu, errors = [], []
    _walk(settings["nav"], "nav", menu, errors)
    for path in menu:
        if path not in pages:
            errors.append(f"{path}: el menú la nombra y no está en docs/")
    for path in sorted(pages - set(menu)):
        errors.append(f"{path}: la página no está en el menú; añádela a nav en mkdocs.yml")
    return errors


def _pages(docs):
    return {os.path.relpath(os.path.join(folder, name), docs).replace(os.sep, "/")
            for folder, _, names in os.walk(docs) for name in names if name.endswith(".md")}


def _walk(entry, title, menu, errors):
    """Adds to menu the pages under entry, and to errors the entries that lead nowhere. title is the one above entry."""
    if isinstance(entry, str) and entry.strip():
        if "://" not in entry:
            menu.append(entry)
    elif isinstance(entry, list) and entry:
        _check_length(entry, title, errors)
        for item in entry:
            _walk(item, title, menu, errors)
    elif isinstance(entry, dict) and entry:
        for name, value in entry.items():
            _walk(value, name, menu, errors)
    else:
        errors.append(f"«{title}»: el menú tiene una entrada que no lleva a ninguna página")


def _check_length(entries, title, errors):
    """Adds to errors the list of entries that passes its limit. The nav itself, whose title is nav, counts as an area."""
    tasks = [e for e in entries if not (isinstance(e, str) and os.path.basename(e) == "index.md")]
    if title == "nav" or len(tasks) < len(entries):
        if len(tasks) > AREA_ENTRIES:
            errors.append(f"«{title}»: tiene {len(tasks)} entradas seguidas en el menú, y el tope son {AREA_ENTRIES}; "
                          "reparte sus páginas en grupos en nav, en mkdocs.yml")
    elif len(tasks) > GROUP_ENTRIES:
        errors.append(f"«{title}»: tiene {len(tasks)} entradas seguidas en el menú, y el tope de un grupo son "
                      f"{GROUP_ENTRIES}; repártelas en más grupos en nav, en mkdocs.yml")


def main(argv):
    if len(argv) > 2:
        print(__doc__.strip().splitlines()[3].strip(), file=sys.stderr)
        return 2
    try:
        errors = check(argv[1] if len(argv) == 2 else "mkdocs.yml")
    except (OSError, ValueError) as e:
        print(e, file=sys.stderr)
        return 2
    for error in errors:
        print(error)
    if errors:
        print(f"{len(errors)} problema(s) en el menú del sitio.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
