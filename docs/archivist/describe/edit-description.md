---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Editar una descripción

Con **Guardar y seguir**, o con Ctrl+S (Cmd+S en un Mac), guardas los cambios y sigues en la descripción, también mientras la
estás creando. La tecla Intro no guarda y, en una lista de nombres como **Materias**, añade una fila para escribir otro.

El botón **Cerrar** sale de la descripción. Con cambios sin guardar se llama **Descartar**, y los pierdes al confirmarlo.

## Encontrar un campo

**Ir a un campo**, que también se abre con Ctrl+K (Cmd+K en un Mac), busca por el nombre de los campos, de sus casillas y de las
áreas. Una vez que has ido a un campo, lo primero que aparece en esa lista es el campo en el que estabas antes, por si quieres
volver a él. Las plantillas que tienen al menos cinco áreas y más de quince campos llevan además un **Índice** de las áreas, que no
aparece si la pantalla es estrecha.

Las áreas y los campos que no uses se pueden plegar. Seguirán plegados, solo para ti, en todas las descripciones que abras con la
misma plantilla, y sus datos se guardan igual que los demás. Si vas a uno de ellos desde **Ir a un campo**, se despliega, pero la
próxima vez volverá a estar plegado. Los campos obligatorios no se pueden plegar mientras estén vacíos.

El icono para plegar un campo no se ve hasta que pasas el ratón por encima. Con el teclado, el campo en el que está el cursor se
pliega con Alt+Intro, y su área, con Alt+Mayús+Intro. En un Mac se hace con Opción+Cmd+Intro y con Opción+Mayús+Cmd+Intro.

![El área «Medio físico», plegada, con el texto «3 campos, sin datos», y debajo el área «Contexto», desplegada, con el icono para plegar su campo «Productor».](../../assets/screenshots/es/archivist/describe/folded-area.png){ width="832" }

Si marcas **Solo campos con datos**, seguirá marcado cuando abras otras descripciones, aunque tengan otra plantilla. El índice
también se queda donde lo hayas puesto.

## Cuando los cambios no se guardan

Si falta un dato obligatorio o hay alguno mal escrito, no se guarda ningún cambio, tampoco los que están bien. Para ir a cada
campo que hay que corregir, pulsa su nombre en el aviso de arriba. Las fechas que no se conocen con exactitud se pueden escribir
de forma aproximada, como «Hacia 1930».

![El campo «Fecha(s) de producción» de un expediente, con un periodo de 1748 a 1740 y, debajo, el error «La fecha final es anterior a la inicial. Corrígela.».](../../assets/screenshots/es/archivist/describe/field-error.png){ width="631" }

Si dos personas editan a la vez la misma descripción, solo valen los cambios de la primera que guarda. A la segunda le
aparece un aviso al guardar, y tiene que volver a abrir la descripción y repetir los suyos.

## Otras formas de cambiar una descripción

El estado **Prestada** se pone solo al [registrar el préstamo](../requests/handle-request.md) y, al [registrar la
devolución](../requests/register-return.md), la descripción pasa a **Descrita**.

Después de guardar un cambio, los datos que había antes [se pueden recuperar](recover-version.md) desde el historial de la
descripción.

nubarchiva también se puede configurar para [cambiar un campo en todas las descripciones de una
búsqueda](modify-many-descriptions.md) sin abrirlas una a una.
