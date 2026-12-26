#!/bin/bash
# Previsualiza el sitio en http://127.0.0.1:8000 con las dependencias de requirements.txt.
set -e
cd "$(dirname "$0")"

if [ ! -d venv ]; then
  python3 -m venv venv
fi
source venv/bin/activate
pip install --quiet -r requirements.txt

# zensical serve solo avisa de un enlace roto: lo que tiene que parar se comprueba antes, construyendo el sitio
tools/build_site.sh site

zensical serve --dev-addr 127.0.0.1:8000
