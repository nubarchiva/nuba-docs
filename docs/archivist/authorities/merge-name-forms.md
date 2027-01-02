---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Unir autoridades repetidas

Al unir dos personas, familias, instituciones o congresos, la autoridad que queda recibe las descripciones de la otra, sus notas y
los datos que le faltaban. Cuando las dos tienen un dato distinto, como una fecha, eliges uno y el otro se pierde. Solo las
historias se pueden conservar las dos. Si ambas tienen identificador, se pierde el de la que desaparece.

La unión no se puede deshacer. Aunque después [separes el nombre](#separar-un-nombre), las descripciones y los datos se quedan en la
autoridad que conservaste. Hace falta permiso para modificar y eliminar autoridades.

## Revisar los nombres que parecen repetidos

Están en **Autoridades**, en **Nombres que parecen repetidos**. Vienen con **Unir** marcado los que solo cambian en las mayúsculas,
las tildes, los espacios o la puntuación del final, y las personas con los apellidos delante o detrás, como «Matías Corbalán Ortega»
y «Corbalán Ortega, Matías».

Revísalos antes de pulsar **Unir nombres**, que une a la vez todos los grupos marcados de la página. **Unir solo este grupo** une
uno. Las autoridades con datos distintos, como la fecha de nacimiento, se unen por separado, para que elijas cuál se conserva.

![Un grupo con dos nombres de la misma persona y «Unir» marcado.](../../assets/screenshots/es/archivist/authorities/repeated-names.png){ width="638" }

Si quitas la marca a un grupo que venía marcado, nubarchiva guarda en ese momento que son autoridades distintas y no vuelve a
proponer que las unas. En los que vienen sin marcar, eso se hace con **No es la misma** o **No son la misma**.

## Unir dos nombres que no se parecen

Dos nombres como el de una institución y sus siglas se unen al editar cualquiera de las dos autoridades, con **Unir con otra
autoridad**. Quedan unidas al confirmarlo, sin esperar a **Guardar**.

## Materias y lugares

Se unen [en **Tesauros**](../thesauri/merge-terms.md). También se pueden unir desde **Otras formas del nombre**, al editar la
autoridad que quieres conservar, pero así no recibe las notas ni los demás datos de la ficha de la otra. En este caso la unión se
hace al pulsar **Guardar**.

Si los dos nombres solo cambian en las mayúsculas, las tildes, los espacios o la puntuación del final, el otro no se guarda.

## Qué pasa con el otro nombre

El nombre que no conservas pasa a ser otra forma del nombre de la autoridad, y las descripciones que se guarden o se importen con él
quedan enlazadas con ella. Sigue en la lista de **Autoridades**, con **no** en la columna **Forma Autorizada**.

Puede quedar a la vista de quien consulta o como forma oculta, que sirve para las erratas y los nombres que usa otro catálogo. Quien
consulta no ve las ocultas, pero si escribe una entera, con las mismas mayúsculas y tildes, en los campos **Persona:** o
**Institución:** de la búsqueda avanzada, encuentra las descripciones de la autoridad.

Al unirlas eliges cómo queda el otro nombre, salvo en los nombres repetidos que no se unen por separado, donde lo decide nubarchiva.
Si los dos solo cambian en la escritura, el otro queda siempre oculto.

Después puedes cambiarlo al editar la autoridad, con el icono **Ocultar forma**, en la fila del nombre, o con **Mostrar**, en **Ver
las formas ocultas**.

![El campo «Otras formas del nombre», con «Matías Corbalán».](../../assets/screenshots/es/archivist/authorities/other-name-forms.png){ width="636" }

## Separar un nombre

Al editar la autoridad, pasa el puntero por el nombre y pulsa su papelera en **Otras formas del nombre** o, si está oculto, en **Ver
las formas ocultas**. No se borra: al guardar vuelve a ser una autoridad aparte, con **sí** en **Forma Autorizada**,
y nubarchiva no vuelve a proponer que las unas.
