---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Ver y recuperar versiones de una autoridad

El historial enseña quién cambió una autoridad, cuándo y qué datos. Si un cambio fue un error, desde él recuperas los
datos que tenía antes, todos o solo los que elijas.

Puedes verlo si puedes editar las autoridades. Se abre desde la **Relación de Autoridades** o desde la ficha de la
autoridad.

## Ver qué cambió

1. En el menú, pulsa **Autoridades** y [busca la autoridad](find-authority.md).
2. Pasa el puntero por su fila y pulsa **Ver historial**, el último icono de la derecha.
3. Pulsa una versión para ver cada dato que cambió, antes y después, con las palabras distintas señaladas.

![El historial de una persona con dos versiones. En la actual cambió la forma autorizada, que ha perdido el apellido «Ortega», y se añadió la actividad.](../../assets/screenshots/es/archivist/authorities/versions.png){ width="654" }

Si estás viendo una descripción, pulsa el nombre de la persona, el lugar o la materia. **Ver historial** está al final
de su ficha.

Las versiones van de la más reciente a la más antigua. La más antigua no tiene un antes: enseña todos los datos.

También salen los datos que el formulario no muestra. El que no tiene nombre en ninguno figura como «Otro dato».

Para salir del historial, pulsa **Volver a la autoridad**, arriba.

## Recuperar datos de una versión

1. En el historial, elige el cambio que quieres deshacer.
2. Debajo de **Antes**, pulsa **Recuperar datos de esta versión**. Salen solo los datos distintos de los de ahora.
3. Marca los que quieres recuperar. Si hay algo que debas saber antes, un aviso debajo del dato lo dice.
4. Pulsa el botón de abajo, que dice cuántos datos has marcado, como **Recuperar 1 dato**.

![Los datos de la primera versión junto a los de ahora, con la forma autorizada marcada, el aviso de que el nombre también cambiará en la descripción y el botón Recuperar 1 dato.](../../assets/screenshots/es/archivist/authorities/recover-data.png){ width="654" }

La autoridad se guarda con esos datos y el historial tiene una versión más, a tu nombre. Las anteriores se conservan,
así que puedes deshacerlo.

Los datos que no marcas se quedan como están, aunque alguien los haya corregido después.

## Si recuperas el nombre

El nombre cambia también en las descripciones enlazadas con la autoridad, como al [cambiarlo a
mano](rename-authority.md). El aviso dice cuántas son.

No puedes marcar el nombre si ya lo tiene otra autoridad del mismo tipo o si ahora está en **Otras formas del
nombre:** de una autoridad. El aviso dice el motivo.

## Lo que no se recupera

Las [otras formas del nombre](merge-name-forms.md) no cambian al recuperar una versión. Añadirlas o quitarlas tampoco
crea una versión, así que el historial no dice quién lo hizo.

Tampoco se recuperan datos de una autoridad unida a otra como otra forma de su nombre. Su historial dice a cuál, y el
enlace **Ir a la forma autorizada** abre la ficha.

## Desde cuándo hay versiones

Una autoridad puede ser anterior al día en que la aplicación empezó a guardar los cambios. Su versión más antigua es
entonces la «Primera versión guardada». Si después ha cambiado, un aviso encima de la lista dice desde cuándo hay
versiones.

Hay dos versiones especiales:

- «Cambio sin autor ni fecha» es un cambio que la aplicación no registró cuando se hizo. Consta qué cambió, no quién
  ni cuándo.
- «No consta qué cambió» es un cambio antiguo que la aplicación guardó incompleto. Si consta que cambió el nombre, dice
  «Cambió: Nombre y quizá otros datos».

Si nubarchiva está configurada para no guardar los cambios de las autoridades, no aparece **Ver historial**.
