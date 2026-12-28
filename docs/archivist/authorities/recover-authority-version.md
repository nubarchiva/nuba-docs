---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Ver y recuperar versiones de una autoridad

Quien edita las autoridades puede ver también quién ha cambiado cada una y cuándo, y recuperar los datos que tenía
antes de un cambio.

## Ver qué cambió

**Ver historial** está en la lista de [**Autoridades**](find-authority.md) y al final de la ficha que se abre al
pulsar el nombre de una autoridad en una descripción. Si no aparece en ninguno de los dos sitios, es que nubarchiva
está configurado para no guardar los cambios de las autoridades.

![El historial de una persona con dos versiones. En la actual cambió la forma autorizada, que ha perdido el apellido «Ortega», y se añadió la actividad.](../../assets/screenshots/es/archivist/authorities/versions.png){ width="654" }

El historial incluye también los datos que no están en el formulario de la autoridad. «Otro dato» es el que nubarchiva
guarda pero no enseña en ninguno.

## Recuperar datos de una versión

Selecciona en la lista de versiones el cambio que quieres deshacer y pulsa **Recuperar datos de esta versión** debajo
de **Antes**. Los datos que marques volverán a estar como antes de ese cambio, aunque se hayan corregido más tarde.
Para dejarlos como quedaron con el cambio, pulsa el mismo botón debajo de **Después**.

![Los datos de la primera versión junto a los de ahora, con la forma autorizada marcada, el aviso de que el nombre también cambiará en la descripción y el botón Recuperar 1 dato.](../../assets/screenshots/es/archivist/authorities/recover-data.png){ width="654" }

## Recuperar el nombre

También se puede recuperar un nombre que la autoridad conserva ahora como otra forma, a la vista u oculta. El que
tenía hasta ese momento no se guarda entre las otras formas.

No se puede recuperar un nombre que ahora tiene otra autoridad del mismo tipo, tampoco si es una de sus otras formas.

## Lo que no se puede recuperar

El historial no guarda qué [otras formas del nombre](merge-name-forms.md) ha tenido una autoridad ni quién las añadió
o las quitó. Por eso no se recuperan con una versión anterior.

De una autoridad que está unida a otra puedes ver el historial, pero no recuperar datos.

## Versiones incompletas o sin autor

La versión más antigua se llama «Primera versión guardada» si la autoridad ya existía cuando la aplicación empezó a
guardar los cambios. Sus datos son los que había antes del primer cambio guardado o, si la autoridad no ha cambiado
desde entonces, los actuales, que pueden no ser los originales.

Un «Cambio sin autor ni fecha» no se guardó cuando se hizo. nubarchiva lo ha deducido al comparar los datos de dos
versiones.
