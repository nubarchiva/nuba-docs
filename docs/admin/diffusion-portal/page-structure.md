---
audience: administrator
type: task
tags:
  - Administrar
---

# Organizar la página en secciones, filas y columnas

Una página del portal se divide en secciones, que van una debajo de otra. Cada sección tiene una o varias filas, y cada
fila reparte su ancho entre sus columnas, en una rejilla de 12 partes: dos columnas de 6 de 12 ocupan la mitad de la
fila cada una. Los bloques van dentro de las columnas.

En el lienzo, cada sección, cada fila y cada columna tiene su menú **Más acciones**, con lo que puedes hacer con ella. El
menú se abre encima del lienzo con su propio ancho, así que se ve entero aunque la columna sea estrecha o el panel de
propiedades esté abierto.

## Abrir el menú de una pieza

1. Pasa el ratón por la columna, por la fila o por la cabecera de la sección. Aparece su botón **Más acciones**, el de los
   tres puntos, a la derecha.
2. Pulsa el botón. El menú se abre con el nombre de la pieza arriba, por ejemplo «Columna 2 de la fila 1».
3. Pulsa la acción que quieras. El cambio se guarda solo y el menú se cierra.

Con el teclado, llega al botón con la tecla Tab y ábrelo con Intro o con la barra espaciadora. Las flechas recorren las
acciones y Escape cierra el menú sin hacer nada. Tras una acción, el foco vuelve al botón del menú de la misma pieza, o
al de la que ocupa su sitio si la has quitado.

En una pantalla táctil, los botones **Más acciones** se ven siempre.

Una acción que ahora no se puede hacer sale atenuada en el menú. Si pasas el ratón por ella, te dice por qué, por
ejemplo «Ya es la primera fila», y un lector de pantalla lo lee al llegar a ella con el teclado.

## El menú de una columna

La cabecera de cada columna enseña su ancho, «4 de 12», y su botón **Más acciones**.

![El menú de la primera de dos columnas abierto, con los segmentos del ancho, «Dividir en dos columnas», «Juntar con la columna de la izquierda», «Juntar con la columna de la derecha», «Ocultar en móvil» y «Quitar columna».](../../assets/screenshots/es/diffusion-portal/page-structure/column-menu.png){ width="615" }

Arriba del menú está el ancho. Pulsa el segmento del ancho que quieres darle, o usa **−** y **+** para estrecharla o
ensancharla de uno en uno. Una columna ocupa al menos 2 de 12, y una fila no pasa de 12. Por eso el menú solo ofrece
los anchos que caben en la fila, y los demás salen atenuados con su motivo. En una fila de 6 y 4, la primera columna
llega como mucho a 8, porque con 9 la fila pasaría de 12. Para ensancharla más, estrecha antes la otra.

Debajo están sus acciones:

- Con **Dividir en dos columnas** la partes en dos y repartes su ancho entre las dos. Sus bloques se quedan en la
  primera. Una columna se divide si tiene al menos 4 de ancho, para que cada mitad llegue a 2.
- Con **Juntar con la columna de la izquierda** o **Juntar con la columna de la derecha** la juntas con la de ese lado:
  queda una sola columna con el ancho de las dos y con sus bloques, primero los de la columna de la izquierda. En la
  primera columna de la fila no se puede juntar con la de la izquierda, y en la última, con la de la derecha.
- Con **Ocultar en móvil** la columna deja de verse en el móvil de los visitantes, y en el resto de pantallas se sigue
  viendo. Si ya está oculta, la acción es **Mostrar en móvil**.
- Con **Quitar columna** la quitas con sus bloques. Si tiene bloques, el editor te pregunta antes. Una fila conserva
  siempre al menos una columna.

## Lo libre de una fila

Si las columnas de una fila no llegan a 12, lo que falta se ve al final de la fila como una columna de borde
discontinuo, por ejemplo «Libre: 4 de 12». Pulsa **Añadir columna** para poner ahí una columna vacía de ese ancho. Si
lo libre es menos de 2, no cabe otra columna y el botón sale atenuado.

## Una fila que pasa de 12

Desde el lienzo no se puede dejar una fila de más de 12, pero sí escribirla a mano en **Editar YAML**. Esa fila se
guarda y el lienzo la marca con un aviso, por ejemplo «Esta fila ocupa 13 de 12, y en la página la última columna baja
a otra línea». Pulsa **Repartir el ancho por igual** para repartir los 12 entre sus columnas, como mucho 6. Si tiene más,
los bloques de las que sobran pasan a la sexta. Mientras tanto puedes estrechar sus columnas, pero no ensancharlas.

## El menú de una fila

![El menú de la fila abierto, con el campo «Columnas», «Subir fila», «Bajar fila» y «Quitar fila».](../../assets/screenshots/es/diffusion-portal/page-structure/row-menu.png){ width="634" }

Arriba del menú está el campo **Columnas**, con las que tiene la fila. Escribe cuántas quieres, de 1 a 6, y pulsa Intro
o sal del campo: la fila reparte su ancho por igual entre ellas. Si el reparto no es exacto, las primeras columnas son
un poco más anchas: con cinco columnas, quedan de 3, 3, 2, 2 y 2. Al subir el número, las columnas nuevas se añaden
vacías al final. Al bajarlo, los bloques de las columnas que sobran pasan a la última que queda, detrás de los suyos.
Si escribes un número fuera de ese rango, el campo te lo dice y la fila no cambia.

Con **Subir fila** y **Bajar fila** la cambias de sitio dentro de su sección, y con **Quitar fila** la quitas con sus
columnas y sus bloques. Si tiene bloques, el editor te pregunta antes.

## El menú de una sección

![El menú de la sección abierto, con «Subir sección», «Bajar sección», «Añadir fila» y «Quitar sección».](../../assets/screenshots/es/diffusion-portal/page-structure/section-menu.png){ width="637" }

Con **Subir sección** y **Bajar sección** la cambias de sitio en la página. **Añadir fila** pone una fila nueva al
final de la sección, con una sola columna. Con **Quitar sección** la quitas con sus filas y sus bloques; si tiene
bloques, el editor te pregunta antes.

Para añadir una sección nueva, pulsa **Añadir sección**, debajo de la última.
