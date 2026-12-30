---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Crear una autoridad

El **Tipo** de una autoridad solo se puede cambiar antes de guardarla por primera vez. Después, si no era el correcto, hay que crear
otra y [eliminar la primera](delete-authority.md).

Si cambias el tipo cuando ya has escrito algo, los datos que no tienen campo en el nuevo pasan al final de la ficha y se guardan con
los demás. Los que no quieras tienes que borrarlos ahí, porque al volver a editar la autoridad ya no se ven, salvo que la plantilla
del nuevo tipo esté [configurada para mostrarlos](../../admin/description-setup/change-form-field.md). En cambio, lo que
hayas escrito en **Otras formas del nombre**, **Cargos** y **Relaciones** no se guarda con el nuevo tipo.

**Ir a un campo** y **Guardar y seguir** funcionan igual que [al editar una descripción](../describe/edit-description.md).

Quien consulta el catálogo no ve una autoridad mientras no esté en alguna descripción que pueda ver. En el caso de una materia o un
lugar, basta con que lo esté otro de los que tiene por debajo en el [tesauro](../thesauri/index.md).

## Familias

En las descripciones, las familias se escriben en los mismos campos que las personas. Si la familia ya está dada de alta con el tipo
**Familia**, la descripción se enlaza con ella. En cambio, un nombre nuevo escrito en **Personas** se crea como persona, y ese tipo
ya no se puede cambiar, por lo que conviene dar de alta la familia antes de describir.

## Nombres repetidos

Dos autoridades del mismo tipo no pueden llamarse igual, y tampoco una persona y una familia. En los demás casos sí, por ejemplo una
persona y una materia.

Si creas la autoridad desde **Autoridades** y ya hay otra que solo se diferencia en las tildes o en las mayúsculas, como «Matias
Corbalan Ortega» y «Matías Corbalán Ortega», no aparece ningún aviso y te quedas con las dos. Después [se pueden
unir](merge-name-forms.md).
