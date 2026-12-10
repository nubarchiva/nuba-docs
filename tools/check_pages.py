#!/usr/bin/env python3
"""Checks the header of every page of the guide, as GUIA-DE-ESTILO.md describes it.

    python3 tools/check_pages.py [docs]

Each page under docs/ starts with a YAML header that says what kind of page it is (type), who it is for (audience,
except the news page) and may say since which version it holds (since). The site home, docs/index.md, and docs/assets/ are left
out. Prints one line per problem and exits with 1 if there is any.

It runs before the site is built and does not depend on the site generator: it reads the Markdown files only.
"""
import os
import re
import sys

import yaml

AUDIENCES = ("visitor", "archivist", "administrator", "operator")
TYPES = ("task", "concept", "reference", "area", "audience", "news")
# Home pages of an area or of a reader: each one is the index.md of its folder.
HOME_TYPES = ("area", "audience")
FIELDS = ("audience", "type", "since", "hide")
HIDDEN = ("navigation", "toc")
VERSION = re.compile(r"\d+\.\d+\.\d+")
# Ends like a Spanish infinitive, alone or with up to two attached pronouns: «Publicar», «Darme», «Enviárselo».
# It also takes nouns with that ending, such as «Lugar»: the style guide asks for the rest.
INFINITIVE = re.compile(r"[a-záéíóúüñ]*(ar|er|ir|ár|ér|ír)((me|te|se|nos|os|lo|la|los|las|le|les){1,2})?",
                        re.IGNORECASE)
HEADER = re.compile(r"\A---[ \t]*\n(.*?\n)(?:---|\.\.\.)[ \t]*\n", re.DOTALL)
TITLE = re.compile(r"^# (.+)$|^(\S.*)\n=+[ \t]*$", re.MULTILINE)
FENCE = re.compile(r"^(`{3,}|~{3,}).*?^\1[ \t]*$", re.MULTILINE | re.DOTALL)
FIRST_WORD = re.compile(r"[^\W\d_]+")


class _UniqueKeyLoader(yaml.SafeLoader):
    """Safe loader that rejects a field written twice, which plain YAML would let the last one win."""

    def construct_mapping(self, node, deep=False):
        seen = set()
        for key_node, _ in node.value:
            key = self.construct_object(key_node, deep=deep)
            if not isinstance(key, str):
                raise yaml.constructor.ConstructorError(None, None, "cada campo se nombra con una palabra",
                                                        key_node.start_mark)
            if key in seen:
                raise yaml.constructor.ConstructorError(None, None, f"el campo «{key}» está dos veces",
                                                        key_node.start_mark)
            seen.add(key)
        return super().construct_mapping(node, deep=deep)


def check(docs):
    """Returns the problems found in the pages under docs, one per line, prefixed by the page path.

    Raises FileNotFoundError if docs is not a folder, so that a wrong path never passes as a clean guide.
    """
    if not os.path.isdir(docs):
        raise FileNotFoundError(f"no existe la carpeta de páginas {docs}")
    errors = []
    for path in sorted(_pages(docs)):
        try:
            with open(os.path.join(docs, path), encoding="utf-8-sig") as f:
                text = f.read()
        except UnicodeDecodeError:
            errors.append(f"{path}: no está guardada en UTF-8")
            continue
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


def _shown(value):
    return "" if value is None else value


def _check_page(path, text):
    match = HEADER.match(text)
    if not match:
        return ["no empieza por la cabecera entre dos líneas «---» (GUIA-DE-ESTILO.md, «La cabecera de la página»)"]
    try:
        header = yaml.load(match.group(1), Loader=_UniqueKeyLoader)
    except yaml.YAMLError as e:
        return [f"la cabecera no se puede leer: {getattr(e, 'problem', None) or e}"]
    if not isinstance(header, dict):
        return ["la cabecera tiene que ser una lista de campos «nombre: valor»"]

    problems = []
    kind = header.get("type")
    if "type" not in header:
        problems.append("falta el campo «type» en la cabecera")
    elif kind not in TYPES:
        problems.append(f"«type: {_shown(kind)}» no vale; un tipo de estos: {', '.join(TYPES)}")
    for field in header:
        if field not in FIELDS:
            problems.append(f"la cabecera lleva el campo «{field}», que no existe; valen {', '.join(FIELDS)}")

    audience = header.get("audience")
    if kind == "news":
        if "audience" in header:
            problems.append("«Novedades» es para todos los lectores: su cabecera no lleva «audience»")
    elif "audience" not in header:
        problems.append("falta el campo «audience» en la cabecera")
    elif audience not in AUDIENCES:
        problems.append(f"«audience: {_shown(audience)}» no vale; un solo público de estos: {', '.join(AUDIENCES)}")
    hidden = header.get("hide", [])
    if "hide" in header and not (isinstance(hidden, list) and hidden and all(h in HIDDEN for h in hidden)):
        problems.append(f"«hide» es una lista con {' o '.join(HIDDEN)}, o los dos")
    if "since" in header and not VERSION.fullmatch(str(_shown(header["since"]))):
        problems.append(f"«since: {_shown(header['since'])}» no es una versión como 2.26.18")

    is_index = path == "index.md" or path.endswith("/index.md")
    if kind in HOME_TYPES and not is_index:
        problems.append("una portada se llama index.md, en su carpeta")
    if is_index and kind in TYPES and kind not in HOME_TYPES:
        problems.append(f"un index.md es una portada: su tipo es «area» o «audience», no «{kind}»")
    if kind == "task":
        title = TITLE.search(FENCE.sub("", text[match.end():]))
        if not title:
            problems.append("una tarea necesita un título «# …»")
        else:
            word = FIRST_WORD.search(title.group(1) or title.group(2))
            first = word.group(0) if word else title.group(1) or title.group(2)
            if not INFINITIVE.fullmatch(first):
                problems.append(f"el título de una tarea empieza por un infinitivo, y «{first}» no lo es")
    return problems


def main(argv):
    docs = argv[1] if len(argv) > 1 else "docs"
    try:
        errors = check(docs)
    except FileNotFoundError as e:
        print(e, file=sys.stderr)
        return 2
    for error in errors:
        print(f"{docs}/{error}")
    if errors:
        print(f"{len(errors)} problema(s) en la cabecera de las páginas.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
