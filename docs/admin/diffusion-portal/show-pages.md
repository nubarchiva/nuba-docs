---
audience: administrator
type: task
tags:
  - Administrar
---

# Mostrar páginas del portal en un bloque

Un bloque **Tarjetas** puede mostrar las páginas que están dentro de otra, como las noticias o las actividades del archivo. Cuando
publicas una página nueva, aparece en el bloque sin tener que cambiarlo.

Un **Carrusel de imágenes** o una **Galería de imágenes** también pueden mostrarlas, pero solo las que tienen imagen. Lo mismo
ocurre en las tarjetas con el texto **Sobre la imagen**.

## Elegir las páginas

Primero crea una página para reunir las noticias, por ejemplo «Noticias», y después [una página dentro de ella](create-page.md)
por cada noticia. El título, el resumen, la imagen y la fecha de cada tarjeta son [los de su página](page-details.md).

Después, en la pestaña **Elementos** del bloque, elige **De las páginas del portal** en **De dónde sale el contenido**.

![La pestaña Elementos de un bloque Tarjetas, con De las páginas del portal elegido.](../../assets/screenshots/es/diffusion-portal/show-pages/pages-source.png){ width="394" }

Si pones el bloque en «Noticias», muestra las páginas que hay dentro de ella. Si lo pones en otra, por ejemplo en la portada del
portal, elige «Noticias» en **Qué páginas se muestran**. Solo aparecen las que están publicadas. Si una noticia tiene a su vez
páginas dentro, esas no se muestran. Puedes limitarlas por **Etiquetas** o por **Fechas**, y mostrar 30 a la vez como máximo.

Si falta alguna que esperabas, el motivo está en la pestaña **Elementos** del bloque. Cuando no se puede mostrar ninguna, los
visitantes no ven el bloque.

## Cambiar una de las páginas

Los datos de la tarjeta se cambian en su página, que puedes abrir desde el propio bloque: en la vista **Visual**, pulsa la tarjeta
y después **Editar esa página**. La tarjeta no cambia hasta que publicas la página.

## Mostrar una lista de noticias

Para que las tarjetas formen una lista, con el título, la fecha y el resumen de cada noticia, elige **Al lado de la imagen** en
**Dónde va el texto** y **Una** en **Tarjetas por fila**. Las dos opciones están en la pestaña **Opciones**, grupo **Aspecto**.

Cuando hay más noticias de las que caben en el bloque, **Permitir pasar a las siguientes**, en la pestaña **Elementos**, añade al
pie los enlaces para ver las demás.

También puedes agruparlas por año, con la opción **Agrupar** del grupo **Aspecto**. Si no permites pasar a las siguientes, el
último año puede quedar incompleto. Si lo permites, cada año se muestra completo, aunque tenga más noticias de las que indica
**Número de páginas**. Cuando no caben todos los años, aparece un índice para ir a cada uno.

Para agrupar por año y para pasar a las siguientes, el texto tiene que ir debajo o al lado de la imagen.

## Mostrar solo las próximas actividades

En **Fechas**, elige **De hoy en adelante**. Las actividades se ordenan de la más cercana a la más lejana, y cada una deja de
mostrarse al día siguiente de su fecha. Una página tiene una sola fecha, así que una actividad de varios días desaparece antes de
terminar si pones la del primero. Si pones la del último, no desaparece, pero esa es la fecha que verán los visitantes en la
tarjeta.

Las que ya se han celebrado se pueden mostrar en otro bloque, con **Anteriores a hoy**. Para mostrar efemérides, elige **El mismo
día y mes que hoy, de cualquier año**.
