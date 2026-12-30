---
audience: archivist
type: area
tags:
  - Trabajar en el archivo
---

# Descripción

El nivel superior de una descripción [se puede cambiar después de crearla](move-description.md). Si mueves una serie, sus
expedientes siguen dentro de ella.

Los campos que aparecen al describir, y cuáles son obligatorios, dependen de la **Plantilla**, que [un administrador puede
modificar](../../admin/description-setup/change-form-field.md). Si un campo tiene ayuda, se muestra con el icono de
información que hay junto a su nombre o pulsando F1 con el cursor en el campo.

Elegir otra plantilla solo cambia los campos que ves. La descripción se seguirá abriendo con la plantilla que tenía, salvo
que selecciones **Abrir siempre con «…»** en la misma lista y guardes la descripción.

![La lista «Plantilla» desplegada en un expediente, con las plantillas, «Registro MARC» y, al final, «Abrir siempre con» y el nombre de la plantilla elegida.](../../assets/screenshots/es/archivist/describe/template-list.png){ width="439" }

Los datos de los campos que la nueva plantilla no tiene se conservan. Los que acabas de escribir pasan al final de la página y
se guardan con los demás. Los que ya estaban guardados no se ven hasta que eliges una plantilla que los tenga o el
**Registro MARC**.

Lo que antes se hacía con el botón «Edición MARC» está ahora en la lista **Plantilla**, en **Registro MARC**, salvo que
nubarchiva esté configurado para ocultarlo. Sirve para corregir un dato en su etiqueta MARC cuando no se puede hacer desde
ninguna plantilla.

Para no empezar desde cero, puedes [duplicar una descripción parecida](create-similar-descriptions.md) o, si ya tienes los
datos en una hoja de cálculo, [importarla](../../admin/import-export/import-spreadsheet.md).

Si el nombre de una persona, un lugar o una materia no coincide exactamente con el de una autoridad, incluidas las tildes, al
guardar [se crea una autoridad nueva](add-access-points.md).

Una descripción creada con **Nueva descripción** es privada, y una creada con **Duplicar** tiene la visibilidad de la original.
Para que aparezca en el catálogo público, su **Visibilidad** tiene que ser [**Acceso Libre**](../opac/publish-in-opac.md). Ese
campo no se ve al describir hasta que un administrador lo activa.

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
