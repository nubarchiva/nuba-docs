---
audience: administrator
type: task
tags:
  - Administrar
---

# Importar un tesauro

Las materias o los lugares que tengas en una hoja de cálculo se pueden cargar de una vez, cada término dentro de su término
general. A partir de entonces, al buscar un término se encuentran también las descripciones de sus términos específicos.

Se hace en **Administración**, apartado **Importación y exportación**, con **Importación de un tesauro**.

## Preparar la hoja

Las materias van en un fichero y los lugares en otro, en `.xls` o `.xlsx`. Solo se lee la primera pestaña, con los títulos de las
columnas en la primera fila y un término en cada una de las demás. La pantalla en la que se importa explica las columnas y tiene
una hoja de ejemplo para descargar.

## Revisar los cambios e importar

Una importación no se puede deshacer, pero al elegir la hoja todavía no se guarda nada: primero se muestra qué va a cambiar y, en
**Cómo quedará el tesauro**, dónde queda cada término.

![«Qué va a cambiar», con 12 términos nuevos, y «Cómo quedará el tesauro» desplegado, con las materias de la hoja en árbol. Debajo, el botón «Importar hoja».](../../assets/screenshots/es/admin/import-export/import-thesaurus/preview.png){ width="652.5" }

Mira los avisos de **Qué conviene revisar** antes de importar, porque ahí salen los términos que van a dejar de existir. Si la
hoja pone como otra forma de un término una materia o un lugar que estaba [sin situar](../../archivist/thesauri/place-terms.md),
los dos se unen, y el término de la hoja recibe las descripciones del otro.

Con un solo error en una fila no se puede importar ninguna.

![La lista de errores de una hoja, con la fila y el término de cada uno, «Qué ocurre» y «Cómo se corrige».](../../assets/screenshots/es/admin/import-export/import-thesaurus/problems.png){ width="636" }

Después de importar, las descripciones afectadas se vuelven a indexar solas. Hasta que acabe la indexación, puede que las
búsquedas no encuentren lo que ha cambiado.

## Importar la hoja otra vez

Lo que escribes en una celda sustituye a lo que había en el tesauro, salvo las formas no preferentes y las ocultas, que se añaden
a las que ya tenía el término. En cambio, borrar una fila o vaciar una celda no elimina nada. Lo que sobra se elimina en
**Tesauros**, en el menú.

Los términos que ya existen se reconocen por su nombre y conservan sus descripciones. Si el nombre solo cambia en las mayúsculas,
las tildes, los espacios o la puntuación del final, el término es el mismo y pasa a escribirse como en la hoja. Con cualquier otra
diferencia se crea un término nuevo.

Por eso, un nombre se cambia primero [en **Tesauros**](../../archivist/thesauri/rename-or-delete-term.md) y después en todas las
celdas de la hoja en las que aparezca. Con el nombre anterior en la hoja, la importación crea otro término o, si ese nombre se
guardó como una forma del término, da un error en la fila.
