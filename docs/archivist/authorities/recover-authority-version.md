---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Ver y recuperar versiones de una autoridad

En el historial de una autoridad puedes ver cómo estaba antes de cada cambio, quién lo hizo y cuándo. Si alguien borró o
estropeó algún dato, desde ahí lo recuperas sin tener que rehacerlo a mano.

Lo puede ver quien puede editar las autoridades, salvo que nubarchiva esté configurada para no guardar sus cambios. En ese
caso no aparece **Ver historial**.

## Ver qué cambió

**Ver historial** está entre los iconos de cada autoridad en la **Relación de Autoridades**, donde puedes
[buscarla](find-authority.md), y al final de su ficha, que también se abre pulsando su nombre en una descripción.

Las versiones van de la más reciente a la más antigua. Al pulsar una aparecen los datos que cambiaron, antes y después,
con las palabras distintas señaladas. En la más antigua, como no hay otra anterior, aparecen todos los datos.

![El historial de una persona con dos versiones. En la actual cambió la forma autorizada, que ha perdido el apellido «Ortega», y se añadió la actividad.](../../assets/screenshots/es/archivist/authorities/versions.png){ width="654" }

También aparecen los datos que no están en el formulario. Si alguno no tiene nombre en ninguno, se llama «Otro dato».

## Recuperar datos de una versión

Pulsa en la lista el cambio que quieres deshacer y, debajo de **Antes**, **Recuperar datos de esta versión**. Aparecen
solo los datos que entonces eran distintos de los de ahora, para que marques todos o algunos. Si conviene que sepas algo
antes de recuperar un dato, lo tienes en un aviso debajo de él.

![Los datos de la primera versión junto a los de ahora, con la forma autorizada marcada, el aviso de que el nombre también cambiará en la descripción y el botón Recuperar 1 dato.](../../assets/screenshots/es/archivist/authorities/recover-data.png){ width="654" }

Los datos que no marques se quedan como están, aunque se hayan corregido después de aquella versión.

Al recuperar se guarda una versión nueva, a tu nombre, y se conservan las anteriores, así que también puedes deshacerlo.

## Recuperar el nombre

Si recuperas el nombre, cambia también en todas las descripciones enlazadas con la autoridad, igual que cuando [lo cambias a
mano](rename-authority.md). En el aviso tienes cuántas son.

No podrás marcarlo si ya se llama así otra autoridad del mismo tipo, o si ese nombre está ahora en **Otras formas del
nombre:** de alguna autoridad.

## Lo que no se puede recuperar

Las [otras formas del nombre](merge-name-forms.md) de una autoridad no cambian al recuperar una versión. Tampoco se guarda
una versión cuando se añaden o se quitan, así que en el historial no consta quién lo hizo.

Si una autoridad es ahora otra forma del nombre de otra, puedes ver su historial, pero no recuperar sus datos, porque solo
se recuperan los de las formas autorizadas. En el historial se indica de qué autoridad es otra forma y, en lugar de **Volver
a la autoridad**, está **Ir a la forma autorizada**, que abre la ficha de esa autoridad.

## Cambios de los que no consta todo

Si la autoridad ya existía cuando la aplicación empezó a guardar los cambios, su versión más antigua se llama «Primera
versión guardada». Cuando ha cambiado desde entonces, encima de la lista se indica a partir de qué fecha hay versiones.

De algunos cambios no se conserva todo:

- «Cambio sin autor ni fecha»: la aplicación no lo registró cuando se hizo. Se sabe qué cambió, pero no quién lo cambió ni
  cuándo.
- «No consta qué cambió»: es un cambio antiguo que se guardó incompleto. Si al menos se sabe que cambió el nombre, aparece
  como «Cambió: Nombre y quizá otros datos».
