---
audience: archivist
type: area
tags:
  - Trabajar en el archivo
---

# Descripción

Además de describir una a una, puedes [importar una hoja de cálculo](../../admin/import-export/import-spreadsheet.md) con los
datos que ya tengas y, si varios expedientes se parecen, [duplicar el primero](create-similar-descriptions.md). El nivel
superior que elijas para una descripción [se puede cambiar después](move-description.md).

Los campos que aparecen al describir, y cuáles son obligatorios, dependen de la **Plantilla**, que [un administrador puede
modificar](../../admin/description-setup/change-form-field.md). La ayuda de un campo también se abre pulsando F1 con el
cursor en él.

Una descripción nueva se volverá a abrir con la plantilla que tenía al guardarla. Si al editarla eliges otra, solo
cambian los campos que ves en ese momento. Para que se abra siempre con esa, selecciona **Abrir siempre con «…»**, en la misma
lista, y guarda la descripción.

![La lista «Plantilla» desplegada en un expediente, con las plantillas, «Registro MARC» y, al final, «Abrir siempre con» y el nombre de la plantilla elegida.](../../assets/screenshots/es/archivist/describe/template-list.png){ width="439" }

Al cambiar de plantilla no se pierde ningún dato. Lo que acabas de escribir en un campo que la nueva no tiene pasa al final
de la página y se guarda con lo demás. Los datos que ya estaban guardados se leen también al final, en «Otros datos que esta
plantilla no muestra», si la plantilla está [configurada para
mostrarlos](../../admin/description-setup/change-form-field.md). Para ir al campo de uno de ellos, pulsa el botón que tiene
detrás, como **En «Completo»**, que abre la descripción con una plantilla que lo incluye.

En esos otros datos no aparecen los campos que la plantilla tiene ocultos, que se ven al elegir otra que los muestre. Tampoco
aparece un dato que no está en ninguna plantilla ni en la ficha de consulta: ese solo se ve en el **Registro MARC**. Y si por tu
rol solo puedes usar algunas plantillas, no te saldrá ninguno.

El **Registro MARC** se elige en la lista **Plantilla** y es el último recurso para corregir un dato, directamente en su etiqueta
MARC. Solo les sale a los administradores, aunque nubarchiva se puede configurar para dárselo a otro rol o para ocultarlo a
todos.

Si el nombre que escribes de una persona, un lugar o una materia no coincide exactamente con el de su autoridad, incluidas las
tildes, al guardar [se crea una autoridad nueva](add-access-points.md).

Una descripción creada con **Nueva descripción** es privada, y una creada con **Duplicar** tiene la visibilidad de la original.
Para que aparezca en el catálogo público hay que ponerle [**Acceso Libre**](../opac/publish-in-opac.md) en **Visibilidad**, un
campo que no se ve al describir hasta que un administrador lo activa.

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
