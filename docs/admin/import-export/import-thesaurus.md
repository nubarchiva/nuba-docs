---
audience: administrator
type: task
tags:
  - Administrar
---

# Importar un tesauro

Con una hoja de cálculo puedes cargar de una vez las materias o los lugares, cada término dentro de su término general. A partir
de entonces, al buscar un término se encuentra también lo descrito con los que tiene dentro.

Se hace en **Administración**, apartado **Importación y exportación**, con **Importación de un tesauro**. Las materias y los
lugares van en hojas distintas, y antes de elegir la hoja hay que indicar en **Tesauro** si es de **Materias** o de **Lugares**.

## Preparar la hoja

Cada término ocupa una fila, y los títulos de las columnas van en la primera fila de la primera pestaña. Las columnas están
explicadas en la misma página, donde también puedes descargar una hoja de ejemplo de cada tipo.

Las formas no preferentes que pongas en la hoja también servirán para buscar: quien escriba una encontrará lo descrito con su
término.

## Revisar los cambios e importar

Al elegir la hoja con **Elegir hoja** todavía no se importa nada. En **Qué va a cambiar** aparece cuántos términos son nuevos y
cuántos cambian, y si despliegas **Cómo quedará el tesauro** los verás en el lugar que van a ocupar. La importación empieza
cuando pulsas **Importar hoja**.

![«Qué va a cambiar», con 12 términos nuevos, y «Cómo quedará el tesauro» desplegado, con las materias de la hoja en árbol. Debajo, el botón «Importar hoja».](../../assets/screenshots/es/admin/import-export/import-thesaurus/preview.png){ width="652.5" }

Basta un error en una fila para que no se pueda importar la hoja. En ese caso aparece la lista de errores, con la forma de
corregir cada uno, y cuando los hayas corregido tienes que volver a elegir la hoja con **Elegir otra hoja**.

![La lista de errores de una hoja, con la fila y el término de cada uno, «Qué ocurre» y «Cómo se corrige».](../../assets/screenshots/es/admin/import-export/import-thesaurus/problems.png){ width="636" }

Al terminar la importación, las descripciones afectadas se vuelven a indexar solas. Hasta que acaba la indexación, puede que las
búsquedas no encuentren lo nuevo.

## Importar la hoja otra vez

Puedes completar la hoja más adelante y volver a importarla. Los términos que ya existen conservan sus descripciones. Lo que
pongas en una celda sustituye a lo que había en el tesauro, pero una celda vacía no borra nada, y los términos que no están en la
hoja se quedan donde estaban.

Como los términos se reconocen por su nombre, para corregir uno hay que cambiarlo en los dos sitios: primero [en la
autoridad](../../archivist/authorities/rename-authority.md) y después en la hoja, en todas las celdas donde aparezca. Si lo
cambias solo en uno, la importación crea otro término.

## Lo que no se puede deshacer

Las importaciones no se pueden deshacer, y las formas no preferentes de la hoja pueden cambiar términos que ya tenías. Cuando va a
ocurrir, aparece antes de importar en **Qué conviene revisar**.

Si pones como forma no preferente una materia o un lugar que hasta ahora iba aparte, se une al término de esa fila, que recibe sus
descripciones.

Si en la celda **Formas no preferentes** pones unas, pero falta alguna de las que el término ya tenía, la que falta vuelve a ser un
término aparte, sin descripciones y fuera del tesauro.
