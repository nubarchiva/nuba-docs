---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Regenerar la miniatura de un fichero

Desde el gestor de digitalizaciones, «Imágenes y vídeos del portal» o «Imágenes y vídeos de las plantillas» puedes
rehacer la miniatura de un fichero con la configuración que tiene la
aplicación en ese momento, o generar la que le falta. La miniatura nueva aparece en la lista y en la vista de mosaico
sin que tengas que recargar la página. Lo mismo pasa cuando cambia porque subes un fichero con el mismo nombre y
otra extensión, o porque [pones una imagen propia](change-file-thumbnail.md).

Desde el mismo gestor puedes hacerlo a la vez con las de una carpeta, las de los ficheros que seleccionas o las de todo
el almacén ([Regenerar las miniaturas desde el gestor](regenerate-thumbnails-from-manager.md)). Qué ficheros tienen
miniatura se explica en [Qué miniaturas genera la aplicación](regenerate-thumbnails.md).

## Regenerar la miniatura

1. Abre el gestor del fichero ([Antes de empezar](index.md#antes-de-empezar)) y ve a su carpeta.
2. Pulsa **Más acciones** (⋮) en la fila del fichero y, en el menú, **Cambiar miniatura…**. El botón aparece al pasar el
   puntero por la fila. El mismo menú está en la vista de mosaico y en **Más acciones** de la
   [previsualización](preview-file.md).

    ![La fila de libro-de-cuentas.png, con su miniatura y el menú Más acciones abierto, en el que está Cambiar miniatura….](../../assets/screenshots/es/regenerar-una-miniatura/menu.png){ width="400" }

3. En la ventana, pulsa **Generarla de nuevo a partir de «…»**, con el nombre del fichero.

La ventana se cierra y el gestor lleva la fila o la tarjeta del fichero a la vista. Mientras se hace la miniatura,
queda resaltada y dice «Generando miniatura…», junto a la anterior o, si no la había o la habías asignado a mano, junto
al icono de su tipo. Cuando está hecha, se resalta un momento con ella. Si tarda, la ves cambiar si sigues en el gestor
y no pasa más de media hora.

Si el almacén es de solo lectura, el menú no ofrece **Cambiar miniatura…**.

## La miniatura asignada a mano o hecha con otro programa

Si la miniatura se asignó a mano, la ventana avisa de que al sustituirla no se podrá recuperar. Al generarla de nuevo,
se sustituye por la que genera la aplicación.

La aplicación no toca la miniatura que reconoce como hecha con otro programa, por ejemplo una copiada al almacén, y un
aviso dice por qué. No las reconoce todas, y la que no reconoce se rehace como las demás. Si quieres sustituirla,
[asígnala a mano](change-file-thumbnail.md).

## Si no se puede generar

Si el fichero está dañado y ya tenía miniatura, se conserva la anterior. Si no la tenía, sigue con el icono de su
tipo. En los dos casos el aviso dice el problema y qué hacer. Si por ejemplo un PDF no se puede leer, te pide que lo
abras para comprobarlo y, si está dañado, que lo sustituyas por una copia correcta. Si el fichero se queda sin
miniatura, puedes volver a leerlo en su previsualización ([Saber por qué un fichero no tiene
miniatura](know-why-no-thumbnail.md)). Si la generas desde ahí, el aviso no lo repite.

## En el catálogo público

El catálogo público puede seguir mostrando la miniatura anterior, porque el navegador guarda la que ya había
descargado. Recarga la página sin la caché del navegador, con Ctrl+F5 o, en un Mac, Cmd+Mayús+R.
