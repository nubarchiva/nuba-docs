---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Ver y recuperar versiones de una descripción

El historial enseña quién cambió una descripción, cuándo y qué datos. Si un cambio fue un error, desde él
recuperas los datos que tenía antes, todos o solo los que elijas.

Puedes verlo si puedes editar la descripción.

## Ver qué cambió

En la ficha de la descripción, baja hasta **Fechas** y pulsa **Ver historial**, debajo de las fechas de creación y de
última modificación. Las versiones van de la más reciente a la más antigua, y cada una dice qué datos cambiaron. Al pulsar una, ves cada uno de ellos antes y después, con las palabras distintas
señaladas. La más antigua no tiene un antes: enseña todos los datos con que empieza el historial.

![El historial de un expediente con dos versiones. En la actual cambió el título, que ha perdido las palabras «del Pósito», y se añadió una nota.](../../assets/screenshots/es/archivist/describe/versions.png){ width="654" }

También salen los datos que el formulario de la descripción no muestra. El que no tiene nombre en ningún formulario
figura como «Otro dato».

Para salir del historial, pulsa **Volver a la descripción**, arriba. La ficha conserva la búsqueda desde la que la
abriste.

## Recuperar datos de una versión

1. En el historial, elige el cambio que quieres deshacer.
2. Debajo de **Antes**, pulsa **Recuperar datos de esta versión**. Salen solo los datos que en esa versión eran
   distintos de los de ahora.
3. Marca los que quieres recuperar. Si hay algo que debas saber antes, un aviso debajo del dato lo dice. Por ejemplo,
   que se quedará vacío o que otra descripción ya tiene esa signatura.
4. Pulsa el botón de abajo, que dice cuántos datos has marcado, como **Recuperar 1 dato**.

![Los datos de la primera versión junto a los de ahora, con el título marcado y el botón Recuperar 1 dato.](../../assets/screenshots/es/archivist/describe/recover-data.png){ width="654" }

La descripción se guarda con esos datos y el historial tiene una versión más, a tu nombre. Las anteriores se conservan,
así que también puedes deshacer lo que acabas de recuperar.

Los datos que no marcas se quedan como están, aunque alguien los haya corregido después de esa versión. Un dato con
varios valores, como las personas, vuelve entero, con los valores que tenía entonces.

## Lo que no se recupera

Al recuperar no cambian la visibilidad, el nivel de descripción, el archivo, el estado, la plantilla ni las
digitalizaciones. Para devolverlos a como estaban, [edita la descripción](edit-description.md).

El historial sí dice quién cambió los cinco primeros, y cuándo. Si una versión solo se distingue de la actual en ellos,
no tiene el botón **Recuperar datos de esta versión**. Añadir o quitar digitalizaciones no crea una versión, y prestar la
descripción o devolverla, tampoco.

## Desde cuándo hay versiones

Una descripción puede ser anterior al día en que la aplicación empezó a guardar los cambios. Su versión más antigua es
entonces la «Primera versión guardada», con los datos que tenía antes de su primer cambio guardado o, si no ha cambiado
desde ese día, con los de ahora. En cuanto hay un cambio guardado, un aviso encima de la lista dice desde cuándo hay
versiones.

Tres versiones se distinguen de las demás:

- La que lleva la marca «Importación» la guardó una importación.
- «Cambio sin autor ni fecha» es un cambio que la aplicación no registró cuando se hizo. El historial sabe qué cambió,
  pero no quién ni cuándo.
- «No consta qué cambió» es un cambio antiguo que la aplicación guardó incompleto. Si consta alguno de los datos que
  cambiaron, dice «Cambió: Título y quizá otros datos».

nubarchiva se puede configurar para no guardar los cambios de las descripciones. En ese caso, la ficha no tiene **Ver
historial**.
