#!/usr/bin/env bash
# Construye el sitio en <out>: comprueba las páginas, construye con MkDocs en modo estricto, escribe los saltos de
# redirects.yml, la página de cada identificador de ayuda de help.yml y comprueba que el sitio responde a todas
# las direcciones publicadas.
#
#     tools/build_site.sh [--preview] <out>
#
# Con --preview construye la versión en preparación, con mkdocs-preview.yml.
set -euo pipefail

usage="uso: tools/build_site.sh [--preview] <carpeta de salida>"
config=mkdocs.yml
if [ "${1:-}" = "--preview" ]; then
  config=mkdocs-preview.yml
  shift
fi
if [ $# -ne 1 ] || [ -z "$1" ]; then
  echo "$usage" >&2
  exit 2
fi

mkdir -p "$1"
out="$(cd "$1" && pwd)"
cd "$(dirname "$0")/.."

python3 tools/check_pages.py
mkdocs build --strict --config-file "$config" --site-dir "$out"
python3 tools/write_redirects.py "$out"
python3 tools/write_help.py "$out"
python3 tools/check_site.py "$out"
