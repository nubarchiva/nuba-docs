# Documentación de nubarchiva

Guías de uso de nubarchiva, escritas por tareas. Se publican en <https://docs.nubarchiva.es>.

## Cuándo se publica una página

Una página describe la aplicación tal como es en una versión concreta, y aparece en el sitio solo cuando esa versión
existe.

| Rama | Contiene | Se publica |
|------|----------|------------|
| `develop` | Las páginas de los cambios ya integrados en el producto, aunque aún no estén en una versión | Solo como vista previa, en <https://docs.nubarchiva.es/preview/> |
| `main` | Las páginas de lo que ya contiene una versión etiquetada | Sí |

1. La página nueva o modificada entra en `develop`.
2. Al preparar una versión del producto, se corta la rama `release/<fecha>` desde `develop`. Lleva la guía de lo que
   entra en esa versión: lo que llega a `develop` después no se publica con ella. Publicada la versión del producto,
   esa rama va a `main` con un pull request, con `main` integrado y la entrada de la versión en «Novedades». Si sale
   también una versión del portal de difusión, su entrada va en `news/diffusion-portal.md`, escrita desde el
   changelog del módulo con la misma herramienta, `tools/write_news.py`. Una vez mergeado, vuelve a `develop` con
   otro pull request. Una corrección de la guía de la versión entra en `release/<fecha>` con un pull request desde
   una rama nacida de ella.
3. Cada push a `main` o a `develop` construye los dos sitios y los despliega juntos en GitHub Pages: `main` en la
   raíz y `develop` en `preview/`. La vista previa dice «versión en preparación» en la cabecera y queda fuera de los
   buscadores.

Las dos ramas se construyen en modo estricto en cada push y en cada pull request. Hacen fallar la construcción un
enlace roto, una página que falta en la navegación, una cabecera o un tope que no siguen la
[guía de estilo](GUIA-DE-ESTILO.md#la-cabecera-de-la-página) y una dirección publicada que ya no responde
([Dónde va cada página](GUIA-DE-ESTILO.md#dónde-va-cada-página)).

## Cómo se escribe una página

Toda página nueva o modificada sigue la [guía de estilo](GUIA-DE-ESTILO.md) y pasa su lista de comprobación.

## Previsualizar

Requiere Python 3.11 o posterior.

```bash
./serve.sh
```

Crea un entorno virtual en `venv/`, instala `requirements.txt`, comprueba las cabeceras de las páginas y sirve el
sitio en <http://127.0.0.1:8000>, en modo estricto. Para comprobar la construcción completa, como en GitHub Actions:

```bash
source venv/bin/activate
python -m unittest discover -s tools
tools/build_site.sh site                # el sitio, con sus saltos de redirección y de ayuda
tools/build_site.sh --preview site/preview   # la vista previa
```

## Estructura

```
nuba-docs/
├── docs/                      Páginas en Markdown
│   ├── index.md               Portada
│   ├── archivist/             Trabajar en el archivo: una carpeta por área de la aplicación
│   ├── admin/                 Administrar
│   ├── operate/               Mantener la instalación
│   ├── news/                  Novedades: lo que cambia en cada versión del producto y del portal de difusión
│   ├── assets/                Logos y hoja de estilos
│   └── CNAME                  Dominio del sitio
├── GUIA-DE-ESTILO.md          Cómo se escribe una página
├── mkdocs.yml                 Configuración del sitio y navegación
├── mkdocs-preview.yml         Lo que cambia en la vista previa de develop
├── redirects.yml              Adónde lleva cada dirección que ya no tiene página
├── help.yml                   Qué página atiende cada identificador de ayuda que pide la aplicación
├── requirements.txt           Versiones exactas de las dependencias
├── serve.sh                   Previsualización local
├── tools/                     Construcción del sitio y comprobación de páginas y direcciones, con sus pruebas
│   └── write_news.py          Escribe en «Novedades» la entrada de una versión, desde el changelog del producto o del portal
└── .github/workflows/         Construcción y despliegue
```

Una página nueva va en la carpeta de su lector y su área, y se añade también a `nav` en `mkdocs.yml`.

## Dependencias

El sitio se construye con MkDocs y el tema Material, con los complementos `search`, `tags` y `minify`. La comprobación de
las cabeceras usa PyYAML. `requirements.txt`
fija la versión exacta de cada paquete. Para actualizarlas:

```bash
printf 'mkdocs\nmkdocs-material\nmkdocs-minify-plugin\npymdown-extensions\npyyaml\n' \
  | uv pip compile - --python-version 3.11 --no-header --no-annotate -o requirements.txt
```

## Licencia

La documentación se publica bajo la licencia [Creative Commons Atribución 4.0 Internacional (CC BY 4.0)](LICENSE).
Los logotipos de nubarchiva (`docs/assets/images/brand/`) quedan fuera de la licencia: son marca, no contenido.
