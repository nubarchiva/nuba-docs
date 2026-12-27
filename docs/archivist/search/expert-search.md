---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Hacer una búsqueda experta

La búsqueda experta está en **Búsqueda**, junto a **Búsqueda avanzada**, y por defecto solo la tiene el rol **Archivero**. Con
otro rol se pueden añadir los mismos criterios a una búsqueda ya hecha, con **Modificar búsqueda**, en los resultados.

## Combinar criterios

Los criterios se añaden en **Buscar por...**, y los que se dejan vacíos no cuentan. Las descripciones tienen que cumplirlos
todos. En cada uno se puede escribir lo mismo que en la búsqueda sencilla: [frases entre comillas, `%`, `or` y
`not`](../../visitor/search-syntax.md).

El mismo campo se puede añadir varias veces, salvo algunos, como **Fecha entre**, **Nivel de descripción** y **Archivo**. Así
se combinan varias alternativas sin usar paréntesis: un **Título** con `padrón or censo` y otro con `habitantes or vecinos`
encuentran las descripciones que tienen en el título una palabra de cada pareja.

## Campos

**Buscar por...** tiene casi los mismos campos que la [búsqueda avanzada](../../visitor/advanced-search.md) y, además, **Tipo
contenido**, que separa los mapas, planos y dibujos de las fotografías. En **Cuadro de Clasificación** se elige con la lupa un
fondo o una serie, y la búsqueda se limita a las descripciones que tiene por debajo. **Archivo** solo aparece si hay más de uno
en nubarchiva.

La búsqueda experta se puede configurar para que empiece con otros criterios y para que tenga otros campos, como el estado de la
descripción.
