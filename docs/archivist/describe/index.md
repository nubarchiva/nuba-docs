---
audience: archivist
type: area
tags:
  - Trabajar en el archivo
---

# Descripción

Al crear una descripción eliges su nivel superior entre las que ya existen, por lo que una serie tiene que estar dada de alta
antes que sus expedientes. El nivel superior [se puede cambiar más adelante](move-description.md). Si cambias el de una serie,
sus expedientes siguen dentro de ella.

Los campos que aparecen, y cuáles son obligatorios, dependen de la plantilla que elijas en **Plantilla:**, y [un administrador
puede cambiar los campos de cada una](../../admin/description-setup/change-form-field.md). Algunos campos tienen junto a su nombre un icono de información
que explica qué se espera en ellos. Con el cursor en el campo, esa ayuda se abre también con F1 y se cierra con Escape.

También puedes cambiar de plantilla, incluso después de guardar la descripción. Si a la nueva le
falta algún campo de la anterior, los datos de ese campo se conservan. Lo que acabas de escribir en él se muestra al final y se guarda con lo demás, salvo que lo
borres ahí. Lo que ya estaba guardado deja de verse al describir, y para corregirlo hay que volver a elegir una plantilla que
tenga ese campo.

Para describir varios expedientes parecidos, **Guardar y nuevo** guarda la descripción y abre otra con los mismos datos, salvo los
ficheros adjuntos. Las casillas que hay a la izquierda de los campos [indican cuáles se copian](create-similar-descriptions.md). Las descripciones que
ya tengas en una hoja de cálculo [se pueden importar](../../admin/import-export/import-spreadsheet.md).

Las personas, los lugares y las materias se añaden en el apartado **Puntos de acceso**. Si un nombre no coincide exactamente con el
de una autoridad, incluidas las tildes, al guardar [se crea una autoridad nueva](add-access-points.md).

Las descripciones que se crean con **Nueva descripción** son privadas, y las que se crean con **Guardar y nuevo** tienen la
misma visibilidad que la original. Para que aparezcan en el catálogo público, su **Visibilidad** tiene que ser [**Acceso
Libre**](../opac/publish-in-opac.md). Ni ese campo ni **Estado de la descripción** aparecen al describir hasta que un
administrador los activa.

nubarchiva se puede configurar para cambiar un campo en todas las descripciones de una búsqueda sin abrirlas una a una. Por
defecto viene desactivado.

## Tareas

Puedes hacerlas con el rol **Archivero** o **Administrador**.

- [Crear una descripción](create-description.md)
- [Crear varias descripciones parecidas](create-similar-descriptions.md)
- [Editar una descripción](edit-description.md)
- [Mover una descripción a otra serie o fondo](move-description.md)
- [Añadir personas, lugares y materias](add-access-points.md)
- [Eliminar una descripción](delete-description.md)
