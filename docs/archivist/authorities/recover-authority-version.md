---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Ver y recuperar versiones de una autoridad

Si puedes editar las autoridades, también puedes ver quién ha cambiado cada una y cuándo, y recuperar todos los datos que
tenía antes de un cambio o solo algunos.

## Ver qué cambió

El historial se abre con el icono **Ver historial**, en la lista de [**Autoridades**](find-authority.md). También se llega
desde una descripción: al pulsar el nombre de la autoridad se abre su ficha, que tiene **Ver historial** al final. Si no
aparece en ninguno de los dos sitios, es que nubarchiva está configurado para no guardar los cambios de las autoridades.

![El historial de una persona con dos versiones. En la actual cambió la forma autorizada, que ha perdido el apellido «Ortega», y se añadió la actividad.](../../assets/screenshots/es/archivist/authorities/versions.png){ width="654" }

El historial incluye también los datos que no están en el formulario de la autoridad. Si un dato no tiene nombre en ningún
formulario, se llama «Otro dato».

## Recuperar datos de una versión

Selecciona en la lista el cambio que quieres deshacer y pulsa **Recuperar datos de esta versión** debajo de **Antes**. Los datos
que marques volverán a estar como antes de ese cambio, aunque se hayan corregido más tarde. Para dejarlos como quedaron con el
cambio, pulsa el mismo botón debajo de **Después**.

![Los datos de la primera versión junto a los de ahora, con la forma autorizada marcada, el aviso de que el nombre también cambiará en la descripción y el botón Recuperar 1 dato.](../../assets/screenshots/es/archivist/authorities/recover-data.png){ width="654" }

## Recuperar el nombre

El nombre que recuperas cambia también en las descripciones enlazadas con la autoridad. Si estaba guardado como otra forma del
nombre de esa misma autoridad, deja de serlo y vuelve a ser la forma autorizada.

No se puede recuperar un nombre que ahora es de otra autoridad del mismo tipo, ni como forma autorizada ni como otra forma de su
nombre.

## Lo que no se puede recuperar

Las demás [formas del nombre](merge-name-forms.md) se quedan como están al recuperar una versión. En el historial tampoco consta
quién las añadió o las quitó, porque esos cambios no guardan una versión.

De una autoridad que está unida a otra puedes ver el historial, pero no recuperar datos: solo se recuperan los de las formas
autorizadas.

## Versiones incompletas o sin autor

La versión más antigua se llama «Primera versión guardada» si la autoridad ya existía cuando la aplicación empezó a guardar los
cambios. Sus datos son los que había antes del primer cambio guardado. Si todavía no ha habido ninguno, son los de ahora, que
pueden no ser los originales.

Un «Cambio sin autor ni fecha» no quedó registrado cuando se hizo, y por eso solo se sabe qué datos cambiaron. En algunos cambios
antiguos, que se guardaron incompletos, aparece «No consta qué cambió».
