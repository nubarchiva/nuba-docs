---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Crear una autoridad

El **Tipo** de una autoridad solo se puede cambiar antes de guardarla por primera vez. Si te das cuenta después de que no era el
correcto, tienes que crear otra y [eliminar la primera](delete-authority.md).

Al cambiar el tipo, los datos que no tienen campo en el nuevo aparecen al final de la ficha y se guardan con los demás, salvo que
los borres ahí. Cuando vuelvas a editar la autoridad ya no los verás, a no ser que la plantilla de ese tipo esté [configurada para
mostrarlos](../../admin/description-setup/change-form-field.md). Las autoridades elegidas en **Otras formas del nombre** que no
sean del nuevo tipo no se guardan.

Un campo se encuentra, y los cambios se guardan sin salir, [igual que en una descripción](../describe/edit-description.md).

Quien consulta el catálogo no ve la autoridad hasta que puede ver alguna descripción que tenga su nombre o, si es una materia o un
lugar, el de otra de las que tiene dentro en el [tesauro](../thesauri/index.md).

## Familias

Una familia se escribe en las descripciones en los mismos campos que las personas. Conviene darla de alta antes, con el tipo
**Familia**, porque un nombre nuevo escrito en **Personas** se crea como persona, y el tipo no se puede cambiar después. Si la
familia ya existe, la descripción se enlaza con ella.

## Nombres repetidos

Dos autoridades pueden tener el mismo nombre si son de tipos distintos, como una persona y una materia, pero no si son del
mismo tipo. Tampoco pueden llamarse igual una persona y una familia.

Al crear una autoridad desde aquí no se avisa si ya hay otra que solo cambia en las tildes o en las mayúsculas, como «Matias
Corbalan Ortega» y «Matías Corbalán Ortega». Cuando ya existen las dos, [se pueden unir](merge-name-forms.md).
