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
existe, el contenido del fichero sustituye al que tiene en el editor, y si había cambios sin publicar se pierden, por lo que antes
se muestran las diferencias. En los dos casos, los visitantes no ven lo importado hasta que [lo publicas](publish.md).

## Entender lo que dice la revisión

Antes de importar el fichero, **Revisar el archivo** comprueba su contenido. Los errores, como un tipo de bloque que no existe en
este portal, impiden importarlo: hay que corregirlos en el propio fichero y volver a elegirlo con **Cambiar archivo**.

![Lo que dice la revisión de un fichero que se puede importar, con un aviso.](../../assets/screenshots/es/diffusion-portal/import-page/review.png){ width="454" }

Lo que aparece debajo de «Se puede importar, pero revisa antes:» no lo impide, y puedes corregirlo después en el editor. Es lo que
pasa cuando falta un dato obligatorio o una imagen no está en **Ficheros del portal**. Si [subes la imagen](upload-images.md) antes
de importar la página, en la misma carpeta y con el mismo nombre que indica el fichero, no tendrás que volver a elegirla.

La misma revisión se hace al cambiar una página con **Editar YAML**, en **Más acciones** del editor.
