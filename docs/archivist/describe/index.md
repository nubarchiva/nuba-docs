---
audience: archivist
type: area
tags:
  - Trabajar en el archivo
---

# Descripción

El nivel superior de una descripción [se puede cambiar después de crearla](move-description.md).

Los campos que aparecen al describir, y cuáles son obligatorios, dependen de la **Plantilla**, que [un administrador puede
modificar](../../admin/description-setup/change-form-field.md). La ayuda de un campo, si la tiene, se abre con el icono de
información o pulsando F1 con el cursor en él.

Una descripción nueva se abrirá después con la plantilla que tenga elegida al guardarla. Si al editarla eliges otra, solo
cambian los campos que ves, salvo que selecciones **Abrir siempre con «…»** en la misma lista y guardes la descripción.

![La lista «Plantilla» desplegada en un expediente, con las plantillas, «Registro MARC» y, al final, «Abrir siempre con» y el nombre de la plantilla elegida.](../../assets/screenshots/es/archivist/describe/template-list.png){ width="439" }

Al cambiar de plantilla no se pierde ningún dato. Lo que acabas de escribir en un campo que la nueva no tiene pasa al final
de la página y se guarda con lo demás. Lo que ya estaba guardado se lee también al final, en «Otros datos que esta plantilla
no muestra», si la plantilla está [configurada para mostrarlo](../../admin/description-setup/change-form-field.md). El botón
que sigue a cada dato, como **En «Completo»**, abre la descripción con una plantilla que lo incluye. Si tu rol solo te
permite usar algunas plantillas, esos datos no te salen.

Ahí no están los campos que la plantilla tiene ocultos: para verlos, elige otra que los muestre. Un dato que no tiene ninguna
plantilla ni la ficha de consulta solo lo ve un administrador, en el **Registro MARC**.

El **Registro MARC**, en la misma lista, solo les sale a los administradores, salvo que nubarchiva esté configurado para
mostrárselo a otro rol o para ocultarlo. Sirve para corregir un dato en su etiqueta MARC cuando no se puede hacer desde
ninguna plantilla.

Si ya tienes los datos en una hoja de cálculo, puedes [importarla](../../admin/import-export/import-spreadsheet.md), y si vas
a describir varios expedientes parecidos, [duplicar el primero](create-similar-descriptions.md).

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
