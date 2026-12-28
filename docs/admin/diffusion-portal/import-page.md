---
audience: administrator
type: task
tags:
  - Administrar
---

# Importar una página

Puedes añadir al portal una página que tengas en un fichero YAML, como los que se obtienen al [descargar
páginas](download-pages.md). Se hace en **Administración**, apartado **Difusión**, en **Páginas del portal**: pulsa **Más
acciones**, al lado de **Nueva página**, y después **Importar desde archivo…**.

![El menú Más acciones, al lado de Nueva página, con Importar desde archivo….](../../assets/screenshots/es/diffusion-portal/import-page/menu.png){ width="290" }

El nombre del fichero indica de qué página se trata. Si en el portal no hay ninguna con ese nombre, se crea como borrador. Si ya
existe, su contenido se sustituye por el del fichero, y los cambios que tuviera sin publicar se pierden. En los dos casos, los
visitantes no ven lo importado hasta que [lo publicas](publish.md).

## Si la revisión encuentra algo

Los errores, como un tipo de bloque que no existe en este portal, impiden importar el fichero: hay que corregirlos en él y volver
a elegirlo con **Cambiar archivo**.

![Lo que dice la revisión de un fichero que se puede importar, con un aviso.](../../assets/screenshots/es/diffusion-portal/import-page/review.png){ width="454" }

Si falta un dato obligatorio o una imagen que no está en **Ficheros del portal**, el fichero se puede importar y completarse
después en el editor. Si [subes la imagen](upload-images.md) antes de importar la página, en la misma carpeta y con el mismo
nombre que indica el fichero, no tendrás que volver a elegirla.

La página también se puede cambiar directamente en ese formato con **Editar YAML**, en **Más acciones** del editor, y se revisa
igual.
