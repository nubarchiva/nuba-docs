#!/usr/bin/env python3
"""Checks every page of the guide against the rules of GUIA-DE-ESTILO.md that a machine can check.

    python3 tools/check_pages.py [docs] [--limits tools/limits.yml]

Each page under docs/ starts with a YAML header that says what kind of page it is (type), who it is for (audience,
except the news page), the site tab of that reader (tags) and may say since which version it holds (since). The site
home, docs/index.md, and docs/assets/ are left out.

The title of each entry of a news page, «## 2.26.18 · 3 de diciembre de 2026 { #2.26.18 }», ends with its fixed
address, the version, because the changelog of each installation links to news/#2.26.18. A news page with such an
entry has the index of versions that tools/write_news.py writes under the introduction, between its two marks, and the
index leads to each of those entries.

Besides the header, a page other than the news page has at most 600 words after the header, counted like `wc -w`, and
a home page links at most eight distinct tasks of its folder. tools/limits.yml lists the pages that may pass either
limit for now, each with its reason. The list only shrinks: a listed page that no longer passes its limit, or that does
not exist, gets a warning to take it out of the list. It is only a warning, so that a page that gets better never
stops the site from being published.

Prints one line per problem and exits with 1 if there is any, or with 2 if docs or the limits file cannot be read.
Prints each warning on the error output, also as a GitHub Actions annotation when it runs there, and does not fail
for it.
It runs before the site is built and does not depend on the site generator: it reads the Markdown files only.
"""
import os
import posixpath
import re
import sys

import yaml

AUDIENCES = ("visitor", "archivist", "administrator", "operator")
# The site tab of each reader: a page names it in «tags» so that the site files it under that tab.
TABS = {
    "visitor": "Consultar el catálogo",
    "archivist": "Trabajar en el archivo",
    "administrator": "Administrar",
    "operator": "Mantener la instalación",
}
TYPES = ("task", "concept", "reference", "area", "audience", "news")
# Home pages of an area or of a reader: each one is the index.md of its folder.
HOME_TYPES = ("area", "audience")
FIELDS = ("audience", "type", "tags", "since", "hide")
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
# The title of an entry of a news page: «## 2.26.18 · 3 de diciembre de 2026 { #2.26.18 }».
# An urgent correction has four numbers, «2.26.19.1», and an entry of its own.
# Also an entry written by hand with another title, such as «## 2.26.18», so that it does not go without its address.
NEWS_ENTRY = re.compile(r"^## (\d+\.\d+\.\d+(?:\.\d+)?)(?=[ \t]|$)(.*)$", re.MULTILINE)
# The index of versions of a news page, as tools/write_news.py writes it.
NEWS_INDEX = re.compile(r"<!-- versions:begin -->(.*?)<!-- versions:end -->", re.DOTALL)
MAX_WORDS = 600
MAX_TASKS = 8
# A word is what `wc -w` counts: a run of characters between ASCII spaces, tabs and line breaks.
WORD = re.compile(r"[^ \t\n\r\f\v]+")
# The target of an inline link, [text](target "title") or [text](<target>), and of a reference definition, [n]: target.
LINK = re.compile(r"\]\(\s*(?:<([^>\n]*)>|([^)\s]+))|^ {0,3}\[[^\]\n]+\]:[ \t]*<?([^\s>]+)", re.MULTILINE)
LIMITS_FILE = "tools/limits.yml"
LIMITS = {"words": "palabras", "tasks": "tareas"}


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


def check(docs, limits=None):
    """Returns the problems found in the pages under docs and the warnings about the limits file, each a list of
    lines prefixed by the page path.

    limits is the path of the file with the pages that may pass a limit (tools/limits.yml), or None for none.
    Raises FileNotFoundError if docs or limits do not exist, so that a wrong path never passes as a clean guide, and
    ValueError if the limits file is not a list of pages with their reason.
    """
    if not os.path.isdir(docs):
        raise FileNotFoundError(f"no existe la carpeta de páginas {docs}")
    allowed = _load_limits(limits) if limits else {name: {} for name in LIMITS}
    problems = {}
    warnings = {}
    pages = {}
    for path in sorted(_pages(docs)):
        try:
            with open(os.path.join(docs, path), encoding="utf-8-sig") as f:
                text = f.read()
        except UnicodeDecodeError:
            problems[path] = ["no está guardada en UTF-8"]
            continue
        problems[path], pages[path] = _check_page(path, text)
    kinds = {path: page[0] for path, page in pages.items() if page}
    for path, page in pages.items():
        if page:
            over, stale = _check_limits(path, page, kinds, allowed)
            problems[path].extend(over)
            warnings.setdefault(path, []).extend(stale)
    for name, listed in allowed.items():
        for path in listed:
            if path not in kinds:
                warnings.setdefault(path, []).append(f"no existe esa página: quítala de «{name}» en {LIMITS_FILE}")
    return _lines(problems), _lines(warnings)


def _lines(found):
    return [f"{path}: {line}" for path in sorted(found) for line in found[path]]


def _load_limits(path):
    if not os.path.isfile(path):
        raise FileNotFoundError(f"no existe el fichero de excepciones a los topes {path}")
    with open(path, encoding="utf-8") as f:
        try:
            limits = yaml.load(f, Loader=_UniqueKeyLoader) or {}
        except yaml.YAMLError as e:
            raise ValueError(f"{path} no se puede leer: {getattr(e, 'problem', None) or e}") from e
    if not isinstance(limits, dict) or any(name not in LIMITS for name in limits):
        raise ValueError(f"{path} tiene solo las listas {' y '.join(LIMITS)}")
    allowed = {}
    for name in LIMITS:
        listed = limits.get(name) or {}
        if not isinstance(listed, dict) or not all(isinstance(page, str) and isinstance(reason, str) and reason.strip()
                                                   for page, reason in listed.items()):
            raise ValueError(f"{path}: cada línea de «{name}» es «página: motivo», con la ruta dentro de docs/")
        allowed[name] = listed
    return allowed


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
    """Returns the problems of the page on its own, and its type and body for the limits, or None if it has no
    readable header."""
    match = HEADER.match(text)
    if not match:
        return ["no empieza por la cabecera entre dos líneas «---» (GUIA-DE-ESTILO.md, «La cabecera de la página»)"], None
    try:
        header = yaml.load(match.group(1), Loader=_UniqueKeyLoader)
    except yaml.YAMLError as e:
        return [f"la cabecera no se puede leer: {getattr(e, 'problem', None) or e}"], None
    if not isinstance(header, dict):
        return ["la cabecera tiene que ser una lista de campos «nombre: valor»"], None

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
    tags = header.get("tags")
    if kind == "news":
        if "tags" in header:
            problems.append("«Novedades» es para todos los lectores: su cabecera no lleva «tags»")
    elif audience in AUDIENCES and tags != [TABS[audience]]:
        expected = f"«tags: [{TABS[audience]}]», la pestaña de su lector"
        if "tags" not in header:
            problems.append(f"falta el campo «tags» en la cabecera: {expected}")
        else:
            shown = f"[{', '.join(map(str, tags))}]" if isinstance(tags, list) else _shown(tags)
            problems.append(f"«tags: {shown}» no vale; para «audience: {audience}» es {expected}")
    hidden = header.get("hide", [])
    if "hide" in header and not (isinstance(hidden, list) and hidden and all(h in HIDDEN for h in hidden)):
        problems.append(f"«hide» es una lista con {' o '.join(HIDDEN)}, o los dos")
    if "since" in header and not VERSION.fullmatch(str(_shown(header["since"]))):
        problems.append(f"«since: {_shown(header['since'])}» no es una versión como 2.26.18")

    is_index = path == "index.md" or path.endswith("/index.md")
    if kind in HOME_TYPES and not is_index:
        problems.append("una portada se llama index.md, en su carpeta")
    # «Novedades» is news/index.md, so that its address is /news/; the news of a module are other pages of news/.
    if is_index and kind in TYPES and kind not in HOME_TYPES and not (kind == "news" and path == "news/index.md"):
        problems.append(f"un index.md es una portada: su tipo es «area» o «audience», no «{kind}»")
    if kind == "news":
        problems += _check_news_entries(FENCE.sub("", text[match.end():]))
    if kind == "task":
        title = TITLE.search(FENCE.sub("", text[match.end():]))
        if not title:
            problems.append("una tarea necesita un título «# …»")
        else:
            word = FIRST_WORD.search(title.group(1) or title.group(2))
            first = word.group(0) if word else title.group(1) or title.group(2)
            if not INFINITIVE.fullmatch(first):
                problems.append(f"el título de una tarea empieza por un infinitivo, y «{first}» no lo es")
    return problems, (kind, text[match.end():])


def _check_news_entries(body):
    problems = []
    seen = set()
    index = NEWS_INDEX.search(body)
    addressed = [m.group(1) for m in NEWS_ENTRY.finditer(body)
                 if re.search(rf"\{{\s*#{re.escape(m.group(1))}\s*\}}$", m.group(2).rstrip())]
    if addressed and not index:
        problems.append("le falta el índice de versiones de arriba, entre «<!-- versions:begin -->» y "
                        "«<!-- versions:end -->»: lo escribe tools/write_news.py con la próxima versión, o se escribe a "
                        "mano como en las demás páginas de «Novedades»")
    for entry in NEWS_ENTRY.finditer(body):
        version, address = entry.group(1), f"{{ #{entry.group(1)} }}"
        if version in seen:
            problems.append(f"la entrada de la versión {version} está dos veces")
            continue
        seen.add(version)
        if not re.search(rf"\{{\s*#{re.escape(version)}\s*\}}$", entry.group(2).rstrip()):
            problems.append(f"el título de la entrada de la versión {version} no acaba en su dirección fija, "
                            f"«{address}», a la que lleva el changelog de cada instalación")
        elif index and f"](#{version})" not in index.group(1):
            problems.append(f"el índice de versiones de arriba no lleva a la {version}: lo rehace "
                            f"tools/write_news.py, o se añade a mano «[{version}](#{version})» en la línea de su año")
    return problems


def _check_limits(path, page, kinds, allowed):
    """Returns the limits the page passes without being listed, and the lists it is in although it fits."""
    kind, body = page
    problems = []
    stale = []
    words = None if kind == "news" else len(WORD.findall(body))
    if words is not None and words > MAX_WORDS and path not in allowed["words"]:
        problems.append(f"tiene {words} palabras sin la cabecera; el tope es {MAX_WORDS} (GUIA-DE-ESTILO.md, "
                        "«Extensión máxima»)")
    if path in allowed["words"] and (words is None or words <= MAX_WORDS):
        stale.append(f"ya cumple el tope de {MAX_WORDS} palabras: quítala de «words» en {LIMITS_FILE}")
    tasks = len(_linked_tasks(path, body, kinds)) if kind in HOME_TYPES else None
    if tasks is not None and tasks > MAX_TASKS and path not in allowed["tasks"]:
        problems.append(f"la portada lista {tasks} tareas; lista ocho como mucho (GUIA-DE-ESTILO.md, «Tipos de página»)")
    if path in allowed["tasks"] and (tasks is None or tasks <= MAX_TASKS):
        stale.append(f"ya cumple el tope de {MAX_TASKS} tareas por portada: quítala de «tasks» en {LIMITS_FILE}")
    return problems, stale


def _linked_tasks(home, body, kinds):
    """The distinct task pages of the folder of home, or of its subfolders, that its body links to."""
    folder = posixpath.dirname(home)
    tasks = set()
    for match in LINK.finditer(FENCE.sub("", body)):
        target = re.split(r"[#?]", next(group for group in match.groups() if group is not None), maxsplit=1)[0]
        if not target.endswith(".md") or target.startswith("/") or "://" in target:
            continue
        linked = posixpath.normpath(posixpath.join(folder, target))
        if (not folder or linked.startswith(folder + "/")) and kinds.get(linked) == "task":
            tasks.add(linked)
    return tasks


def main(argv):
    args = argv[1:]
    limits = os.path.join(os.path.dirname(os.path.abspath(__file__)), "limits.yml")
    if "--limits" in args:
        at = args.index("--limits")
        if at + 1 >= len(args):
            print("falta la ruta tras --limits", file=sys.stderr)
            return 2
        limits = args[at + 1]
        del args[at:at + 2]
    docs = args[0] if args else "docs"
    try:
        errors, warnings = check(docs, limits)
    except (FileNotFoundError, ValueError) as e:
        print(e, file=sys.stderr)
        return 2
    for warning in warnings:
        print(f"aviso: {docs}/{warning}", file=sys.stderr)
        if os.environ.get("GITHUB_ACTIONS") == "true":
            print(f"::warning file={LIMITS_FILE}::{docs}/{warning}")
    for error in errors:
        print(f"{docs}/{error}")
    if errors:
        print(f"{len(errors)} problema(s) en las páginas.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
