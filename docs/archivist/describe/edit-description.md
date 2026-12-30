---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Editar una descripción

**Guardar** guarda los cambios y sale de la descripción. Con **Guardar y seguir** se guardan sin salir, y el cursor se queda
en el campo en el que estabas. También puedes pulsar Ctrl+S o, en un Mac, Cmd+S. La tecla Intro no guarda: en una lista de
nombres, como **Materias**, abre una fila para añadir otro.

Para salir sin guardar, pulsa **Descartar**, que pide antes confirmación. Si no has cambiado nada, el botón se llama
**Cerrar**.

## Si hay algo que corregir

Cuando falta un dato obligatorio o hay uno mal escrito, no se guarda ningún cambio. Debajo de cada campo se lee qué hay que
corregir, y arriba, un aviso con el nombre de esos campos. Al pulsar uno, el cursor pasa a él.

En **Fecha(s) de producción** no se puede guardar un día o un mes que no existen, como 31/04/1928, ni un periodo que termina antes de
empezar. Una fecha aproximada, como «Hacia 1930», sí se admite.

![El campo «Fecha(s) de producción» de un expediente, con un periodo de 1748 a 1740 y, debajo, el error «La fecha final es anterior a la inicial. Corrígela.».](../../assets/screenshots/es/archivist/describe/field-error.png){ width="631" }

## Si otra persona edita la misma descripción

Si dos personas editan a la vez la misma descripción, solo se guardan los cambios de la primera que pulsa **Guardar**. La
segunda tiene que volver a abrir la descripción, que ya tendrá esos cambios, y repetir los suyos.

## Lo que no hay que cambiar a mano

El estado **Prestada** no hace falta ponerlo a mano. nubarchiva lo pone al [registrar el préstamo](../requests/handle-request.md)
y, al [registrar la devolución](../requests/register-return.md), la descripción pasa a **Descrita**.

Los datos que tenía una descripción antes de un cambio ya guardado se pueden recuperar [desde su
historial](recover-version.md).

nubarchiva se puede configurar para [cambiar un campo en todas las descripciones de una
búsqueda](modify-many-descriptions.md) sin abrirlas una a una.
