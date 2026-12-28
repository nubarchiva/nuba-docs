#!/usr/bin/env python3
"""Checks that the theme installed is the version that the pieces of our own were written for.

    python3 tools/check_theme.py

Three pieces depend on how that version is made inside, and with another one they may stop working without any error:

- docs/assets/javascripts/search-es.js translates the search, which the theme only has in English, label by label.
- docs/assets/stylesheets/reading.css and docs/assets/javascripts/reading.js change the width of the page and fold its
  columns, through the classes and the measures of the layout of the theme.
- theme/ replaces two templates: main.html, the title of the home page and what the reader chose, and partials/content.html, a copy of the one of
  the theme with the reader tag above the title.

To take a new version: compare theme/partials/content.html with the one of the theme, in
zensical_ui/templates/partials/content.html of the virtual environment; open the search of the site, with and without
results and with the filters, and see that no label is in English; hide each column and widen the text in a window of
1366 px and in one of 1920; then write the version in THEME.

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
    return (f"{PACKAGE} es la {installed}, y la traducción del buscador, el ancho de la página y las plantillas de theme/ están hechos para "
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
