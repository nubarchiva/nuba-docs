---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Unir autoridades repetidas

Al unir dos personas, familias, instituciones o congresos, la autoridad que conservas recibe las descripciones de la otra, sus
cargos y relaciones, sus notas y los datos que le faltaban. Si las dos tienen identificador, solo se guarda el de la que
conservas. La unión no se puede deshacer: aunque después [separes el nombre](#separar-un-nombre), las descripciones y los datos se
quedan en la que conservaste.

Las materias y los lugares se unen [en **Tesauros**](../thesauri/merge-terms.md).

## Revisar los nombres que parecen repetidos

El botón **Nombres que parecen repetidos** está en **Autoridades**, y solo lo ves si tienes permiso para modificar y para eliminar
autoridades.

Antes de pulsar **Unir nombres**, revisa los grupos de la página que tienen marcado **Unir**, porque se unen todos a la vez.
Vienen marcados los que solo cambian en las mayúsculas, las tildes, los espacios o la puntuación del final, y las personas con los
apellidos delante o detrás, como «Matías Corbalán Ortega» y «Corbalán Ortega, Matías». Los que pueden ser dos autoridades
distintas vienen sin marcar. Si dos autoridades tienen datos que no coinciden, como la fecha de nacimiento, se unen por separado,
para que elijas qué se conserva.

![Un grupo con dos nombres de la misma persona, con el que queda elegido y «Unir» marcado.](../../assets/screenshots/es/archivist/authorities/repeated-names.png){ width="638" }

Al desmarcar **Unir**, nubarchiva guarda que son autoridades distintas y no vuelve a proponerte esa unión, aunque salgas sin unir
los demás grupos. En los grupos que vienen sin marcar, pulsa **No es la misma** o **No son la misma** para que no se vuelvan a
proponer.

## Unir dos nombres que no se parecen

Dos nombres como el de una institución y sus siglas se unen al editar cualquiera de las dos autoridades, con **Unir con otra
autoridad**.

## Qué pasa con el otro nombre

El nombre que no conservas pasa a ser otra forma del nombre de la autoridad. Si más adelante se guarda o se importa una descripción
con ese nombre, queda enlazada con la autoridad. En la lista de **Autoridades** sigue apareciendo, con **no** en la columna **Forma
Autorizada**.

Ese otro nombre puede quedar a la vista de quien consulta o como forma oculta. Las formas ocultas sirven para las erratas y los
nombres que usa otro catálogo. Quien consulta no las ve. Aun así, encuentra las descripciones de la autoridad si escribe la forma
completa en los campos **Persona:** o **Institución:** de la búsqueda avanzada, con las mismas mayúsculas y tildes.

Con **Unir con otra autoridad** eliges cómo queda, salvo que los nombres solo cambien en las mayúsculas, las tildes, los espacios
o la puntuación del final: entonces queda oculto. En **Nombres que parecen repetidos** solo eliges cuando dos autoridades se unen
por separado. En los demás grupos lo decide nubarchiva, y antes de unir puedes ver cómo quedará. Después puedes cambiarlo al
editar la autoridad, con **Ocultar forma** y **Mostrar**.

![El campo «Otras formas del nombre» con «Matías Corbalán» en su fila, el botón «Ocultar forma» y «Añadir otra forma».](../../assets/screenshots/es/archivist/authorities/other-name-forms.png){ width="636" }

## Separar un nombre

Un nombre se separa al editar la autoridad, con la papelera de su fila en **Otras formas del nombre**. No se borra: cuando guardas,
vuelve a ser una autoridad aparte, con **sí** en **Forma Autorizada**. Los ocultos se separan con la papelera que tienen en **Ver las formas ocultas**.
