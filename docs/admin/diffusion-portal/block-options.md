---
audience: administrator
type: task
tags:
  - Administrar
---

# Ver y cambiar las demás opciones de un bloque

Al seleccionar un bloque, el panel de la derecha muestra arriba solo las opciones que definen su contenido, como la
imagen, el título o el pie de foto. Las demás opciones están debajo, en grupos plegados. Para el uso normal de un
bloque puedes dejarlas como están. Si el bloque es nuevo, revisa los textos que trae su ejemplo en esos grupos, porque
cuentan como contenido de ejemplo al publicar
([Si hay que revisar la página antes de publicarla](publish.md#si-hay-que-revisar-la-pagina-antes-de-publicarla)).

## Abrir un grupo

1. Selecciona el bloque ([Seleccionar un bloque](select-block.md)).
2. Debajo de las opciones de contenido están los grupos, cada uno con su nombre y una flecha. En una **Imagen con
   pie**, por ejemplo, son **Imagen**, **Textos**, **Enlace** y **Otros ajustes**.

    ![Los cuatro grupos plegados de una Imagen con pie: Imagen, Textos, Enlace y Otros ajustes.](../../assets/screenshots/es/diffusion-portal/block-options/groups-folded.png){ width="394" }

3. Pulsa el nombre del grupo. Se despliega con sus opciones y la ayuda de cada una.

    ![El grupo Enlace desplegado, con Al pulsar la imagen en Nada.](../../assets/screenshots/es/diffusion-portal/block-options/group-open.png){ width="394" }

4. Para plegarlo, vuelve a pulsar su nombre.

Cada vez que abres un bloque, sus grupos aparecen plegados, aunque tengan opciones cambiadas.

## Qué muestra cada tipo de bloque

Todos los tipos de bloque muestran arriba las opciones que definen su contenido y, debajo, sus grupos plegados. Los
que muestran una serie de imágenes o elementos, marcados con «Sí» en la tabla, los editan en la pestaña
**Elementos**, junto a **Opciones**. Los demás no tienen pestañas.

El nombre del bloque y las pestañas se quedan arriba mientras bajas por las opciones.

| Bloque | Arriba | Grupos plegados | Pestaña **Elementos** |
|---|---|---|---|
| **Caja de búsqueda** | **Título**, **Subtítulo**, **Imagen de fondo** | **Textos**, **Fondo**, **Filtros**, **Búsqueda avanzada**, **Colocación**, **Al buscar**, **Otros ajustes** | No |
| **Imagen con pie** | **Imagen**, **Título**, **Pie de foto** | **Imagen**, **Textos**, **Enlace**, **Otros ajustes** | No |
| **Texto enriquecido** | **Título**, **Texto** | **Otros ajustes** | No |
| **Carrusel de imágenes** | **Título**, **Cuántas se ven a la vez**, **Altura** o **Tamaño de las imágenes** según la forma, **Mostrar el título de cada imagen**, **Pasar las imágenes solas**, **Cada cuánto**, **Mostrar flechas**, **Mostrar un punto por imagen** (solo con **Una, a todo el ancho**) | **Otros ajustes** | Sí |
| **Fondos y colecciones** | **Título**, **Enlace «Ver más»**, **Texto del enlace «Ver más»** | **Aspecto**, **Cómo se ve la galería**, **Otros ajustes** | Sí |
| **Galería de imágenes** | **Título**, **Cómo se colocan**, **Tamaño de las imágenes**, **Mostrar el título de cada imagen**, **Al pulsar una imagen**, **Enlace «Ver más»**, **Texto del enlace «Ver más»** | **Aspecto** (solo en filas), **Al pulsar una imagen**, **Otros ajustes** | Sí |
| **Vídeo** | **De dónde sale**, **Título**, **Pie del vídeo** y, según lo elegido, **Dirección en YouTube**, **Dirección del vídeo en Vimeo** o **Vídeo** | Con YouTube: **Textos**, **Aspecto**, **Al abrir la página**, **Otros ajustes**. Con Vimeo o un vídeo de la institución: **Aspecto**, **Al abrir la página**, **Otros ajustes** | No |

## Opciones que dependen de otra

Algunas opciones solo valen si otra tiene un valor concreto, y su ayuda lo dice. Otras solo salen con ese valor. Por
ejemplo, en un **Vídeo** de YouTube, el grupo **Al abrir la página** solo sale con **El reproductor en la página**
elegido en **Cómo se ve**, del grupo **Aspecto**. **Sin cookies de YouTube hasta que se reproduzca** solo existe con
YouTube; **El vídeo** vale también con Vimeo y con un vídeo de la institución, y **Sin sonido** sale solo con
**Espera a que el visitante lo reproduzca** elegido en **El vídeo**. En una **Imagen con
pie**, **Página** y sus dos casillas solo salen con **Ir a una página** elegido en **Al pulsar la imagen**.

El panel del bloque **Vídeo** muestra solo las opciones de lo elegido en **De dónde sale**: al pasar de YouTube a
Vimeo, las opciones de YouTube desaparecen del panel ([Poner un vídeo](video.md)).

## Saber qué opciones has cambiado

La cabecera de cada grupo dice qué opciones suyas tienen un valor distinto del de partida, sin necesidad de abrirlo:

- Con hasta tres opciones cambiadas, las nombra. Por ejemplo: «Con cambios: Al pulsar la imagen, Abrirla en otra
  pestaña».

    ![Cabecera de un grupo con una opción cambiada: «Con cambios:» y su nombre.](../../assets/screenshots/es/diffusion-portal/block-options/changes-header.png){ width="394" }

- Con más de tres, dice cuántas son, por ejemplo «Con 4 cambios». Para ver sus nombres, deja el ratón sobre ese
  texto.

Si vuelves a poner una opción en su valor de partida, desaparece de la cabecera.

Un bloque nuevo ya muestra «Con cambios» en los grupos en que su ejemplo trae un valor distinto del de partida. Por
ejemplo, en una **Caja de búsqueda** nueva, el grupo **Textos** dice «Con cambios: Texto dentro del campo vacío».

## Ejemplo: que una imagen se amplíe al pulsarla

En una **Imagen con pie**, la opción **Al pulsar la imagen** está en el grupo **Enlace**. Con **Ampliarla en la misma
página**, la cabecera del grupo muestra «Con cambios: Al pulsar la imagen». En **Vista previa**, al pulsar la imagen se
ve ampliada sobre la página ([Ampliar una imagen al hacer clic](image-zoom.md)).
