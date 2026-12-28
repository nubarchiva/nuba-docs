---
audience: administrator
type: task
tags:
  - Administrar
---

# Mostrar páginas del portal en un bloque

Un bloque puede mostrar las páginas que están dentro de otra, como las noticias o las actividades del archivo. Cuando
publicas una página nueva, aparece en el bloque sin tener que cambiarlo.

## Preparar las páginas

Crea una página que las reúna, por ejemplo «Noticias», y crea cada noticia dentro de ella
([Crear una página](create-page.md)). El título, el resumen, la imagen y la fecha que muestra el bloque son los de cada
página ([Completar los datos de una página](page-details.md)).

## Elegir qué páginas se muestran

1. En la página «Noticias», añade un bloque **Tarjetas** y pasa a la pestaña **Elementos**.
2. En **De dónde sale el contenido**, elige **De las páginas del portal**.

    ![La pestaña Elementos de un bloque Tarjetas, con De las páginas del portal elegido.](../../assets/screenshots/es/diffusion-portal/show-pages/pages-source.png){ width="394" }

3. En **Qué páginas se muestran**, deja las que están dentro de esta página o elige otra. Para mostrar en la portada las
   últimas noticias, elige «Noticias».
4. Si quieres mostrar solo algunas, elige una o varias **Etiquetas**, o un periodo en **Fechas**.
5. Indica el **Número de páginas**, de 1 a 30, y el **Orden**.

El panel dice cuántas páginas verá un visitante, y cuáles no se muestran y por qué. Solo se muestran las publicadas y
las que están justo dentro de la elegida.

El **Carrusel de imágenes** y la **Galería de imágenes** también ofrecen este origen. En ellos solo aparecen las páginas
que tienen imagen, igual que en unas **Tarjetas** con el texto **Sobre la imagen**.

## Cambiar una de las páginas que se muestran

1. En **Visual**, pulsa la tarjeta. El panel dice de qué página sale.
2. Pulsa **Editar esa página**. Se abre en otra pestaña, con sus propiedades a la vista.
3. Haz los cambios y pulsa **Publicar**: hasta entonces, la tarjeta no cambia.
4. Vuelve a la primera pestaña. La tarjeta ya muestra lo que has publicado, y lo que estabas escribiendo sigue ahí.

Una tarjeta que has añadido tú y que lee sus datos de una página también lo ofrece, encima de sus datos.

## Mostrar una lista de noticias

En la pestaña **Opciones**, despliega **Aspecto**. En **Dónde va el texto**, elige **Al lado de la imagen** y, en
**Tarjetas por fila**, **Una**. Cada noticia muestra su título, su fecha y su resumen.

Si hay más páginas que las del número elegido, usa estas opciones:

- **Si hay más páginas**, en **Elementos**: con **Permitir pasar a las siguientes**, el pie del bloque lleva a las
  anteriores y a las siguientes.
- **Agrupar**, en **Aspecto**: con **Por año**, cada año tiene su título, y un índice lleva a cada uno. Si se
  permite pasar a las siguientes, se muestran años completos y puede haber más tarjetas que el número elegido. Si no, se
  ven justo las del número elegido, sin índice, y el último año puede quedar a medias.

Las dos opciones necesitan que el texto vaya debajo o al lado de la imagen.

## Mostrar solo las próximas actividades

En **Fechas**, elige **De hoy en adelante**. Se ordenan de la más cercana a la más lejana, y cada actividad deja de
mostrarse al día siguiente de su fecha. Una página tiene una sola fecha, así que ocurre lo mismo con una actividad que
dura varios días.

Para las que ya se han celebrado, añade otro bloque con **Anteriores a hoy**. **El mismo día y mes que hoy, de cualquier
año** sirve para unas efemérides.

Si ninguna página cumple lo elegido, los visitantes no ven el bloque, y el panel explica el motivo.
