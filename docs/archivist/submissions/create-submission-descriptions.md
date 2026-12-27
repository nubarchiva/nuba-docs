---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Crear las descripciones de un ingreso

Si la oficina ha entregado una hoja de cálculo con la relación de los documentos, nubarchiva puede crear con ella una
descripción por cada fila.

## Preparar la hoja

La hoja tiene que estar en `.xls` o `.xlsx` y llevar [las mismas
columnas](../../admin/import-export/spreadsheet-columns.md) que cualquier importación de descripciones. En un ingreso no se
pueden elegir valores por defecto, así que el formulario, el nivel de descripción y el archivo se indican en la [pestaña
«Configuración»](../../admin/import-export/spreadsheet-columns.md#la-pestana-configuracion) de la hoja. El nivel se escribe
con su abreviatura, como `EX` para los expedientes, y el formulario y el archivo, con su identificador, que te puede dar
quien administra nubarchiva. Las descripciones quedan por debajo de la que indique la hoja como superior o, si no indica
ninguna, en la raíz del cuadro.

La hoja puede llevar o no la columna del identificador en el origen (`idOriginal`). Si la lleva, el identificador tiene que
ser distinto en cada fila con datos. Las filas que solo tienen ese identificador se saltan.

Antes de adjuntar la hoja puedes revisarla con **Comprobar hoja**, que no guarda nada, en [**Importación desde hoja de
cálculo**](../../admin/import-export/import-spreadsheet.md). Esa comprobación no avisa de los identificadores en el origen
que faltan o se repiten.

## Crear las descripciones

La hoja se elige en **Relación de documentos**, al [registrar el ingreso](register-submission.md) o al editarlo. Aparece
entonces el botón **Crear descripciones ...** que, cuando lo confirmas, guarda el ingreso y empieza la importación.

El **Resultado de la importación** indica en qué fila y en qué columna está cada problema y [cómo
resolverlo](../../admin/import-export/import-problems.md). Algunos errores detienen la importación, como un identificador en
el origen que falta en una hoja con esa columna, o que está repetido. En ese caso el ingreso queda guardado con la hoja, pero
no se crea ninguna descripción, salvo que la hoja tenga más de 2.000 filas. Corrígela, edita el ingreso, quita la hoja
anterior y adjunta la nueva, con todas sus filas, también las que ya se hubieran guardado.

## Ver las descripciones del ingreso

En **Relación de documentos** aparece cuántas descripciones tiene el ingreso, y al pulsar el número se abren. A partir de ese
momento, el ingreso no se puede eliminar.

## Repetir el proceso con otra hoja

En un ingreso con descripciones, «Haga clic aquí para repetir el proceso» permite adjuntar otra hoja, que sustituye a la
primera. Tiene que llevar todos los documentos del ingreso, no solo los nuevos, porque las descripciones que no están en ella
quedan en estado **Eliminada**. Si falta una fila por error, no basta con volver a importar la hoja completa: después, un
administrador tiene que cambiar el estado de esa descripción en su formulario.

Si la hoja lleva el identificador en el origen, cada fila cambia la descripción que tiene su mismo identificador, y solo en
los campos que trae la hoja. Lo demás se conserva.

Si no lo lleva, cada fila cambia la descripción que se creó con su mismo número de fila, que pierde las digitalizaciones y los datos
añadidos después que no estén en la hoja. Las filas tienen que seguir además en el mismo orden, y las nuevas, ir al final: si se quita
o se inserta una en medio, las siguientes se guardan en las descripciones de otros documentos.

La nueva hoja tiene que llevar esa columna solo si la llevaba la primera. Si se añade o se quita, todas las descripciones se
crean de nuevo y las anteriores quedan en estado **Eliminada**. Las filas que no han cambiado dejan su descripción como está.
