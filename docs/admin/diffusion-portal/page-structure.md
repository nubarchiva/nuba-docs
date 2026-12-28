---
audience: administrator
type: task
tags:
  - Administrar
---

# Organizar la página en secciones, filas y columnas

Los bloques de una página se colocan en columnas, las columnas en filas y las filas en secciones. El ancho de una fila se cuenta
en doce partes: una columna que ocupa seis es media fila.

Las secciones, las filas y las columnas se organizan en la vista **Lienzo**. Cada una tiene su propio menú **Más acciones**. El
botón que lo abre, el de los tres puntos, solo aparece al pasar el ratón por la columna, por la fila o por la cabecera de la
sección, salvo en una pantalla táctil, donde se ve siempre.

## Cambiar las columnas de una fila

![El menú de una fila, con el campo Columnas y sus acciones.](../../assets/screenshots/es/diffusion-portal/page-structure/row-menu.png){ width="634" }

En el menú de la fila, escribe en **Columnas** cuántas quieres, de 1 a 6, y pulsa Intro. El ancho de la fila se reparte entre
todas por igual, aunque antes fueran distintas. Si pones menos de las que había, no se pierde ningún bloque: los de las columnas
que desaparecen pasan a la última.

## Cambiar el ancho de una columna

![El menú de una columna, con los segmentos del ancho y sus acciones.](../../assets/screenshots/es/diffusion-portal/page-structure/column-menu.png){ width="615" }

Una columna ocupa como mínimo 2 de 12, y las de una fila no pueden sumar más de 12. Si suman menos, **Añadir columna** pone una
columna vacía en lo que queda libre, al final de la fila.

**Dividir en dos columnas** reparte el ancho de la columna entre dos y deja todos los bloques en la primera. Cuando juntas dos
columnas, la que queda tiene el ancho y los bloques de las dos.

Si una columna solo tiene sentido en una pantalla grande, **Ocultar en móvil** hace que no se vea en los móviles, tampoco sus
bloques.

Las columnas de una fila escrita a mano en **Editar YAML** pueden sumar más de 12. En ese caso aparece marcada en el lienzo, y se
corrige con **Repartir el ancho por igual**.

## Añadir, mover y quitar

Las secciones nuevas se añaden al final de la página y las filas nuevas, al final de su sección. Después puedes subirlas o
bajarlas, pero una fila no se puede llevar a otra sección.

Al quitar una sección, una fila o una columna se quitan también sus bloques, aunque [se puede
deshacer](save-changes.md#deshacer-lo-quitado). Cuando una fila tiene una sola columna, esa columna no se puede quitar.

El título, el fondo y el ancho de una sección se cambian en [**Propiedades de la sección**](section-look.md), en su menú.
