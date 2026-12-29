---
audience: administrator
type: task
tags:
  - Administrar
---

# Importar un tesauro

Las materias o los lugares que tengas en una hoja de cálculo se pueden cargar de una vez, cada término dentro de su término general.
A partir de entonces, al buscar un término se encuentran también las descripciones de sus términos específicos.

Se hace en **Administración**, apartado **Importación y exportación**, con **Importación de un tesauro**.

## Preparar la hoja

Las materias van en una hoja y los lugares en otra, en `.xls` o `.xlsx`. Cada término ocupa una fila de la primera pestaña, y la
primera fila es la de los títulos de las columnas, que se explican en la misma pantalla en la que se importa. Los nombres de
**Formas no preferentes** sirven también para buscar las descripciones del término.

## Revisar los cambios e importar

Una importación no se puede deshacer, pero al elegir la hoja todavía no se guarda nada: primero se muestra qué va a cambiar y, en
**Cómo quedará el tesauro**, dónde queda cada término.

![«Qué va a cambiar», con 12 términos nuevos, y «Cómo quedará el tesauro» desplegado, con las materias de la hoja en árbol. Debajo, el botón «Importar hoja».](../../assets/screenshots/es/admin/import-export/import-thesaurus/preview.png){ width="652.5" }

Si una forma no preferente u oculta de la hoja es una materia o un lugar que ya existe y está sin situar, la importación la une al
término de esa fila, que recibe sus descripciones. Estas uniones se avisan antes de importar, en **Qué conviene revisar**.

Con un solo error en una fila no se puede importar ninguna. Una vez corregida la hoja, hay que volver a elegirla.

![La lista de errores de una hoja, con la fila y el término de cada uno, «Qué ocurre» y «Cómo se corrige».](../../assets/screenshots/es/admin/import-export/import-thesaurus/problems.png){ width="636" }

Después de importar, las descripciones afectadas se vuelven a indexar solas. Hasta que terminan, puede que las búsquedas no
encuentren lo que ha cambiado.

## Importar la hoja otra vez

Lo que escribes en una celda sustituye a lo que había en el tesauro, salvo las formas no preferentes y las ocultas, que se añaden a
las que ya tenía el término. En cambio, borrar una fila o vaciar una celda no elimina nada. Para eliminar un término, una de sus
formas u otro de sus datos hay que ir a **Tesauros**, en el menú.

Los términos que ya existen se reconocen por su nombre y conservan sus descripciones. Si el nombre solo cambia en las mayúsculas, las
tildes, los espacios o la puntuación del final, el término es el mismo y pasa a escribirse como en la hoja. Con cualquier otra
diferencia se crea un término nuevo.

Por eso, un nombre se cambia primero [en **Tesauros**](../../archivist/thesauri/rename-or-delete-term.md) y después en todas las
celdas de la hoja en las que aparezca. Si la hoja conserva el nombre anterior, al importarla se crea otro término con él o, si lo
guardaste como una de las formas del término, esa fila da un error.
