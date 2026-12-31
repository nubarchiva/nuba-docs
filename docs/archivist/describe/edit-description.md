---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Editar una descripción

Puedes guardar los cambios y seguir en la descripción con **Guardar y seguir** o con Ctrl+S (Cmd+S en un Mac), también mientras
la estás creando. Intro no guarda: en campos como **Materias**, añade una fila para escribir otra.

## Encontrar un campo

En **Ir a un campo**, que también se abre con Ctrl+K (Cmd+K en un Mac), puedes escribir el nombre de un campo, el de un área o el de
una casilla. En un expediente, por ejemplo, con «depósito» llegas a **Signatura**. Las plantillas largas tienen además un **Índice**
de las áreas, que no aparece si la pantalla es estrecha.

Las áreas y los campos que no uses se pueden plegar. Seguirán plegados, solo para ti, en todas las descripciones que abras con la
misma plantilla, y sus datos se guardan igual que los demás. Un campo obligatorio no se puede plegar mientras esté vacío.

El icono para plegar un campo aparece al pasar el ratón por encima. Con el teclado se hace así:

| | Windows y Linux | Mac |
|---|---|---|
| Plegar el campo en el que está el cursor | Alt+Intro | Opción+Cmd+Intro |
| Plegar el área de ese campo | Alt+Mayús+Intro | Opción+Mayús+Cmd+Intro |

![El área «Medio físico», plegada, con el texto «3 campos, sin datos», y debajo el área «Contexto», desplegada, con el icono para plegar su campo «Productor».](../../assets/screenshots/es/archivist/describe/folded-area.png){ width="640" }

**Solo campos con datos** se queda marcado para las demás descripciones, aunque tengan otra plantilla, hasta que lo quites o vayas a
un campo vacío desde **Ir a un campo**.

## Cambiar el orden de los valores

Cuando un campo tiene varios valores, como **Materias**, al pasar el ratón por uno aparece, junto a la papelera, el icono para
moverlo. Puedes arrastrarlo, o pulsarlo y escribir la posición. Con el teclado, el valor en el que está el cursor se mueve así:

| | Windows y Linux | Mac |
|---|---|---|
| Subirlo un puesto | Ctrl+Mayús+Flecha arriba | Opción+Cmd+Flecha arriba |
| Bajarlo un puesto | Ctrl+Mayús+Flecha abajo | Opción+Cmd+Flecha abajo |

![El campo «Personas» de un expediente mientras se mueve un nombre, con la posición escrita y el hueco donde quedará.](../../assets/screenshots/es/archivist/describe/move-value.png){ width="640" }

El orden importa en los campos configurados para que los hereden las descripciones que hay por debajo, porque solo se hereda el
primer valor: si pones otro delante, pasan a heredar ese. Un cambio que sea solo de orden no aparece en el historial.

## Cuando los cambios no se guardan

Si falta un dato obligatorio o hay alguno mal escrito, no se guarda ningún cambio, tampoco los que están bien. Las fechas que no se
conocen con exactitud se pueden escribir de forma aproximada, como «Hacia 1930».

![El campo «Fecha(s) de producción» de un expediente, con un periodo de 1748 a 1740 y, debajo, el error «La fecha final es anterior a la inicial. Corrígela.».](../../assets/screenshots/es/archivist/describe/field-error.png){ width="631" }

Si dos personas editan a la vez la misma descripción, solo valen los cambios de la primera que guarda. A la segunda le aparece un
aviso al guardar, y tiene que volver a abrir la descripción y repetir los suyos.

## Otras formas de cambiar una descripción

El estado **Prestada** se pone solo al [registrar el préstamo](../requests/handle-request.md). Al [registrar la
devolución](../requests/register-return.md), la descripción pasa a **Descrita**.

Los datos que había antes de un cambio [se pueden recuperar](recover-version.md) desde el historial de la descripción.

nubarchiva también se puede configurar para [cambiar un campo en todas las descripciones de una
búsqueda](modify-many-descriptions.md) sin abrirlas una a una.
