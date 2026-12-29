#!/usr/bin/env python3
"""Checks that the theme installed is the version that the pieces of our own were written for.

    python3 tools/check_theme.py

Five pieces depend on how that version is made inside, and with another one they may stop working without any error:

- docs/assets/javascripts/search-es.js translates the search, which the theme only has in English, label by label.
- docs/assets/javascripts/search-worker.js, which theme/main.html loads in front of the search of the theme, completes a
  short list of results with the closest pages. It speaks the messages of that search and reads its index.
- docs/assets/stylesheets/reading.css and docs/assets/javascripts/reading.js change the width of the page and fold its
  columns, through the classes and the measures of the layout of the theme.
- docs/assets/javascripts/menu-groups.js makes a button of each group of the menu, which the theme draws as a label.
- theme/ replaces four templates: main.html, the title of the home page, what the reader chose and the search;
  partials/content.html, a copy of the one of the theme with the reader tag above the title; partials/path-item.html, a
  copy in which a group of the menu, which has no page of its own, has no link; and 404.html, the page of an address that
  does not exist, whose button presses the one of the search in the header.

To take a new version: compare content.html and path-item.html, in theme/partials/, with the ones of the theme, in
zensical_ui/templates/partials/ of the virtual environment; open the search of the site, with and without results and
with the filters, and see that no label is in English; search «mover carpeta a otra serie», which has to give the
closest pages, and «publicar», whose list has to grow when it is scrolled to its end; hide each column in a window of
1366 px and in one of 1920; open and close a group of the menu with the space bar; open an address that does not exist and
search from its button; then write the version in THEME.

Exits with 1 and says what to do if the version is another. It runs before the site is built.
"""
import sys
from importlib.metadata import PackageNotFoundError, version

PACKAGE = "zensical-ui"
THEME = "0.0.47"


def check(installed):
    """Returns the problem of the theme, or "" if it is right. installed is its version, or None if it is missing."""
    if installed == THEME:
        return ""
    if installed is None:
        return f"falta {PACKAGE}: instala las dependencias con pip install -r requirements.txt"
    return (f"{PACKAGE} es la {installed}, y el buscador, el ancho de la página y las plantillas de theme/ están hechos para "
            f"la {THEME}: sigue los pasos de tools/check_theme.py para pasar a la nueva")


def main():
    try:
        installed = version(PACKAGE)
    except PackageNotFoundError:
        installed = None
    problem = check(installed)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
