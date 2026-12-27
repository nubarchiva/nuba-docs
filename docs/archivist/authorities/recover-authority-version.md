---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Ver y recuperar versiones de una autoridad

Si puedes editar las autoridades, también puedes ver quién ha cambiado cada una y cuándo, y recuperar los datos que tenía
antes de un cambio, todos o solo algunos.

nubarchiva se puede configurar para no guardar los cambios de las autoridades. En ese caso no aparece **Ver historial**.

## Ver qué cambió

**Ver historial** es uno de los iconos de cada autoridad en la **Relación de Autoridades**, donde puedes
[buscarla](find-authority.md). También está al final de su ficha, que se abre pulsando su nombre en una descripción.

![El historial de una persona con dos versiones. En la actual cambió la forma autorizada, que ha perdido el apellido «Ortega», y se añadió la actividad.](../../assets/screenshots/es/archivist/authorities/versions.png){ width="654" }

En el historial pueden aparecer datos que no están en el formulario de la autoridad. Los que no tienen nombre en ningún
formulario se llaman «Otro dato».

## Recuperar datos de una versión

En la lista tienes que elegir el cambio que quieres deshacer, no la versión a la que quieres volver. Después, con **Recuperar
datos de esta versión**, marcas los datos que quieres recuperar. Volverán a estar como antes de ese cambio, aunque se hayan
corregido más tarde, y los demás no se modificarán.

![Los datos de la primera versión junto a los de ahora, con la forma autorizada marcada, el aviso de que el nombre también cambiará en la descripción y el botón Recuperar 1 dato.](../../assets/screenshots/es/archivist/authorities/recover-data.png){ width="654" }

Al recuperar se guarda una versión nueva, a tu nombre, y se conservan las anteriores, así que después puedes volver a
los datos que has sustituido.

## Recuperar el nombre

El nombre que recuperes cambia también en todas las descripciones enlazadas con la autoridad, igual que cuando [lo cambias a
mano](rename-authority.md).

No se puede recuperar si ya lo tiene otra autoridad del mismo tipo, sea como nombre o como otra de sus formas.

## Lo que no se puede recuperar

Las [otras formas del nombre](merge-name-forms.md) de una autoridad no cambian al recuperar una versión. Tampoco se guarda
una versión cuando se añaden o se quitan, así que en el historial no consta quién lo hizo.

Solo se recuperan datos de las formas autorizadas. De una autoridad que se ha unido a otra puedes ver el historial, pero no
recuperar nada.

## Versiones incompletas o sin autor

Si la autoridad ya existía cuando la aplicación empezó a guardar los cambios, la versión más antigua se llama «Primera versión
guardada». Los datos que contiene son los que había antes del primer cambio guardado, que pueden no ser los originales.

Un «Cambio sin autor ni fecha» no quedó registrado cuando se hizo, y por eso solo se sabe qué datos cambiaron. «No consta qué
cambió» aparece en cambios antiguos que se guardaron incompletos.
