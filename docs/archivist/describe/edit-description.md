---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Editar una descripción

Con **Guardar y seguir**, o con Ctrl+S (Cmd+S en un Mac), guardas los cambios y sigues en la descripción, también mientras la
estás creando. La tecla Intro no guarda y, en campos como **Materias**, añade una fila para escribir otra.

Con **Documento** puedes [leer una digitalización al lado del formulario](describe-beside-document.md) mientras escribes.

## Encontrar un campo

**Ir a un campo**, que también se abre con Ctrl+K (Cmd+K en un Mac), busca los campos y las áreas por su nombre. Si un campo tiene
varias casillas, puedes escribir el nombre de una de ellas: en un expediente, con «depósito»
llegas a la de **Signatura**. En las plantillas largas
hay además un **Índice** de las áreas, salvo si la pantalla es estrecha.

Las áreas y los campos que no uses se pueden plegar. Seguirán plegados, solo para ti, en todas las descripciones que abras con la
misma plantilla, y sus datos se guardan igual que los demás. Los campos obligatorios no se pueden plegar mientras estén vacíos.

Para plegarlo todo de una vez, pulsa **Plegar todo**, y abre después solo el área que necesites. **Desplegar todo** abre
todas las áreas y los campos. Mientras no pliegues ni abras otra cosa, **Deshacer**, en el mismo botón, recupera lo que
tenías plegado.

El icono para plegar un campo no se ve hasta que pasas el ratón por encima. Con el teclado se pliegan así:

| | Windows y Linux | Mac |
|---|---|---|
| Plegar el campo en el que está el cursor | Alt+Intro | Opción+Cmd+Intro |
| Plegar el área de ese campo | Alt+Mayús+Intro | Opción+Mayús+Cmd+Intro |

![El área «Medio físico», plegada, con el texto «3 campos, sin datos», y debajo el área «Contexto», desplegada, con el icono para plegar su campo «Productor».](../../assets/screenshots/es/archivist/describe/folded-area.png){ width="640" }

Si marcas **Solo campos con datos**, seguirá marcado cuando abras otras descripciones, aunque tengan otra plantilla, hasta que
lo quites o vayas a un campo vacío desde **Ir a un campo**.

## Cuando los cambios no se guardan

Si falta un dato obligatorio o hay alguno mal escrito, no se guarda ningún cambio, tampoco los que están bien.

Las fechas son distintas, porque se describe lo que dice el documento. Una que no existe, como 31/04/1950, o un periodo que
acaba antes de empezar solo dan un aviso, por si es una errata, y se guardan como están escritos. Las que no se conocen con
exactitud se pueden escribir de forma aproximada, como «Hacia 1930».

![El campo «Fecha(s) de producción» de un expediente, con un periodo de 1748 a 1740 y, debajo, el aviso «El periodo acaba antes de empezar. Comprueba si es una errata.».](../../assets/screenshots/es/archivist/describe/date-warning.png){ width="631" }

Si dos personas editan a la vez la misma descripción, solo valen los cambios de la primera que guarda. A la segunda le
aparece un aviso al guardar, y tiene que volver a abrir la descripción y repetir los suyos.

## Otras formas de cambiar una descripción

El estado **Prestada** se pone solo al [registrar el préstamo](../requests/handle-request.md) y, al [registrar la
devolución](../requests/register-return.md), la descripción pasa a **Descrita**.

Después de guardar un cambio, los datos que había antes [se pueden recuperar](recover-version.md) desde el historial de la
descripción.

nubarchiva también se puede configurar para [cambiar un campo en todas las descripciones de una
búsqueda](modify-many-descriptions.md) sin abrirlas una a una.
