---
audience: administrator
type: task
tags:
  - Administrar
---

# Importar un tesauro

Con una hoja de cálculo puedes cargar de una vez las materias o los lugares, cada término dentro de su término general. Cuando el
tesauro está cargado, la búsqueda de un término encuentra también las descripciones que tienen alguno de sus términos específicos.

Se hace en **Administración**, apartado **Importación y exportación**, con **Importación de un tesauro**. Las materias y los
lugares se importan por separado, con una hoja para cada uno.

## Preparar la hoja

La hoja puede ser `.xls` o `.xlsx`. Cada término ocupa una fila, y los títulos de las columnas van en la primera fila de la primera
pestaña. En la pantalla de importar se explica qué se escribe en cada columna y se puede descargar una hoja de ejemplo. Los nombres
que pongas en **Formas no preferentes** también sirven para buscar las descripciones de su término.

## Revisar los cambios e importar

Al elegir la hoja todavía no se importa nada. Antes puedes ver qué va a cambiar y, si despliegas **Cómo quedará el tesauro**, el
lugar que va a ocupar cada término.

![«Qué va a cambiar», con 12 términos nuevos, y «Cómo quedará el tesauro» desplegado, con las materias de la hoja en árbol. Debajo, el botón «Importar hoja».](../../assets/screenshots/es/admin/import-export/import-thesaurus/preview.png){ width="652.5" }

Basta un error en una fila para que no se pueda importar la hoja. Cuando la hayas corregido, tienes que volver a elegirla.

![La lista de errores de una hoja, con la fila y el término de cada uno, «Qué ocurre» y «Cómo se corrige».](../../assets/screenshots/es/admin/import-export/import-thesaurus/problems.png){ width="636" }

Al terminar la importación, las descripciones afectadas se vuelven a indexar solas, y hasta que acaba la indexación las búsquedas
pueden no encontrar lo que has cambiado.

## Importar la hoja otra vez

Los términos que ya existen conservan sus descripciones. Lo que pongas en una celda sustituye a lo que había en el tesauro, pero una
celda vacía no borra nada, y los términos que no están en la hoja se quedan donde estaban. Para eliminar un término o vaciar uno de
sus datos está **Tesauros**, en el menú.

La importación reconoce los términos por su nombre. Si cambias un nombre, cámbialo primero [en la
autoridad](../../archivist/authorities/rename-authority.md) y después en todas las celdas de la hoja donde aparezca. Si solo lo
cambias en la autoridad o solo en la hoja, la importación crea otro término.

## Lo que no se puede deshacer

Ninguna importación se puede deshacer. Antes de importar, mira los avisos de **Qué conviene revisar**, porque la columna **Formas no preferentes** puede cambiar de dos maneras
los términos que ya tenías:

- Si una de las formas que escribes es una materia o un lugar que ya existe y está sin situar en el tesauro, se une al término de
  esa fila, que recibe sus descripciones.
- Si un término ya tenía formas no preferentes y añades otra, escribe también las anteriores. La que falte en la celda vuelve a ser
  un término aparte, sin descripciones y sin situar en el tesauro.
