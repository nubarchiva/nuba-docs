---
audience: administrator
type: task
tags:
  - Administrar
---

# Añadir filtros a la caja de búsqueda

Con los filtros de una [**Caja de búsqueda**](search-box.md), el visitante elige si busca en todo el catálogo o solo, por ejemplo,
en las series o en los documentos de un lugar.

## Elegir dónde aparecen

Se elige en el grupo **Filtros** de la caja, en **Cómo elige el visitante**. Si eliges la lista que va junto al campo de búsqueda,
el primer filtro aparece ya elegido.

Si eliges **Sin filtros**, los que ya hubieras creado se conservan y vuelven a aparecer al elegir otra opción.

## Crear un filtro

Un filtro necesita tres datos: el **Texto que ve el visitante**, por ejemplo «Series»; **Buscar por**, que es el dato de la ficha
en el que se busca, y el valor que tiene que tener. Para el filtro «Series», elige **Nivel de descripción** y marca el nivel de
las series.

![Buscar por en Nivel de descripción y, debajo, los niveles de descripción del catálogo con Serie marcada.](../../assets/screenshots/es/diffusion-portal/search-box/filters.png){ width="394" }

En estos datos, el valor se elige así:

| Buscar por | Valor |
|---|---|
| **Archivo**, **Nivel de descripción** | Se pueden marcar varios. |
| **Lugar**, **Materia**, **Persona**, **Institución**, **Congreso** | Uno de los que ya existen en el catálogo. Aparecen al escribir. |
| **Cuadro de clasificación** | Un nivel del cuadro, que se busca por su título. Después eliges si se busca también en ese nivel o solo en lo que depende de él. |
| **Fecha desde**, **Fecha hasta**, **Fecha exacta** | Un año o un día. |

Para un filtro como «Todo», que busque en todo el catálogo, deja **Buscar por** en **No limita la búsqueda**.

El orden de los filtros se cambia con **Subir** y **Bajar**, que aparecen al pasar el ratón por cada uno.

## Si a un filtro le falta algo

Un filtro sin **Texto que ve el visitante** no aparece en la caja. Si le falta el valor, aparece, pero no limita la búsqueda. En
los dos casos se guarda, y el editor [indica qué le falta](missing-data.md) en la lista de filtros y al publicar la página.

Si más adelante eliminas del catálogo el valor de un filtro, por ejemplo una materia, el filtro no cambia solo. Tendrás que elegir
otro.
