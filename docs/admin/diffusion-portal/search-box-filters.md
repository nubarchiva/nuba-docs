---
audience: administrator
type: task
tags:
  - Administrar
---

# Añadir filtros a la caja de búsqueda

Con los filtros de una [**Caja de búsqueda**](search-box.md), el visitante puede buscar solo en una parte del catálogo, como las
series o los documentos de un lugar. Una caja nueva no tiene ninguno.

## Elegir dónde aparecen

Se elige en el grupo **Filtros** de la caja, en **Cómo elige el visitante**. Pueden ser botones, uno por filtro, o una lista
desplegable, que se coloca debajo de la caja o junto al campo de búsqueda. La lista que va junto al campo empieza por el
primer filtro.

Con **Sin filtros** se busca en todo el catálogo. Los filtros que ya hubieras creado se conservan y vuelven a aparecer al
elegir otra opción.

## Crear un filtro

Con **Añadir filtro** se crea cada uno. Tiene tres datos: el **Texto que ve el visitante**, por ejemplo «Series»; **Buscar
por**, que es el dato de la ficha en el que se busca, y el valor que tiene que tener. Para el filtro «Series», elige **Nivel de
descripción** y marca el nivel de las series.

![Buscar por en Nivel de descripción y, debajo, los niveles de descripción del catálogo con Serie marcada.](../../assets/screenshots/es/diffusion-portal/search-box/filters.png){ width="394" }

El valor se indica de una forma distinta según lo que elijas en **Buscar por**:

| Buscar por | Valor |
|---|---|
| **Con o sin digitalizaciones**, **Mapas o fotos** | Una de las dos opciones. |
| **Archivo**, **Nivel de descripción** | Uno o varios de la lista. |
| **Lugar**, **Materia**, **Persona**, **Institución**, **Congreso** | Uno de los que ya existen en el catálogo. Aparecen al escribir. |
| **Cuadro de clasificación** | Un nivel del cuadro, que se busca por su título. Después eliges si se busca también en ese nivel o solo en lo que depende de él. |
| **Fecha desde**, **Fecha hasta**, **Fecha exacta** | Un año o un día. |
| Los demás | Se escribe. Debajo del campo hay una ayuda. |

Para un filtro como «Todo», que busque en todo el catálogo, deja **Buscar por** en **No limita la búsqueda**.

Los filtros aparecen en la caja en el mismo orden que en la lista del editor. Se cambia con **Subir** y **Bajar**, que
aparecen al pasar el ratón por cada filtro.

## Si a un filtro le falta algo

Un filtro sin **Texto que ve el visitante** no aparece en la caja. Si le falta el valor, aparece, pero no limita la búsqueda. En
los dos casos se guarda, y el editor [indica qué le falta](missing-data.md) en la lista de filtros y al publicar la
página.

Si el valor elegido desaparece después del catálogo, el filtro lo conserva.

Los filtros se pueden probar en **Vista previa** antes de publicar la página.
