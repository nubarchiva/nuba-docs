---
audience: archivist
type: area
tags:
  - Trabajar en el archivo
---

# Descripción

El nivel superior de una descripción se elige entre las que ya existen, así que una serie se da de alta antes que sus
expedientes. [Se puede cambiar más adelante](move-description.md) y, si es el de una serie, sus expedientes siguen dentro de
ella.

La **Plantilla** decide qué campos aparecen al describir y cuáles son obligatorios, y [un administrador puede
cambiarlos](../../admin/description-setup/change-form-field.md). La ayuda de un campo, si la tiene, se abre también con F1
cuando el cursor está en él.

Puedes cambiar de plantilla en cualquier momento, porque solo cambia lo que ves: la descripción se seguirá abriendo con la
plantilla con la que se creó. Si prefieres que se abra siempre con la que estás viendo, selecciona **Abrir siempre con «…»**
en la lista **Plantilla** y guarda la descripción.

![La lista «Plantilla» desplegada en un expediente, con las plantillas, «Registro MARC» y, al final, «Abrir siempre con» y el nombre de la plantilla elegida.](../../assets/screenshots/es/archivist/describe/template-list.png){ width="480" }

Los datos de los campos que la nueva plantilla no tiene se conservan. Los que acabas de escribir pasan al final de la página y
se guardan con los demás. Los que ya estaban guardados no se ven hasta que vuelves a una plantilla que los tenga.

El botón «Edición MARC» es ahora la opción **Registro MARC** de la lista **Plantilla**. Es el último recurso, para corregir
un dato directamente en su etiqueta MARC cuando no se puede hacer desde ninguna plantilla. nubarchiva se puede configurar para
que no aparezca.

Para describir varios expedientes parecidos, **Duplicar**, en **Más acciones**, abre una descripción nueva con [los campos de
otra que elijas](create-similar-descriptions.md). Las descripciones que ya tengas en una hoja de cálculo [se pueden
importar](../../admin/import-export/import-spreadsheet.md).

Las personas, los lugares y las materias se añaden en **Puntos de acceso**. Si un nombre no coincide exactamente con el de una
autoridad, incluidas las tildes, al guardar [se crea una autoridad nueva](add-access-points.md).

Una descripción creada con **Nueva descripción** es privada, y una creada con **Duplicar** tiene la visibilidad de la original.
En el catálogo público solo aparecen las que tienen [**Acceso Libre**](../opac/publish-in-opac.md) en **Visibilidad**, un campo
que no se ve al describir hasta que un administrador lo activa.

## Tareas

Puedes hacerlas con el rol **Archivero** o **Administrador**.

- [Crear una descripción](create-description.md)
- [Crear varias descripciones parecidas](create-similar-descriptions.md)
- [Editar una descripción](edit-description.md)
- [Ver y recuperar versiones de una descripción](recover-version.md)
- [Cambiar varias descripciones a la vez](modify-many-descriptions.md)
- [Mover una descripción a otra serie o fondo](move-description.md)
- [Añadir personas, lugares y materias](add-access-points.md)
- [Eliminar descripciones](delete-description.md)
