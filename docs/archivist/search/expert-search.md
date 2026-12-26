---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Hacer una búsqueda experta

La búsqueda experta encuentra las descripciones que cumplen todos los criterios que eliges.

1. En el menú, pulsa **Búsqueda**. Debajo del título, pulsa **Búsqueda experta**, junto a **Búsqueda avanzada**.
2. Para añadir un criterio, elige su campo en **Buscar por...**. Aparece al momento, debajo de los demás.
3. Escribe en cada criterio lo que buscas y pulsa **Buscar**.

![La búsqueda experta, con los criterios «Cualquier término», «Cuadro de Clasificación», «Persona» y «Título», el botón con el signo menos de cada uno y «Buscar por...» debajo.](../../assets/screenshots/es/archivist/search/expert-search.png){ width="638" }

La pantalla empieza con cuatro criterios: **Cualquier término**, **Cuadro de Clasificación**, **Persona** y
**Título**. Los que dejas vacíos no cuentan. Para quitar uno, pulsa el botón con el signo menos, a su izquierda.

Los resultados enseñan cada criterio como una etiqueta, como «Título = concejo». Desde ahí se afinan y se ordenan
igual que los de cualquier búsqueda ([Afinar y ordenar los resultados](../../visitor/refine-results.md)).

## Un mismo campo, varias veces

Cada criterio se añade a los anteriores. Dos **Título**, uno con «escribano» y otro con «concejo», encuentran las
descripciones cuyo título tiene las dos palabras.

Algunos campos solo se eligen una vez, como **Fecha entre** y **Nivel de descripción**: después de añadirlos, quedan
apagados en **Buscar por...**.

En cada criterio se escribe como en la búsqueda sencilla: frases entre comillas, `%` para las palabras a medias, y
`or` y `not` ([Cómo se escribe una búsqueda](../../visitor/search-syntax.md)). Así, «padrones or protocolos» en
un solo **Título** encuentra los títulos que tienen una de las dos palabras.

## Los campos

**Buscar por...** ofrece casi los mismos campos que la búsqueda avanzada ([Hacer una búsqueda
avanzada](../../visitor/advanced-search.md)), y además **Tipo contenido**, que separa los mapas, planos y dibujos de
las fotografías.

**Cuadro de Clasificación** no se escribe: su lupa abre el cuadro del archivo para elegir un fondo o una serie, y la
búsqueda se limita a lo que contiene.

**Archivo** solo aparece si la aplicación tiene más de un archivo.

## Si no ves la búsqueda experta

Por defecto, solo la tiene quien tiene el rol **Archivero**. Si no la ves junto a **Búsqueda avanzada**, pide ese rol a
quien administra la aplicación.

## Lo que se puede personalizar

nubarchiva se puede configurar para:

- Empezar con otros criterios.
- Ofrecer otros campos en **Buscar por...**, como el estado de la descripción.
- Admitir una condición escrita en el lenguaje del buscador, para quien lo conoce.
