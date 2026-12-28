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

Las pestañas **Ficheros del portal** y **Digitalizaciones** del diálogo **Elegir imagen** permiten subir imágenes.
**Digitalizaciones** solo lo ofrece si tu instalación permite añadirlas desde el portal.

1. Abre el diálogo desde el campo de imagen ([Elegir las imágenes de un bloque](choose-images.md)).
2. Pulsa la pestaña y entra en la carpeta donde quieres guardar la imagen.
3. Pulsa **Subir**. Aparece la zona «Arrastra aquí los ficheros o las carpetas, o selecciónalos abajo.».
4. Pulsa **Subir ficheros** y elige una imagen, o arrástrala a esa zona.

La imagen se guarda en esa carpeta y queda elegida: el diálogo se cierra y el campo la muestra. Si la arrastras sobre
una carpeta de la lista, se guarda en ella.

Desde el diálogo se sube una sola imagen cada vez. Si subes varias sueltas, no se guarda ninguna y la pestaña las
nombra. Las que ya están subidas sí se eligen varias a la vez
([Elegir varias imágenes a la vez](choose-images.md#elegir-varias-imagenes-a-la-vez)).

Para subir una carpeta entera, pulsa **Subir** y después **Subir carpeta**. Sus imágenes se guardan en una carpeta con
el mismo nombre, dentro de la actual. No se elige ninguna: entra en la carpeta nueva y elige la imagen.

## Subir desde la administración

1. En **Administración**, apartado **Difusión**, pulsa **Ficheros del portal**.

    ![La pantalla Ficheros del portal, con tres imágenes subidas.](../../assets/screenshots/es/diffusion-portal/choose-images/portal-images.png){ width="638" }

2. Pulsa **Subir**.
3. En la ventana **Subir ficheros**, pulsa **Subir ficheros** y elige las imágenes o los vídeos de tu equipo, o pulsa
   **Subir carpeta** y elige una carpeta.

    ![La ventana Subir ficheros de la pantalla Ficheros del portal.](../../assets/screenshots/es/diffusion-portal/choose-images/upload-window.png){ width="739" }

Los ficheros aparecen en la lista; los de una carpeta, en una carpeta con su nombre. También se admiten
[vídeos MP4](video.md#un-video-de-la-institucion) y [PDF](link-pdf.md), salvo que la configuración de la instalación no los admita.

## Si un fichero no se sube

La pestaña o la ventana dicen qué fichero no se ha guardado y por qué:

- Una imagen ha de ser jpg, jpeg, png, webp o gif. En **Ficheros del portal**, el aviso de otro fichero empieza por
  «No se ha subido «documento.txt» porque solo se admiten estos formatos:» y dice cuáles.
- El contenido no es el que dice el nombre: «No se ha subido «escudo.png» porque no es una imagen».
- Una imagen nueva no sustituye a otra con el mismo nombre en la carpeta: «Ya hay un fichero llamado «escudo.png» en la
  carpeta. Elígelo en la lista o cámbiale el nombre y vuelve a subirlo.».
- Si tu institución tiene una cuota de espacio y la imagen no cabe en lo que queda, no se sube: «escudo.png: no cabe
  en la cuota de espacio (1017,3KB disponibles). Libera espacio eliminando ficheros que ya no necesites o solicita
  ampliar la cuota.».

La pantalla **Ficheros del portal** enseña cuánto ocupa tu institución y su cuota. Si lo que falta es espacio en el
servidor, el aviso lo dice y te pide que avises al equipo técnico.

Los ficheros del sistema operativo, como `Thumbs.db`, `desktop.ini` o `.DS_Store`, no se suben. La ventana solo dice
cuántos se han omitido, sin nombrarlos.

## Qué se guarda en el campo

De una imagen de **Digitalizaciones** o de **Ficheros del portal**, el campo guarda una referencia, por ejemplo
`media://escudo.png`, y no una copia. Esa referencia no sirve para abrirla en el navegador ni para compartirla.
