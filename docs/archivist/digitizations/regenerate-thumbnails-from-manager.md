---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Regenerar las miniaturas desde el gestor

En el [gestor](index.md#el-gestor-de-digitalizaciones) se pueden regenerar a la vez las miniaturas de una carpeta con sus
subcarpetas, las de los ficheros y carpetas que selecciones o las de todo el almacén. La opción es siempre
**Regenerar miniaturas**, y está en un sitio distinto en cada caso:

| Qué se regenera | Dónde está **Regenerar miniaturas** |
|---|---|
| Una carpeta | En **Más acciones** (⋮) de la carpeta |
| Lo que has seleccionado | En la barra de la selección |
| Todo el almacén | En **Más acciones** (⋮) de **Inicio**, en el árbol de carpetas. Si el árbol no se ve, pulsa **Carpetas** |

Antes de empezar se elige entre **Solo las que faltan** y **También las que ya existen**, que rehace además [las que generó
nubarchiva](regenerate-thumbnails.md#que-miniaturas-cambian-al-regenerarlas).

Mientras se regeneran puedes seguir trabajando, e incluso salir del gestor. Al volver, una franja encima de las carpetas
muestra cuántos ficheros se han revisado o, si ha terminado, el resultado. Desde ella se puede [detener la
regeneración](stop-thumbnail-regeneration.md) y, cuando acaba, ver [los ficheros que han
fallado](thumbnail-regeneration-report.md).

En cada gestor solo puede haber una regeneración en marcha. Si se interrumpe por un error del servidor, se conserva lo que ya
estaba hecho y puedes volver a lanzarla.

Se puede configurar que solo algunos usuarios regeneren varias miniaturas a la vez. Si no ves **Regenerar miniaturas**, puede
ser por eso o porque el almacén sea de solo lectura.
