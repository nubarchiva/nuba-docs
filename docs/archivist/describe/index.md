---
audience: archivist
type: area
tags:
  - Trabajar en el archivo
---

# Descripción

Al crear una descripción eliges su nivel superior entre las que ya existen, por lo que una serie tiene que estar dada de
alta antes que sus expedientes. El nivel superior [se puede cambiar más adelante](move-description.md). Si cambias el de
una serie, sus expedientes siguen dentro de ella.

Los campos que aparecen, y cuáles son obligatorios, dependen de lo que elijas en **Plantilla** al describir. [Un
administrador puede cambiar los campos de cada plantilla](../../admin/description-setup/change-form-field.md). Algunos
campos tienen junto a su nombre un icono de información que explica qué se espera en ellos, y esa ayuda se abre también
con F1 cuando el cursor está en el campo.

Una descripción se abre siempre con la plantilla con la que se creó. Elegir otra solo cambia los campos que ves en ese
momento. Para que se abra siempre con la que has elegido, selecciona en la misma lista **Abrir siempre con «…»** y guarda la
descripción.

![La lista «Plantilla» desplegada en un expediente, con las plantillas, «Registro MARC» y, al final, «Abrir siempre con» y el nombre de la plantilla elegida.](../../assets/screenshots/es/archivist/describe/template-list.png){ width="480" }

Si la plantilla que eliges no tiene alguno de los campos de la anterior, los datos de ese campo se conservan. Lo que acabas
de escribir en él se muestra al final de la página y se guarda con lo demás, salvo que lo borres ahí. En cambio, lo que ese
campo ya tenía guardado no se ve, y para corregirlo hay que volver a elegir una plantilla que lo tenga.

**Registro MARC**, en la lista **Plantilla**, sustituye al botón «Edición MARC». Muestra los datos de la descripción con la
etiqueta MARC en la que se guarda cada uno, también los que no están en la plantilla, y se pueden corregir con **Editar**.
nubarchiva se puede configurar para que no aparezca.

Para describir varios expedientes parecidos, **Duplicar**, en **Más acciones**, abre una descripción nueva con los datos de
otra, salvo las digitalizaciones, y permite [elegir antes qué campos se copian](create-similar-descriptions.md). Las
descripciones que ya tengas en una hoja de cálculo [se pueden importar](../../admin/import-export/import-spreadsheet.md).

Las personas, los lugares y las materias se añaden en el apartado **Puntos de acceso**. Si un nombre no coincide
exactamente con el de una autoridad, incluidas las tildes, al guardar [se crea una autoridad
nueva](add-access-points.md).

Las descripciones que se crean con **Nueva descripción** son privadas, y las que se crean con **Duplicar** tienen la
misma visibilidad que la original. Para que aparezcan en el catálogo público, su **Visibilidad** tiene que ser
[**Acceso Libre**](../opac/publish-in-opac.md). Ese campo no aparece al describir hasta que un administrador lo activa.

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
