---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Preparar vídeos y audios para el catálogo público

El catálogo público reproduce en el navegador del visitante los vídeos MP4 y los audios MP3, OGG y WAV que adjuntas a
una descripción. Un vídeo AVI o MPEG no se reproduce: el visitante solo puede descargarlo.

Para que el visitante vea la descripción, tiene que estar publicada en el catálogo
([Publicar una descripción en el OPAC](publish-in-opac.md)).

## Preparar el archivo

1. Si el vídeo está en AVI o MPEG, conviértelo a MP4 con un programa de edición de vídeo de tu equipo antes de
   adjuntarlo. El formato más compatible es MP4 con vídeo H.264 y audio AAC.
2. Adjunta el archivo a la descripción.
3. Abre la ficha de la descripción en el catálogo público y pulsa la miniatura del adjunto. Se abre como lo verá el
   visitante: en otra ventana o, si el catálogo está configurado así, encima de la ficha.

## Qué ve el visitante

Un vídeo MP4 se reproduce con el reproductor del propio navegador. En su ventana ocupa el ancho de la página sin pasar
del alto, con el nombre del archivo encima. Encima de la ficha, el nombre del archivo no se ve. Antes de empezar muestra la miniatura del adjunto. El visitante puede
saltar a cualquier punto del vídeo sin esperar a que se descargue entero.

Un audio se reproduce también con el reproductor del navegador.

El aspecto de los controles depende del navegador del visitante. No es el mismo en Chrome, Firefox o Safari.

nubarchiva se puede configurar para guardar los archivos en un almacén remoto. En ese caso el navegador recibe el
vídeo entero, y puede que no salte a un punto hasta que lo haya descargado.

## Un vídeo AVI o MPEG

El visor no intenta reproducirlo. En su lugar, el visitante ve el aviso «Los navegadores no reproducen vídeos en
formato AVI. Descárgalo para verlo con un programa de tu equipo.», o con «MPEG» si es de ese formato, y el botón
**Descargar el vídeo**.

## Si el archivo no se puede cargar

Si el archivo no está en el almacén o el servidor no lo entrega, el visor muestra un aviso en lugar del contenido.
Se aplica a todos los visores del catálogo: vídeo, audio, imagen y documento. En un vídeo dice:

«No se ha podido cargar este vídeo. Inténtalo de nuevo más tarde y, si sigue sin cargarse, comunícalo a la
institución.»

En los demás visores el aviso es el mismo, con «este audio», «esta imagen» o «este documento».

El visor que lee los PDF [por páginas](../../visitor/view-digitized-material.md) tiene sus propios avisos. Si el archivo
no está en el almacén, dice «No se ha encontrado el documento» y «Es posible que se haya sustituido o retirado.».

Si un visitante te comunica que un adjunto no carga, comprueba que el archivo sigue en el almacén.
