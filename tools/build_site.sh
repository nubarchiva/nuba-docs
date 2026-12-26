#!/usr/bin/env bash
# Construye el sitio en <out>: comprueba el tema, las páginas y el menú, construye con Zensical en modo estricto,
# escribe los saltos de redirects.yml, la página de cada identificador de ayuda de help.yml y comprueba que el sitio
# responde a todas las direcciones publicadas.
#
#     tools/build_site.sh [--preview] <out>
#
# Con --preview construye la versión en preparación, con mkdocs-preview.yml. <out> se vacía cuando la construcción ha
# ido bien, así que no puede ser una carpeta con otras cosas del repositorio: dentro de él, solo site/ o una de las
# suyas.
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

root="$(cd "$(dirname "$0")/.." && pwd -P)"
# La carpeta de salida puede no existir todavía: se resuelve sin crearla
out="$(python3 -c 'import os, sys; print(os.path.realpath(sys.argv[1]))' "$1")"
case "$root/" in
  "${out%/}"/*) echo "la carpeta de salida $out contiene el repositorio, y se vaciaría" >&2; exit 2 ;;
esac
case "$out/" in
  "$root"/site/*) ;;
  "$root"/*) echo "dentro del repositorio, la carpeta de salida solo puede ser site/ o una de las suyas" >&2; exit 2 ;;
esac
cd "$root"

python3 tools/check_theme.py
python3 tools/check_pages.py
python3 tools/check_nav.py
# Zensical solo escribe dentro del repositorio y toma la carpeta de la configuración: construye en una propia, con una
# configuración que hereda de la del sitio, y el resultado se copia a la de salida.
build="$(mktemp -d ./.build-XXXXXX)"
trap 'rm -rf "$build" "$build.yml"' EXIT
printf 'INHERIT: %s\nsite_dir: %s\n' "$config" "$build" > "$build.yml"
zensical build --clean --strict --config-file "$build.yml"
mkdir -p "$out"
find "$out" -mindepth 1 -delete
cp -R "$build/." "$out"
python3 tools/write_redirects.py "$out"
python3 tools/write_help.py "$out"
python3 tools/check_site.py "$out"
