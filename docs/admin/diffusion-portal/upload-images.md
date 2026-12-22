---
audience: administrator
type: task
tags:
  - Administrar
---

# Subir imágenes y vídeos al portal

Una imagen de tu equipo se sube sin salir del editor, desde el diálogo en que la eliges, y queda elegida en el campo.
También se suben imágenes y vídeos desde la administración.

## Subir una imagen desde el diálogo

Las pestañas **Imágenes y vídeos del portal** y **Digitalizaciones** del diálogo **Elegir imagen** permiten subir
imágenes. Si tu instalación no permite añadir digitalizaciones desde el portal, la pestaña **Digitalizaciones** no
ofrece subir.

1. Abre el diálogo desde el campo de imagen ([Elegir las imágenes de un bloque](choose-images.md)).
2. Pulsa la pestaña y entra en la carpeta donde quieres guardar la imagen.
3. Pulsa **Subir**. Aparece la zona «Arrastra aquí los ficheros o las carpetas, o selecciónalos abajo.».
4. Pulsa **Subir ficheros** y elige una imagen, o arrástrala a esa zona.

La imagen se guarda en la carpeta en que estás y queda elegida: el diálogo se cierra y el campo la muestra. Si la
arrastras sobre una carpeta de la lista, se guarda en esa carpeta.

Desde el diálogo se sube una sola imagen cada vez. Si subes varias sueltas a la vez, no se guarda ninguna y la pestaña
lo dice con el nombre de cada una. Las que ya están subidas sí se eligen varias a la vez
([Elegir varias imágenes a la vez](choose-images.md#elegir-varias-imagenes-a-la-vez)).

Para subir una carpeta entera, pulsa **Subir** y después **Subir carpeta**. Sus imágenes se guardan en una carpeta con
el mismo nombre, dentro de la carpeta en que estás. No se elige ninguna: entra en la carpeta nueva y elige la imagen.

## Subir desde la administración

1. En **Administración**, apartado **Difusión**, pulsa **Imágenes y vídeos del portal**.

    ![Las tres imágenes subidas a Imágenes y vídeos del portal.](../../assets/screenshots/es/diffusion-portal/choose-images/portal-images.png){ width="638" }

2. Pulsa **Subir**.
3. En la ventana **Subir ficheros**, pulsa **Subir ficheros** y elige las imágenes o los vídeos de tu equipo, o pulsa
   **Subir carpeta** y elige una carpeta.

    ![La ventana Subir ficheros de Imágenes y vídeos del portal.](../../assets/screenshots/es/diffusion-portal/choose-images/upload-window.png){ width="739" }

Los ficheros aparecen en la lista. Los de una carpeta, en una carpeta con su nombre. Arriba, la ventana lleva la ayuda
de los vídeos MP4 ([Un vídeo de la institución](video.md#un-video-de-la-institucion)).

## Si un fichero no se sube

La pestaña o la ventana dicen qué fichero no se ha guardado y por qué:

- Solo se admiten imágenes en formato jpg, jpeg, png, webp o gif. Con otro fichero, el aviso es por ejemplo
  «documento.txt: extensión no permitida (permitidas: jpg, jpeg, png, webp, gif).».
- Una imagen nueva no sustituye a otra con el mismo nombre en la carpeta: «Ya hay un fichero llamado «escudo.png» en la
  carpeta. Elígelo en la lista o cámbiale el nombre y vuelve a subirlo.».
- Si tu institución tiene una cuota de espacio y la imagen no cabe en lo que queda, no se sube: «escudo.png: no cabe
  en la cuota de espacio (1017,3KB disponibles). Libera espacio eliminando archivos que ya no necesites o solicita
  ampliar la cuota.».

La pantalla **Imágenes y vídeos del portal** de la administración enseña cuánto ocupa tu institución y su cuota. Si lo
que falta es espacio en el servidor, el aviso lo dice y te pide que avises a quien administra la instalación.

Los ficheros que crea el propio sistema operativo, como `Thumbs.db`, `desktop.ini` o `.DS_Store`, no se suben. La
ventana solo dice cuántos se han omitido, sin nombrarlos.

## Qué se guarda en el campo

Al elegir una imagen de **Digitalizaciones** o de **Imágenes y vídeos del portal**, el campo guarda una referencia a esa
imagen, por ejemplo `media://escudo.png`. No se copia nada: la página usa la imagen del almacén. Esa referencia solo
la entiende el portal: no sirve para abrirla en el navegador ni para compartirla.
