---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Editar una descripción

Al crear o editar una descripción puedes ir guardando los cambios sin salir de ella, con **Guardar y seguir** o pulsando
Ctrl+S (Cmd+S en un Mac). El cursor se queda en el campo en el que estabas. **Guardar**, en cambio, los guarda y sale.

La tecla Intro no guarda. En una lista de nombres, como **Materias**, abre una fila para añadir otro.

El botón para salir sin guardar se llama **Cerrar** mientras no hayas cambiado nada. Si hay cambios, se llama **Descartar** y
pide confirmación.

## Cuando los cambios no se guardan

Si falta un dato obligatorio o hay alguno mal escrito, no se guarda ningún cambio, tampoco los que están bien. Cada error se
explica debajo de su campo, y en el aviso de arriba están los nombres de todos los campos que hay que corregir. Pulsa uno para
ir directamente a él.

Las fechas de **Fecha(s) de producción** tienen que existir, así que 31/04/1928 no se admite, y un periodo no puede terminar
antes de empezar. Sí puedes escribir una fecha aproximada, como «Hacia 1930».

![El campo «Fecha(s) de producción» de un expediente, con un periodo de 1748 a 1740 y, debajo, el error «La fecha final es anterior a la inicial. Corrígela.».](../../assets/screenshots/es/archivist/describe/field-error.png){ width="631" }

Cuando dos personas editan a la vez la misma descripción, solo se guardan los cambios de la primera que pulsa **Guardar**. La
otra tiene que volver a abrirla, ya con esos cambios, y repetir los suyos.

## Otras formas de cambiar una descripción

El estado **Prestada** lo pone nubarchiva al [registrar el préstamo](../requests/handle-request.md), y al [registrar la
devolución](../requests/register-return.md) lo cambia por **Descrita**, así que no hace falta que lo hagas a mano.

Los datos que había antes de un cambio ya guardado se pueden recuperar [desde el historial de la
descripción](recover-version.md).

También se puede configurar nubarchiva para [cambiar un campo en todas las descripciones de una
búsqueda](modify-many-descriptions.md), sin abrirlas una a una.
