---
audience: archivist
type: area
tags:
  - Trabajar en el archivo
---

# Descripción

## Tareas

- [Crear una descripción](create-description.md)
- [Crear varias descripciones parecidas](create-similar-descriptions.md)
- [Editar una descripción](edit-description.md)
- [Mover una descripción a otra serie o fondo](move-description.md)
- [Añadir personas, lugares y materias](add-access-points.md)
- [Eliminar descripciones](delete-description.md)

Para describir hace falta el rol **Archivero** o **Administrador**. Si tienes las descripciones hechas en una hoja de cálculo,
no hay que volver a escribirlas: [las puedes importar](../../admin/import-export/import-spreadsheet.md).

## Quién ve una descripción

Al crearla, solo la ve el personal del archivo. Para que salga en el catálogo público hay que ponerle **Acceso Libre** en
**Visibilidad** ([Publicar una descripción en el OPAC](../opac/publish-in-opac.md)).

## Si has elegido un formulario que no era

Puedes cambiarlo en **Formulario**, incluso después de guardar. No se pierde nada. Lo que acabas de escribir y no
tiene campo en el nuevo aparece al final. Lo que ya estaba guardado se conserva, aunque no lo verás si el nuevo no tiene ese
campo.

## El estado de la descripción

- **Prestada**: lo pone nubarchiva al registrar el préstamo, y lo quita al registrar la devolución.
- **Eliminada**: está marcada para borrarla, pero todavía no se ha borrado. Un administrador la puede recuperar
  ([Eliminar descripciones](delete-description.md#eliminar-muchas-descripciones)).

Si en el formulario no están **Visibilidad** ni **Estado de la descripción**, es que
[un administrador tiene que activarlos](../opac/publish-in-opac.md#mostrar-el-campo-visibilidad-en-el-formulario).

## Cambiar un campo en muchas descripciones

No hace falta ir una por una: se puede cambiar un campo en todas las que salen en una búsqueda. Viene desactivado, y un
administrador lo activa en **Variables de configuración**, con `opac.web.massMods.enabled`.
