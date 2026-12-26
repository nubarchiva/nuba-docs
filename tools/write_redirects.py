#!/usr/bin/env python3
"""Writes into a built site a redirect page for every address of redirects.yml.

    python3 tools/write_redirects.py <site> [--redirects redirects.yml] [--docs docs]

redirects.yml maps each old page to its new one, both as file paths inside docs/. For each line, the redirect goes
where Zensical wrote the old page with use_directory_urls: a/b.md at a/b/index.html and a/index.md at a/index.html. It
leads to the new page with a relative address, because the same site is also published under /preview/, and keeps
the #anchor of the address. It is not indexed and says in Spanish where the page is now, with the title of the new
page when it has one.

Nothing is written if any line fails: the new page does not exist in docs/, the old one still does, or the site
already has a file where the redirect goes. Prints one line per problem and exits with 1 if there is any, or with 2 if
a path cannot be read. It runs after the site is built and does not depend on the site generator.
"""
import html
import json
import os
import posixpath
import sys

import yaml

from check_pages import FENCE, HEADER, TITLE, _UniqueKeyLoader

PAGE = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>{title}</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{href}">
<script>location.replace({script_href} + location.hash);</script>
<meta http-equiv="refresh" content="0; url={href}">
</head>
<body>
<p>{sentence}</p>
</body>
</html>
"""


def load_redirects(path):
    """Returns the lines of the redirect map as (old page, new page) pairs, in the order of the file.

    Raises ValueError if the file is not a map of page paths inside docs/.
    """
    with open(path, encoding="utf-8") as f:
        try:
            redirects = yaml.load(f, Loader=_UniqueKeyLoader) or {}
        except yaml.YAMLError as e:
            raise ValueError(f"{path} no se puede leer: {getattr(e, 'problem', None) or e}") from e
    if not isinstance(redirects, dict):
        raise ValueError(f"{path}: cada línea es «página antigua: página nueva»")
    for old, new in redirects.items():
        if not (_is_page(old) and _is_page(new)):
            raise ValueError(f"{path}: «{old}: {new}» no vale; cada línea es «página antigua: página nueva», con las "
                             "rutas de los ficheros .md dentro de docs/")
    return list(redirects.items())


def _is_page(path):
    return (isinstance(path, str) and path.endswith(".md") and not path.startswith("/")
            and ".." not in path.split("/"))


def old_page_file(page):
    """The file of the built site where Zensical writes page with use_directory_urls."""
    return page_url(page) + "index.html"


def page_url(page):
    """The address of page inside the site, as Zensical gives it with use_directory_urls: a folder, or "" for the home."""
    stem = page[:-len(".md")]
    if stem == "index":
        return ""
    if stem.endswith("/index"):
        return stem[:-len("index")]
    return stem + "/"


def write_redirects(site, redirects, docs="docs"):
    """Writes the redirect pages of the map redirects into site, or none if any line fails.

    Returns the problems, one per line. Raises FileNotFoundError if site or docs are not folders.
    """
    for folder in (site, docs):
        if not os.path.isdir(folder):
            raise FileNotFoundError(f"no existe la carpeta {folder}")
    errors = []
    pages = {}
    for old, new in load_redirects(redirects):
        target = old_page_file(old)
        if not os.path.isfile(os.path.join(docs, new)):
            errors.append(f"{old}: lleva a {new}, que no existe en docs/")
        if os.path.exists(os.path.join(docs, old)):
            errors.append(f"{old}: la página sigue en docs/; una dirección tiene su página o su salto, no los dos")
        if os.path.exists(os.path.join(site, target)) or target in pages:
            errors.append(f"{old}: el sitio ya tiene {target}, donde va su salto")
        pages[target] = new
    if errors:
        return errors
    for old, new in load_redirects(redirects):
        full = os.path.join(site, old_page_file(old))
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8") as f:
            f.write(_redirect_page(old, new, _title(os.path.join(docs, new))))
    return []


def _redirect_page(old, new, title):
    href = posixpath.relpath(page_url(new) or ".", page_url(old) or ".")
    href = "./" if href == "." else href + "/"
    link = f'<a href="{html.escape(href)}">{html.escape(title or "la página nueva")}</a>'
    sentence = f"Esta página ha cambiado de dirección. Ahora está en {link}."
    return PAGE.format(title=html.escape(title or "Esta página ha cambiado de dirección"), href=html.escape(href),
                       script_href=json.dumps(href).replace("<", "\\u003c"), sentence=sentence)


def _title(path):
    with open(path, encoding="utf-8-sig") as f:
        text = f.read()
    header = HEADER.match(text)
    title = TITLE.search(FENCE.sub("", text[header.end():] if header else text))
    if not title:
        return None
    return " ".join((title.group(1) or title.group(2)).replace("*", "").replace("`", "").split())


def main(argv):
    args = argv[1:]
    options = {"--redirects": "redirects.yml", "--docs": "docs"}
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
        errors = write_redirects(args[0], options["--redirects"], options["--docs"])
    except (OSError, ValueError) as e:
        print(e, file=sys.stderr)
        return 2
    for error in errors:
        print(f"{options['--redirects']}: {error}")
    if errors:
        print(f"{len(errors)} problema(s) en los saltos; no se ha escrito ninguno.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
