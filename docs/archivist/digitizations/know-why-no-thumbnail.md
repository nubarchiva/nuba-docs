---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Saber por qué un fichero no tiene miniatura

Cuando no se ha podido generar la miniatura de un fichero, su previsualización dice el problema y qué puedes hacer. Si el
fichero puede estar dañado, el gestor lo señala además en la lista.

Funciona así en el gestor de digitalizaciones, en «Imágenes y vídeos del portal» y en «Imágenes y vídeos de las
plantillas». Un fichero de un tipo que nunca tiene miniatura, como un documento de texto, no lleva ninguna explicación
([Qué miniaturas genera la aplicación](regenerate-thumbnails.md)).

## Encontrar los ficheros que pueden estar dañados

El icono de un fichero que puede estar dañado lleva un aviso, con el texto «Puede estar dañado», en la lista y en la
vista de mosaico.

![Tres ficheros de la lista. acta-1612.tif lleva un aviso sobre su icono y, debajo del nombre, Puede estar dañado; libro-de-cuentas.png tiene su miniatura y padron-1970.pdf, el icono de su tipo.](../../assets/screenshots/es/archivist/digitizations/damaged-mark.png){ width="384" }

El aviso sale cuando la aplicación no ha podido leer el fichero, cuando no tiene páginas o imágenes, o cuando ha fallado
con él el programa que genera la miniatura. Los demás problemas, como que el fichero esté cifrado, solo se explican en la
previsualización.

Un fichero sin el aviso puede estar dañado. Por ejemplo, un JPEG al que le falta el final recibe su
miniatura, con la parte que falta en gris.

## Ver el problema y qué hacer

1. Abre el gestor del fichero ([Antes de empezar](index.md#antes-de-empezar)) y ve a su carpeta.
2. Pulsa el nombre del fichero o, en la vista de mosaico, su icono. Debajo de **Descargar** y **Más acciones** se lee «No
   se ha podido generar la miniatura», con el problema y qué hacer.

    ![Los datos de acta-1612.tif en su previsualización. Debajo de los botones, No se ha podido generar la miniatura, el problema, qué hacer y Mensaje del programa.](../../assets/screenshots/es/archivist/digitizations/no-thumbnail-reason.png){ width="304" }

3. Haz lo que indica:

    - Si el fichero puede estar dañado, descárgalo y ábrelo para comprobarlo. Si lo está, sube una copia correcta con el
      mismo nombre y elige **Sobrescribir**. En los gestores del portal un fichero no se sustituye al subir otro: elimina
      el dañado y sube después la copia. Si no lo está, avisa a quien administra el servidor.
    - Si está cifrado, sustitúyelo del mismo modo por una copia sin protección.
    - Si es el índice de un DjVu, sube su primera página a la misma carpeta.
    - Si generar la miniatura necesita más memoria o más tiempo, puedes [asignarla a mano](change-file-thumbnail.md). Si la
      explicación lo indica, pide a quien administra el servidor que dé más memoria a la aplicación.
    - Si en el servidor falta un programa, se lee «El problema no está en el fichero.». Pide a quien administra el
      servidor que lo instale y después [regenera la miniatura](regenerate-file-thumbnail.md).

En cuanto el fichero tiene miniatura, el aviso y la explicación desaparecen sin que recargues la página.

## Dar los detalles a quien administra el servidor

Si el programa que ha fallado ha dado algún mensaje, debajo de la explicación está **Mensaje del programa**. Púlsalo para
verlo y cópialo cuando pidas ayuda a quien administra el servidor.

## Si no consta el motivo

Los ficheros que fallaron con una versión anterior de nubarchiva pueden no tener guardado el motivo. Su previsualización
dice «No consta el motivo.». Para saberlo, [regenera la miniatura](regenerate-file-thumbnail.md): si vuelve a fallar, la
previsualización indica el problema.

Para ver a la vez los de una carpeta o los de todo el almacén, [regenera sus
miniaturas](regenerate-thumbnails-from-manager.md) y abre la lista de los que han fallado ([Ver los ficheros sin miniatura
nueva](thumbnail-regeneration-report.md)).
