---
audience: archivist
type: area
tags:
  - Trabajar en el archivo
---

# Descripción

Puedes describir de una en una, [importar una hoja de cálculo](../../admin/import-export/import-spreadsheet.md) con los
datos que ya tengas o, si varios expedientes se parecen, [duplicar el primero](create-similar-descriptions.md). El nivel
superior que elijas para una descripción [se puede cambiar después](move-description.md).

Los campos que aparecen al describir, y cuáles son obligatorios, dependen de la **Plantilla**, que [un administrador puede
modificar](../../admin/description-setup/change-form-field.md). La ayuda de un campo, si la tiene, también se abre pulsando F1 con el
cursor en él.

Una descripción nueva se volverá a abrir con la plantilla que tenía al guardarla. Si al editarla eliges otra en la lista
**Plantilla**, solo cambia qué campos ves, y la próxima vez se abrirá con la de antes. Para cambiar eso en esa descripción,
selecciona **Abrir siempre con «…»**, al final de la lista, y guarda.

![La lista «Plantilla» desplegada en un expediente, con las plantillas, «Registro MARC» y, al final, «Abrir siempre con» y el nombre de la plantilla elegida.](../../assets/screenshots/es/archivist/describe/template-list.png){ width="439" }

Al cambiar de plantilla no se pierde ningún dato. Lo que acabas de escribir en un campo que la nueva no tiene pasa al final
de la página y se guarda con lo demás. Si la plantilla está [configurada para
mostrarlos](../../admin/description-setup/change-form-field.md), al final salen también los datos ya guardados que no tienen
campo en ella, en «Otros datos que esta plantilla no muestra». Para cambiar uno que esté en otra plantilla, pulsa el botón que lo sigue, como
**En «Completo»**: abre la descripción con una plantilla que tiene ese campo.

Ahí no salen todos los datos:

- Los de un campo que el administrador ha ocultado en esa plantilla se ven al elegir otra que lo muestre.
- Los que no tienen campo en ninguna plantilla ni salen al consultar la descripción solo se ven en el **Registro MARC**. Pide a
  un administrador que los corrija o que añada el campo a una plantilla.
- Si tu rol solo te deja usar algunas plantillas, ese apartado no aparece.

El **Registro MARC** se elige en la lista **Plantilla**, es lo que antes abría el botón «Edición MARC» y permite corregir un dato directamente en su etiqueta MARC cuando no
se puede desde ninguna plantilla. Solo les sale a los administradores, salvo que nubarchiva esté configurado para dárselo a
otro rol o para ocultarlo a todos.

Si el nombre que escribes de una persona, un lugar o una materia no coincide exactamente con el de su autoridad, incluidas las
tildes, al guardar [se crea una autoridad nueva](add-access-points.md).

Una descripción creada con **Nueva descripción** es privada, y una creada con **Duplicar** tiene la visibilidad de la original.
Para que aparezca en el catálogo público tiene que tener [**Acceso Libre**](../opac/publish-in-opac.md) en **Visibilidad**, un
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
