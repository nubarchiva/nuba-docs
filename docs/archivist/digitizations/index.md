---
audience: archivist
type: area
tags:
  - Trabajar en el archivo
---

# Digitalizaciones

Las digitalizaciones se añaden a una descripción en el campo **Recursos:** de su formulario, y se ven en su ficha. En ese
campo se puede [subir un fichero de tu equipo, elegir uno que ya esté subido o enlazar el de otra
web](add-to-description.md).

Todos los ficheros que se suben se guardan en el gestor de digitalizaciones. Si son muchos, [se suben directamente al
gestor](upload-to-manager.md), por carpetas enteras, y después se eligen desde el formulario de cada descripción o se asocian
con una [hoja de importación](../../admin/import-export/spreadsheet-columns.md). En el gestor se pueden también
[previsualizar](preview-file.md), renombrar, mover y eliminar, y ver [cuántos hay en una carpeta y cuánto
ocupan](folder-statistics.md).

Al subir un fichero, nubarchiva genera su miniatura, que es la imagen con la que aparece en las listas y en el catálogo
público. [No todos los tipos de fichero la tienen](regenerate-thumbnails.md) y, cuando no se ha podido generar, la
previsualización [explica el motivo](know-why-no-thumbnail.md). La miniatura de un fichero se puede [volver a
generar](regenerate-file-thumbnail.md) o [cambiar por una imagen tuya](change-file-thumbnail.md).

Las miniaturas de una carpeta o de todo el gestor [se regeneran a la vez](regenerate-thumbnails-from-manager.md), por ejemplo
cuando se ha cambiado su tamaño en la configuración. Esa regeneración se puede [detener y seguir más
tarde](stop-thumbnail-regeneration.md), y al terminar da [la lista de los ficheros que han
fallado](thumbnail-regeneration-report.md).

## Tareas

- [Añadir digitalizaciones a una descripción](add-to-description.md)
- [Subir digitalizaciones al gestor](upload-to-manager.md)
- [Previsualizar un fichero](preview-file.md)
- [Saber por qué un fichero no tiene miniatura](know-why-no-thumbnail.md)
- [Regenerar la miniatura de un fichero](regenerate-file-thumbnail.md)
- [Cambiar la miniatura de un fichero](change-file-thumbnail.md)
- [Ver las estadísticas de una carpeta](folder-statistics.md)
- [Regenerar las miniaturas desde el gestor](regenerate-thumbnails-from-manager.md)
- [Detener una regeneración y seguirla después](stop-thumbnail-regeneration.md)
- [Ver los ficheros sin miniatura nueva](thumbnail-regeneration-report.md)

## El gestor de digitalizaciones

Está en **Administración**, apartado **Imágenes y digitalizaciones**, **Gestión de digitalizaciones**. Por defecto solo lo
puede usar el rol **Administrador**, aunque se puede configurar para otros roles. Para añadir digitalizaciones desde el
formulario de una descripción basta con el rol **Archivero**.

Las imágenes y los vídeos del portal se guardan aparte, en **Imágenes y vídeos del portal**, dentro del apartado
**Difusión**. Los ficheros se previsualizan, se mueven y se eliminan del mismo modo, y sus miniaturas también se pueden
cambiar y regenerar. En cambio, al subir un fichero no se puede sobrescribir otro con el mismo nombre.

## Lo que se puede personalizar

Se pueden limitar los formatos y el tamaño de los ficheros, y el espacio que ocupan en total. El almacén de digitalizaciones
se puede configurar también como de solo lectura, y entonces el gestor no permite subir, mover ni eliminar ficheros, ni
cambiar sus miniaturas.

El catálogo público se puede configurar para que los PDF se abran con [un visor
propio](../../visitor/view-digitized-material.md), que permite leerlos por páginas, buscar en su texto y citar una página.
Alguna de sus funciones, como descargar, se puede desactivar.
