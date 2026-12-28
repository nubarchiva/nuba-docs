---
audience: administrator
type: task
tags:
  - Administrar
---

# Organizar la página en secciones, filas y columnas

Una página del portal se divide en secciones, que van una debajo de otra. Cada sección tiene una o varias filas, y cada fila,
una o varias columnas, que es donde van los bloques. El ancho de una fila se cuenta en doce partes: dos columnas de 6 de 12
ocupan media fila cada una.

Todo se cambia en **Lienzo**, la vista con que se abre el editor. Cada sección, cada fila y cada columna tiene su propio menú **Más
acciones**, el botón de los tres puntos. Solo aparece al pasar el ratón por la columna, por la fila o por la cabecera de la sección,
salvo en una pantalla táctil, donde se ve siempre.

## Cambiar las columnas de una fila

![El menú de una fila, con el campo Columnas y sus acciones.](../../assets/screenshots/es/diffusion-portal/page-structure/row-menu.png){ width="634" }

En el menú de la fila, escribe en **Columnas** cuántas quieres, de 1 a 6, y pulsa Intro. Todas pasan a tener el mismo ancho,
aunque antes fueran distintas. Las nuevas se añaden vacías al final y, si pones menos de las que había, los bloques de las que
sobran pasan a la última que queda.

## Cambiar el ancho de una columna

![El menú de una columna, con los segmentos del ancho y sus acciones.](../../assets/screenshots/es/diffusion-portal/page-structure/column-menu.png){ width="615" }

El ancho se elige en el menú de la columna. Una columna ocupa como mínimo 2 de 12, y las de una fila no pueden sumar más de 12,
así que, si la fila está llena, antes de ensanchar una hay que estrechar otra. Cuando no llegan a 12, al final de la fila se indica
lo que queda libre, y **Añadir columna** pone ahí una columna vacía de ese ancho.

**Dividir en dos columnas** reparte el ancho de la columna entre dos y deja todos los bloques en la primera. Al juntarla con la de
la izquierda o la de la derecha, la columna que queda tiene el ancho y los bloques de las dos. Con **Ocultar en móvil**, quien
visite la página desde un móvil no verá esa columna ni sus bloques.

Una fila escrita a mano en **Editar YAML** puede pasar de 12. En ese caso aparece marcada en el lienzo, y se corrige con **Repartir
el ancho por igual**.

## Añadir, mover y quitar

Las secciones nuevas se añaden al final de la página, con **Añadir sección**, y las filas, al final de su sección, con **Añadir
fila**. Después puedes subirlas o bajarlas desde su menú. Las filas solo se mueven dentro de su sección.

Al quitar una sección, una fila o una columna se quitan también sus bloques, aunque [se puede
deshacer](save-changes.md#deshacer-lo-quitado). La última columna de una fila no se puede quitar.

El título, el fondo y el ancho de una sección se cambian en [**Propiedades de la sección**](section-look.md), en su menú.
