---
audience: archivist
type: area
tags:
  - Trabajar en el archivo
---

# Descripción

Una descripción es la ficha de un fondo, una serie, un expediente o un documento de tu archivo: su título, sus fechas, su
signatura, de qué trata. Las descripciones son la base de todo lo demás, porque son lo que se encuentra al buscar, lo que se
publica en el catálogo, lo que se pide en préstamo y a lo que se asocian las digitalizaciones.

## Cómo se organizan

Las descripciones forman el cuadro de clasificación del archivo: cada fondo tiene por debajo sus series, y cada serie, sus
expedientes. En el formulario, **Nivel de Descripción** indica si se trata de un fondo, una serie o un expediente, y **Nivel
Superior**, de qué otra descripción depende.

El nivel superior se elige entre las descripciones que ya existen, así que antes de describir una serie tiene que estar su
fondo. Si más adelante una descripción tiene que ir en otra serie u otro fondo, la puedes mover, y con ella van las que tenga por
debajo. Mientras tenga alguna, no se puede eliminar.

## Cómo se describe

Se describe en un formulario, que se abre con **Nueva descripción**, en el menú, o al editar una descripción que ya existe.
Hay uno para cada tipo, como «Descripción de una Serie» o «Descripción de un Expediente», con los campos que le
corresponden. Los obligatorios llevan un asterisco. Quien administra la aplicación decide qué campos tiene cada formulario, en
qué orden y [cuáles son obligatorios](../../admin/description-setup/change-form-field.md). Si hay varios archivos, arriba se
elige también a cuál pertenece la descripción, en **Archivo**.

Si has empezado con un formulario que no era, elige el correcto en **Formulario**, incluso después de guardar. No se pierde
nada: los datos que no tienen campo en el nuevo aparecen al final y se guardan con los demás. Ahí puedes borrarlos, pero para
corregirlos tienes que volver al formulario anterior.

En los campos que admiten varios valores, cada uno se añade a la lista con **Añadir**. Si guardas sin pulsarlo, lo que hayas
escrito se añade igualmente.

Cuando hay que dar de alta muchas descripciones, no hace falta empezar siempre de cero: puedes crear cada una a partir de la
anterior o, si ya tienes los datos en una hoja de cálculo,
[importarlas todas a la vez](../../admin/import-export/import-spreadsheet.md).

## Quién la ve y en qué situación está

Las descripciones nuevas son privadas: las ve el personal del archivo, pero no aparecen en el catálogo público hasta que su
**Visibilidad** es **Acceso Libre** ([Publicar una descripción en el OPAC](../opac/publish-in-opac.md)).

El **Estado de la descripción** indica en qué situación está. Algunos estados cambian lo que se puede hacer con ella:

- **Prestada**: no se puede volver a prestar hasta que se devuelva. Este estado se pone solo al registrar el préstamo, y se
  quita al registrar la devolución.
- **Expurgada**: ya no se puede solicitar ni prestar.
- **Eliminada**: está marcada para borrarla, pero todavía se puede recuperar
  ([Eliminar descripciones](delete-description.md#eliminar-muchas-descripciones)).

El formulario no tiene estos dos campos hasta que
[un administrador los activa](../opac/publish-in-opac.md#mostrar-el-campo-visibilidad-en-el-formulario).

## Tareas

Puedes hacerlas con el rol **Archivero** o **Administrador**.

- [Crear una descripción](create-description.md)
- [Crear varias descripciones parecidas](create-similar-descriptions.md)
- [Editar una descripción](edit-description.md)
- [Mover una descripción a otra serie o fondo](move-description.md)
- [Añadir personas, lugares y materias](add-access-points.md)
- [Eliminar descripciones](delete-description.md)

## Lo que se puede personalizar

nubarchiva se puede configurar para cambiar un mismo campo en todas las descripciones de una búsqueda a la vez. Viene
desactivado.
