#!/usr/bin/env python3
"""Checks that a built site still answers every address that someone may have saved or linked.

    python3 tools/check_site.py <site> [--published tools/published.txt] [--redirects redirects.yml]

published.txt lists the addresses, one per line, with / for the home and # for comments. Each one needs a file in the
site: its page or the redirect that tools/write_redirects.py writes. Each line of redirects.yml needs its redirect in
the site, and the page it leads to.

404.html, the page of an address that does not exist, has to be the one of theme/404.html and not the one of the theme,
which is in English, and to link the home in its text with an absolute address, because it answers at any depth.

Prints one line per problem and exits with 1 if there is any, or with 2 if a path cannot be read. It runs after the
site is built and the redirects are written, and does not depend on the site generator.
"""
import os
import posixpath
import sys
from html.parser import HTMLParser

from write_redirects import load_redirects, old_page_file, page_url


def published_file(address):
    """The file of the built site that answers address: its index.html if it is a folder."""
    path = address.strip("/")
    if not path:
        return "index.html"
    if address.endswith("/") or "." not in posixpath.basename(path):
        return path + "/index.html"
    return path


class NotFoundPage(HTMLParser):
    """Reads the page of an address that does not exist: the home that its logo links, and its own text and links."""

    def __init__(self, html):
        super().__init__()
        self.home = None
        self.text = ""
        self.links = []
        self.in_article = False
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "article":
            self.in_article = True
        elif tag == "a" and self.in_article:
            self.links.append(attrs.get("href"))
        elif tag == "a" and self.home is None and "md-logo" in (attrs.get("class") or "").split():
            self.home = attrs.get("href")

    def handle_endtag(self, tag):
        if tag == "article":
            self.in_article = False

    def handle_data(self, data):
        if self.in_article:
            self.text += data


def check_not_found(site):
    """Returns the problems of the page of an address that does not exist, one per line."""
    path = os.path.join(site, "404.html")
    if not os.path.isfile(path):
        return ["404.html: el sitio no tiene la página de una dirección que no existe; sale de theme/404.html"]
    with open(path, encoding="utf-8") as f:
        page = NotFoundPage(f.read())
    errors = []
    if "not found" in page.text.lower():
        errors.append("404.html: es la página del tema, en inglés, y no la de theme/404.html")
    if not (page.home or "").startswith("/") or page.home not in page.links:
        errors.append("404.html: su texto no enlaza la portada con una dirección que empiece por /; revisa theme/404.html")
    return errors


def check(site, published, redirects):
    """Returns the problems of the built site, one per line. Raises FileNotFoundError if site is not a folder."""
    if not os.path.isdir(site):
        raise FileNotFoundError(f"no existe la carpeta del sitio {site}")
    errors = []
    with open(published, encoding="utf-8") as f:
        addresses = [line.strip() for line in f if line.strip() and not line.strip().startswith("#")]
    for address in addresses:
        if not os.path.isfile(os.path.join(site, published_file(address))):
            errors.append(f"{address}: la dirección está publicada y el sitio no tiene ni su página ni un salto; "
                          "si la página se ha movido o retirado, añade su línea a redirects.yml")
    for old, new in load_redirects(redirects):
        if not os.path.isfile(os.path.join(site, old_page_file(old))):
            errors.append(f"{old}: falta su salto en el sitio; lo escribe tools/write_redirects.py")
        if not os.path.isfile(os.path.join(site, page_url(new) + "index.html")):
            errors.append(f"{old}: su salto lleva a {new}, que no está en el sitio construido")
    return errors + check_not_found(site)


def main(argv):
    args = argv[1:]
    options = {"--published": "tools/published.txt", "--redirects": "redirects.yml"}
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
        errors = check(args[0], options["--published"], options["--redirects"])
    except (OSError, ValueError) as e:
        print(e, file=sys.stderr)
        return 2
    for error in errors:
        print(error)
    if errors:
        print(f"{len(errors)} problema(s) en el sitio construido.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
