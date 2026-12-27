---
audience: archivist
type: concept
tags:
  - Trabajar en el archivo
---

# Qué miniaturas genera la aplicación

nubarchiva genera la miniatura de un fichero al subirlo, si es de un tipo que la admite. Después se puede regenerar, [la de
un fichero](regenerate-file-thumbnail.md) o [las de muchos a la vez](regenerate-thumbnails-from-manager.md), pero no todas
las miniaturas cambian al hacerlo.

## Qué ficheros tienen miniatura

Tienen miniatura las imágenes que nubarchiva puede leer, como los JPEG, los PNG y los TIFF, y también los PDF, los DjVu y los
vídeos MP4. La de un PDF o un DjVu es su primera página, y la de un vídeo, uno de sus fotogramas. Los demás ficheros aparecen
con el icono de su tipo.

Los vídeos y los DjVu necesitan un programa que instala quien administra el servidor: `ffmpeg` para los MP4 y DjVuLibre para
los DjVu. Con un tercero, Poppler, se generan las de algunos PDF que sin él se quedan sin miniatura o con una incompleta,
como los que tienen una imagen muy grande o imágenes JPEG 2000. Si las miniaturas se han configurado grandes, a un PDF
escaneado puede faltarle la suya por falta de memoria.

Los PDF cifrados no tienen miniatura en ningún caso. Lo están los que piden contraseña y también los que restringen la copia
o la impresión.

Cuando un DjVu tiene cada página en un fichero, su fichero índice, como `_index.djvu`, recibe la miniatura de la primera
página si está en la misma carpeta. No importa cuál se suba antes.

Se puede configurar que la miniatura salga de otra página de los PDF o de otro momento de los vídeos, o que los ficheros de
un tipo no la tengan. El cambio solo afecta a las miniaturas que se generen a partir de entonces.

## Los ficheros que comparten miniatura

Entre las digitalizaciones, los ficheros de una misma carpeta que se llaman igual salvo la extensión comparten miniatura. Si
uno es una imagen, se genera a partir de ella. Si no hay ninguna imagen, como con un PDF y un vídeo, al subirlos se genera a
partir del primero, y al regenerar la de uno de ellos, a partir de ese. Si con ese fichero no se puede, se genera a partir de
otro de ellos.

En **Imágenes y vídeos del portal**, cada fichero tiene la suya.

## Qué miniaturas cambian al regenerarlas

Al regenerar las de muchos ficheros, **Solo las que faltan** no cambia ninguna de las que ya existen, y vuelve a intentar las
que no se pudieron generar.

**También las que ya existen** hace lo mismo y, además, rehace las que generó nubarchiva con la configuración actual, por
ejemplo con otro tamaño u otra calidad. Si alguna no se puede rehacer, se conserva la que había.

Las que se asignaron a mano no cambian con ninguna de las dos opciones. Las que se hicieron con otro programa, por ejemplo una
que se copió al almacén, tampoco, salvo que no se puedan distinguir de las que genera nubarchiva. Para sustituir una de estas
hay que [asignar otra a mano](change-file-thumbnail.md). Una asignada a mano se cambia por la que genera nubarchiva al
[regenerar solo la de ese fichero](regenerate-file-thumbnail.md).

Si después de regenerarlas sigues viendo las anteriores, es porque el navegador las tiene guardadas. Recarga la página con
Ctrl+F5 o, en un Mac, con Cmd+Mayús+R.
