---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Unir autoridades repetidas

Al unir dos personas, familias, instituciones o congresos eliges qué autoridad queda. Esa recibe las descripciones de la otra, sus
notas y los datos que le faltaban. Si tienen un dato distinto, como una fecha, hay que elegir uno y el otro se pierde, aunque de
la historia se pueden conservar las dos. Si las dos tienen identificador, se pierde el de la que desaparece.

La unión no se puede deshacer. Aunque después [separes el nombre](#separar-un-nombre), las descripciones y los datos se quedan en
la autoridad que conservaste. Hace falta permiso para modificar y eliminar autoridades.

## Revisar los nombres que parecen repetidos

En **Autoridades**, el botón **Nombres que parecen repetidos** abre los grupos que propone nubarchiva. Vienen con **Unir** marcado
los nombres que solo cambian en la escritura y los de una misma persona con los apellidos delante o detrás, como «Matías Corbalán
Ortega» y «Corbalán Ortega, Matías». Los que pueden ser dos autoridades distintas vienen sin marcar.

Revísalos antes de pulsar **Unir nombres**, que une a la vez todos los grupos marcados de la página. Las autoridades con datos
distintos, como la fecha de nacimiento, se unen por separado, para que elijas cuál se conserva.

![Un grupo con dos nombres de la misma persona y «Unir» marcado.](../../assets/screenshots/es/archivist/authorities/repeated-names.png){ width="638" }

Si quitas la marca de **Unir**, nubarchiva guarda en ese momento que son autoridades distintas y no vuelve a proponer que las
unas. En los que vienen sin marcar, para eso está **No es la misma** o, si son dos nombres, **No son la misma**.

## Unir dos nombres que no se parecen

Dos nombres como el de una institución y sus siglas se unen al editar cualquiera de las dos autoridades, con **Unir con otra
autoridad**. Quedan unidas al confirmarlo, sin esperar a **Guardar**.

## Materias y lugares

Las materias y los lugares se unen [en **Tesauros**](../thesauri/merge-terms.md), donde el otro nombre no se guarda si solo cambia
en la escritura. Si los unes al editar la que quieres conservar, con **Añadir otra forma** y la lupa, no recibe las notas ni los
demás datos de la otra, solo sus descripciones.

## Qué pasa con el otro nombre

El nombre que no conservas pasa a ser otra forma del nombre de la autoridad, y las descripciones que se guarden o se importen con
él quedan enlazadas con ella. Sigue en la lista de **Autoridades**, con **no** en la columna **Forma Autorizada**.

Puede quedar a la vista de quien consulta o como forma oculta, que sirve para las erratas y los nombres que usa otro catálogo.
Quien consulta no ve las ocultas, pero si escribe una entera, con las mismas mayúsculas y tildes, en los campos **Persona:** o
**Institución:** de la búsqueda avanzada, encuentra las descripciones de la autoridad.

Con **Unir con otra autoridad**, y en los nombres repetidos que se unen por separado, eliges tú cómo queda, salvo que los dos solo
cambien en las mayúsculas, las tildes, los espacios o la puntuación del final: entonces queda oculto. En los demás grupos lo
decide nubarchiva, y se lee en cada uno antes de unirlo.

Después puedes cambiarlo al editar la autoridad, con el icono **Ocultar forma**, en la fila del nombre, o con **Mostrar**, en
**Ver las formas ocultas**.

![El campo «Otras formas del nombre», con «Matías Corbalán».](../../assets/screenshots/es/archivist/authorities/other-name-forms.png){ width="636" }

## Separar un nombre

Al editar la autoridad, pulsa la papelera del nombre en **Otras formas del nombre** o, si está oculto, en **Ver las formas
ocultas**. No se borra: al guardar vuelve a ser una autoridad aparte, con **sí** en **Forma Autorizada**.
