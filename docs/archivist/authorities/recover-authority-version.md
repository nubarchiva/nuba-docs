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

**Ver historial** es uno de los iconos de cada autoridad en la lista de **Autoridades**, donde puedes
[buscarla](find-authority.md). También está al final de su ficha, que se abre pulsando su nombre en una descripción.

El de una materia o un lugar está al final de su ficha en [**Tesauros**](../thesauri/index.md), y el de cada una de sus otras formas, en
un icono junto a ella.

![El historial de una persona con dos versiones. En la actual cambió la forma autorizada, que ha perdido el apellido «Ortega», y se añadió la actividad.](../../assets/screenshots/es/archivist/authorities/versions.png){ width="654" }

En el historial pueden aparecer datos que no están en la ficha de edición de la autoridad. Los que no tienen nombre en
ninguna plantilla se llaman «Otro dato».

## Recuperar datos de una versión

Elige en la lista el cambio que quieres deshacer, pulsa el botón **Recuperar datos de esta versión** que está debajo de
**Antes** y marca los datos que quieres recuperar. Volverán a estar como antes de ese cambio, aunque se hayan corregido más
tarde, y los demás no se modificarán. El mismo botón debajo de **Después** recupera los datos tal como quedaron con el cambio.

![Los datos de la primera versión junto a los de ahora, con la forma autorizada marcada, el aviso de que el nombre también cambiará en la descripción y el botón Recuperar 1 dato.](../../assets/screenshots/es/archivist/authorities/recover-data.png){ width="654" }

Al recuperar se guarda una versión nueva, a tu nombre, y se conservan las anteriores, así que después puedes volver a
los datos que has sustituido.

## Recuperar el nombre

El nombre que recuperes cambia también en todas las descripciones enlazadas con la autoridad, igual que cuando [lo cambias a
mano](rename-authority.md).

No se puede recuperar un nombre que ya tiene otra autoridad del mismo tipo, ni uno que ahora es otra forma del nombre de
alguna autoridad, aunque sea de la misma.

## Lo que no se puede recuperar

Las [otras formas del nombre](merge-name-forms.md) de una autoridad no cambian al recuperar una versión. Tampoco se guarda
una versión cuando se añaden o se quitan, así que en el historial no consta quién lo hizo.

Solo se recuperan datos de las formas autorizadas. De una autoridad que se ha unido a otra puedes ver el historial, pero no
recuperar nada.

## Versiones incompletas o sin autor

Si la autoridad ya existía cuando la aplicación empezó a guardar los cambios, la versión más antigua se llama «Primera versión
guardada». Contiene los datos que había antes del primer cambio guardado o, si no ha habido ninguno, los de ahora, que
pueden no ser los originales.

Un «Cambio sin autor ni fecha» no quedó registrado cuando se hizo, y por eso solo se sabe qué datos cambiaron. «No consta qué
cambió» aparece en cambios antiguos que se guardaron incompletos.
