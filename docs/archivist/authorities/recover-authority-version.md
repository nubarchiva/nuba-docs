---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Ver y recuperar versiones de una autoridad

Si tienes permiso para editar las autoridades, puedes ver los cambios de cada una, con su autor y su fecha, y recuperar los datos
que tenía antes de un cambio.

## Ver qué cambió

**Ver historial** está en la lista de [**Autoridades**](find-authority.md) y al final de la ficha que se abre al
pulsar el nombre de una autoridad en una descripción. Si no aparece en ninguno de los dos sitios, es que nubarchiva
está configurado para no guardar los cambios de las autoridades.

![El historial de una persona con dos versiones. En la actual cambió la forma autorizada, que ha perdido el apellido «Ortega», y se añadió la actividad.](../../assets/screenshots/es/archivist/authorities/versions.png){ width="654" }

El historial incluye también datos que se guardan con la autoridad y no aparecen al editarla. Se llaman «Otro dato»
cuando ninguna plantilla les da un nombre.

## Recuperar datos de una versión

Selecciona en la lista de versiones el cambio que quieres deshacer y pulsa **Recuperar datos de esta versión** debajo
de **Antes**. Los datos que marques volverán a estar como antes de ese cambio, aunque se hayan corregido más tarde.
Para dejarlos como quedaron con el cambio, pulsa el mismo botón debajo de **Después**.

![Los datos de la primera versión junto a los de ahora, con la forma autorizada marcada, el aviso de que el nombre también cambiará en la descripción y el botón Recuperar 1 dato.](../../assets/screenshots/es/archivist/authorities/recover-data.png){ width="654" }

## Recuperar el nombre

Un nombre anterior se puede recuperar aunque la autoridad lo conserve como otra forma del nombre o como forma oculta. El nombre
que tenía hasta entonces queda en el historial, pero no entre las otras formas. El recuperado pasa a todas las descripciones
enlazadas con la autoridad.

No se puede recuperar si ahora lo tiene otra autoridad del mismo tipo, como nombre o como una de sus otras formas. Tampoco se
puede recuperar el nombre de una persona si ahora se llama así una familia, ni el de una familia si se llama así una persona.

## Lo que no se puede recuperar

El historial no guarda qué [otras formas del nombre](merge-name-forms.md) ha tenido una autoridad ni quién las añadió
o las quitó.

De una autoridad que está unida a otra puedes ver el historial, pero no recuperar datos.

Un [cargo o una relación](write-offices-and-relations.md) solo consta en el historial de la ficha donde se escribió, aunque se
haya quitado desde la otra.

## Versiones incompletas o sin autor

La versión más antigua se llama «Primera versión guardada» si la autoridad ya existía cuando la aplicación empezó a
guardar los cambios. Sus datos son los que había antes del primer cambio guardado o, si la autoridad no ha cambiado
desde entonces, los actuales, que pueden no ser los originales.

Un «Cambio sin autor ni fecha» se hizo fuera de nubarchiva.
