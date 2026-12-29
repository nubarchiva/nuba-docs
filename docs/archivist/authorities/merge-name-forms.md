---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Unir autoridades repetidas

Al unir dos personas, familias, instituciones o congresos, la autoridad que conservas recibe las descripciones de la otra, sus
notas y los datos que le faltaban. Si las dos tienen identificador, el de la que desaparece se pierde. La unión no se puede
deshacer: aunque después [separes el nombre](#separar-un-nombre), las descripciones y los datos se quedan en la que conservaste.

Las materias y los lugares se unen [en **Tesauros**](../thesauri/merge-terms.md).

## Revisar los nombres que parecen repetidos

El botón **Nombres que parecen repetidos** está en **Autoridades**, y solo lo ves si tienes permiso para modificar y para eliminar
autoridades.

Antes de pulsar **Unir nombres**, revisa los grupos de la página que tienen marcado **Unir**, porque se unen todos a la vez. Vienen
marcados los que solo cambian en la escritura y las personas con los apellidos delante o detrás, como «Matías Corbalán Ortega» y
«Corbalán Ortega, Matías». Los que pueden ser dos autoridades distintas vienen sin marcar, y no se unen si no los marcas. Si dos
autoridades tienen datos que no coinciden, como la fecha de nacimiento, se unen por separado, para que elijas qué se conserva.

![Un grupo con dos nombres de la misma persona, con el que queda elegido y «Unir» marcado.](../../assets/screenshots/es/archivist/authorities/repeated-names.png){ width="638" }

Si son autoridades distintas, desmarca **Unir** o, en los que vienen sin marcar, pulsa **No es la misma** o **No son la misma**. Se
guarda en ese momento, aunque salgas sin unir los demás, y nubarchiva no vuelve a proponerte esa unión.

## Unir dos nombres que no se parecen

Dos nombres que no se parecen, como el de una institución y sus siglas, no salen en **Nombres que parecen repetidos**. Se unen al
editar cualquiera de las dos autoridades, con **Unir con otra autoridad**.

## Qué pasa con el otro nombre

El nombre que no conservas pasa a ser otra forma del nombre de la autoridad. Si más adelante se guarda o se importa una descripción
con ese nombre, queda enlazada con la autoridad. En la lista de **Autoridades** sigue apareciendo, con **no** en la columna **Forma
Autorizada**.

Ese otro nombre puede quedar a la vista de quien consulta o como forma oculta. Las formas ocultas sirven para las erratas y los
nombres que usa otro catálogo: quien consulta no las ve, pero si escribe una en la búsqueda avanzada, con las mismas mayúsculas y
tildes, encuentra las descripciones de la autoridad.

Con **Unir con otra autoridad** lo eliges tú, y en **Nombres que parecen repetidos** suele quedar oculto. Si los dos nombres solo
cambian en las mayúsculas, las tildes, los espacios o la puntuación del final, queda oculto en los dos casos. Después puedes
cambiarlo al editar la autoridad, con **Ocultar forma** y **Mostrar**.

![El campo «Otras formas del nombre» con «Matías Corbalán» en su lista y los botones «Añadir forma», «Eliminar forma» y «Ocultar forma».](../../assets/screenshots/es/archivist/authorities/other-name-forms.png){ width="636" }

## Separar un nombre

Un nombre separado vuelve a ser una autoridad aparte, con **sí** en **Forma Autorizada**. Se separa al editar la autoridad, con
**Eliminar forma**, que no lo borra a pesar de cómo se llama, y no cambia nada hasta que guardas. Los ocultos se separan con la
papelera que tienen en **Ver las formas ocultas**.
