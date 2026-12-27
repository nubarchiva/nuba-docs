---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Saber por qué un fichero no tiene miniatura

Cuando no se ha podido generar la miniatura de un fichero, su [previsualización](preview-file.md) explica el problema y qué
hacer, debajo de **Descargar** y **Más acciones**. Los ficheros de un tipo que [nunca tiene
miniatura](regenerate-thumbnails.md), como un documento de texto, no llevan explicación.

![Los datos de acta-1612.tif en su previsualización. Debajo de los botones, No se ha podido generar la miniatura, el problema, qué hacer y Mensaje del programa.](../../assets/screenshots/es/archivist/digitizations/no-thumbnail-reason.png){ width="304" }

Los que pueden estar dañados se distinguen además en la lista del gestor y en el mosaico, por el aviso «Puede estar dañado».

![Tres ficheros de la lista. acta-1612.tif lleva un aviso sobre su icono y, debajo del nombre, Puede estar dañado; libro-de-cuentas.png tiene su miniatura y padron-1970.pdf, el icono de su tipo.](../../assets/screenshots/es/archivist/digitizations/damaged-mark.png){ width="384" }

Los demás problemas, como que el fichero esté cifrado, solo se ven en la previsualización. Además, hay ficheros dañados que
no llevan el aviso, como un JPEG al que le falta el final, que tiene miniatura, con la parte que falta en gris.

## Resolver el problema

Un fichero dañado o cifrado se sustituye subiendo a la misma carpeta una copia correcta, o sin protección, con el mismo
nombre, y eligiendo **Sobrescribir**. En **Imágenes y vídeos del portal** no se puede sobrescribir, por lo que hay que
eliminar el fichero antes de subir la copia.

Si lo descargas y se abre bien, consulta a quien administra el servidor y envíale el **Mensaje del programa**, que aparece
debajo de la explicación cuando el programa que ha fallado ha dado alguno.

«El problema no está en el fichero.» indica que en el servidor falta un programa. Cuando esté instalado, hay que [regenerar
la miniatura](regenerate-file-thumbnail.md).

Si generar la miniatura necesita más memoria o más tiempo del permitido, puedes [poner tú una
imagen](change-file-thumbnail.md). Cuando la explicación lo indique, también se puede pedir a quien administra el servidor
que dé más memoria a la aplicación.

El fichero índice de un DjVu usa la miniatura de su primera página, que tiene que estar en la misma carpeta. Si falta,
súbela.

## Si no consta el motivo

«No consta el motivo.» aparece en ficheros que fallaron con una versión anterior de nubarchiva. Al [regenerar la
miniatura](regenerate-file-thumbnail.md), si vuelve a fallar, la previsualización ya indica el problema. Si son muchos,
puedes [regenerar las de toda la carpeta](regenerate-thumbnails-from-manager.md) y ver los motivos juntos en [la lista de los
que han fallado](thumbnail-regeneration-report.md).
