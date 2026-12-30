---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Editar una descripción

Al crear o editar una descripción puedes ir guardando los cambios sin salir de ella, con **Guardar y seguir** o pulsando
Ctrl+S (Cmd+S en un Mac).

La tecla Intro no guarda. En una lista de nombres, como **Materias**, abre una fila para añadir otro.

Con cambios sin guardar, el botón **Cerrar** pasa a llamarse **Descartar**.

## Encontrar un campo

En **Ir a un campo**, o pulsando Ctrl+K (Cmd+K en un Mac), se busca por el nombre del campo, por el de una de sus casillas o por
el de un área. Después, lo primero de esa lista permite volver al campo en el que estabas.

Si la plantilla tiene cinco áreas o más y más de quince campos, también hay un **Índice** de las áreas, salvo en una pantalla
estrecha.

Las áreas y los campos que no usas se pueden plegar, y sus datos se guardan igual que los demás. El icono para plegar un campo
solo aparece al pasar el ratón por encima. Con el teclado, Alt+Intro pliega el campo en el que está el cursor, y
Alt+Mayús+Intro, su área. En un Mac son Opción+Cmd+Intro y Opción+Mayús+Cmd+Intro. Un campo obligatorio no se puede plegar
mientras esté vacío.

![Un área plegada, «Medio físico», con el número de campos que tiene, y otra desplegada, «Contexto», con el icono para plegar uno de sus campos.](../../assets/screenshots/es/archivist/describe/folded-area.png){ width="832" }

Lo que pliegas queda así, solo para ti, en todas las descripciones que se abren con esa plantilla. Si llegas a un campo plegado
desde **Ir a un campo**, se despliega solo esa vez. nubarchiva recuerda también si has marcado **Solo campos con datos** y dónde
has dejado el índice, pero en todas las plantillas.

## Cuando los cambios no se guardan

Si falta un dato obligatorio o hay alguno mal escrito, no se guarda ningún cambio, tampoco los que están bien. En el aviso de
arriba están los campos que hay que corregir, y al pulsar uno vas directamente a él.

![El campo «Fecha(s) de producción» de un expediente, con un periodo de 1748 a 1740 y, debajo, el error «La fecha final es anterior a la inicial. Corrígela.».](../../assets/screenshots/es/archivist/describe/field-error.png){ width="631" }

Si no conoces la fecha exacta, puedes escribirla de forma aproximada, como «Hacia 1930».

Cuando dos personas editan a la vez la misma descripción, solo valen los cambios de la primera que guarda. Al guardar, la
segunda recibe un aviso, y tiene que volver a abrir la descripción y repetir los suyos.

## Otras formas de cambiar una descripción

La descripción pasa sola al estado **Prestada** al [registrar el préstamo](../requests/handle-request.md), y a **Descrita** al
[registrar la devolución](../requests/register-return.md).

Si te equivocas en un cambio que ya has guardado, puedes [recuperar los datos anteriores](recover-version.md) desde el
historial de la descripción.

También se puede configurar nubarchiva para [cambiar un campo en todas las descripciones de una
búsqueda](modify-many-descriptions.md), sin abrirlas una a una.
