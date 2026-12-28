---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Regenerar la miniatura de un fichero

La miniatura de un fichero se regenera en el [gestor](index.md#el-gestor-de-digitalizaciones), con **Cambiar miniatura…**, en
el menú **Más acciones** (⋮) del fichero. En la ventana que se abre, pulsa **Generarla de nuevo a partir de «…»**. La nueva
se genera con la configuración actual, y cambia también en los ficheros que [comparten esa
miniatura](regenerate-thumbnails.md#los-ficheros-que-comparten-miniatura).

![La fila de libro-de-cuentas.png, con su miniatura y el menú Más acciones abierto, en el que está Cambiar miniatura….](../../assets/screenshots/es/regenerar-una-miniatura/menu.png){ width="400" }

Si la miniatura se había [asignado a mano](change-file-thumbnail.md), se sustituye por la que genera nubarchiva y no se puede
recuperar. Si es el caso, aparece un aviso en esa ventana.

La que se hizo con otro programa, por ejemplo una que se copió al almacén, no cambia al regenerarla, salvo que no se pueda
distinguir de las que genera nubarchiva. Para sustituirla hay que asignar otra a mano.

Si la miniatura no se puede generar, el fichero conserva la que tenía, salvo que se hubiera asignado a mano, porque esa se
pierde. Un fichero sin miniatura muestra el icono de su tipo, y [el motivo](know-why-no-thumbnail.md) se puede consultar en su
previsualización.

## En el catálogo público

El catálogo público puede seguir mostrando la miniatura anterior, porque el navegador guarda las que ya ha descargado. Para
ver la nueva, recarga la página con Ctrl+F5 o, en un Mac, con Cmd+Mayús+R.
