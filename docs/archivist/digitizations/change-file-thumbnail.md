---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Cambiar la miniatura de un fichero

Puedes poner como miniatura de un fichero una imagen de tu equipo. La aplicación la ajusta al tamaño y al formato de
las demás miniaturas y guarda solo la miniatura, no la imagen que eliges. Se hace desde el gestor de digitalizaciones,
desde «Imágenes y vídeos del portal» y desde «Imágenes y vídeos de las plantillas».

## Poner una imagen propia

1. Abre el gestor (en **Administración**, **Gestión de digitalizaciones**, **Imágenes y vídeos del portal** o **Imágenes y
   vídeos de las plantillas**) y ve a la carpeta del fichero.
2. Pulsa **Más acciones** (⋮) en la fila del fichero y, en el menú, **Cambiar miniatura…**. El menú es el mismo en la
   vista de mosaico y en el panel de detalles.
3. Pulsa **Usar una imagen propia** y elige la imagen en tu equipo. Puede ser JPEG, PNG, GIF, BMP o TIFF, y su nombre da
   igual.

    ![La ventana Cambiar la miniatura de libro-de-cuentas.png, con las opciones Generarla de nuevo a partir de libro-de-cuentas.png y Usar una imagen propia.](../../assets/screenshots/es/cambiar-una-miniatura/dialogo.png){ width="480" }

Si la imagen encaja con las demás miniaturas, se pone sin más pasos. La ventana se cierra y la fila del fichero se
resalta un momento con la miniatura nueva. Una imagen mayor que las miniaturas se reduce sin recortarla, y una foto que
la cámara guardó girada se endereza.

Si el almacén es de solo lectura, el menú no ofrece **Cambiar miniatura…**.

## Si la imagen no encaja

Cuando la miniatura no va a quedar como las demás, la ventana te enseña cómo se verá en la vista de mosaico y te dice
por qué. Puede ser más pequeña que las demás, porque la aplicación no amplía las imágenes al guardarlas, y verse con
menos nitidez donde se muestra más grande, o ser muy alargada. Las zonas transparentes se verán en blanco, y de una
imagen con animación solo se verá el primer fotograma.

![La vista previa de una imagen más pequeña que las demás miniaturas, con su aviso y los botones Elegir otra imagen y Usar esta imagen.](../../assets/screenshots/es/cambiar-una-miniatura/vista-previa.png){ width="480" }

Pulsa **Usar esta imagen** para ponerla igualmente o **Elegir otra imagen** para buscar otra en tu equipo.

Si el fichero no es una imagen que la aplicación sepa leer, por ejemplo un WebP, la ventana dice «El fichero no se
puede leer como imagen. Usa una imagen JPEG, PNG, GIF, BMP o TIFF.» y la miniatura no cambia.

## Los avisos antes de cambiarla

Encima de las opciones, la ventana avisa si la miniatura actual se asignó a mano, porque al sustituirla no se podrá
recuperar.

En las digitalizaciones, los ficheros de una carpeta que se llaman igual salvo la extensión comparten miniatura. La
ventana nombra los demás, porque su miniatura también cambia.

## Subirla con su nombre

También puedes subir la miniatura con el nombre que le da tu instalación, como `minfoto.jpg` para `foto.jpg`. Si el
fichero ya está, se ajusta igual y, al terminar la subida, un aviso lo dice; si no se puede leer, se guarda tal cual y el
aviso lo dice. Para sustituir la miniatura que ya tiene, elige **Sobrescribir**. En el portal y sus plantillas no se
sobrescribe: usa **Cambiar miniatura…**.

## Después

Ninguna regeneración de miniaturas cambia la que has puesto. El [informe de la
regeneración](thumbnail-regeneration-report.md) la nombra como asignada a mano.

Para volver a la miniatura que genera la aplicación a partir del fichero, abre otra vez **Cambiar miniatura…** y pulsa
**Generarla de nuevo a partir de «…»** ([Regenerar la miniatura de un fichero](regenerate-file-thumbnail.md)).

Si el almacén tiene un límite de espacio, cuenta lo que ocupa la miniatura, no la imagen que has elegido.
