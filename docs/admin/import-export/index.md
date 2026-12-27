---
audience: administrator
type: area
tags:
  - Administrar
---

# Importación y exportación

Con una hoja de cálculo se crean muchas descripciones de una vez. Cada fila es una descripción y cada columna, uno de sus
datos, que se guarda en el campo que indica la nota de su primera celda. Para no tener que escribir esas notas, un administrador
puede [preparar hojas plantilla](prepare-template.md), y quien importa las descarga y las rellena. En una hoja hecha a
mano hay que poner [la definición de cada columna](spreadsheet-columns.md).

La misma hoja puede [cambiar descripciones que ya existen](update-descriptions.md) si sus filas llevan un identificador con el que
reconocerlas. Las filas sin identificador crean siempre una descripción nueva.

Una importación no se puede deshacer desde la aplicación. Por eso, sobre todo si vas a cambiar descripciones que ya existen,
comprueba la hoja antes de [importarla](import-spreadsheet.md). La comprobación la revisa entera sin guardar nada, y de cada
problema indica la fila, la columna y [cómo corregirlo](import-problems.md).

Las hojas tienen que estar en `.xls` o `.xlsx`. También se pueden importar ficheros CSV, que se escriben [con algunas
diferencias](spreadsheet-columns.md#fichero-csv) y para los que no hay plantillas.

La exportación genera una hoja con todas las descripciones o [con las que encuentra una búsqueda](export-descriptions.md).

## Tareas

Están en **Administración**, apartado **Importación y exportación**. Por defecto, puedes importar y descargar las plantillas con
el rol **Archivero** o **Administrador**. Preparar plantillas, exportar descripciones y consultar las importaciones en **Tareas
de larga duración** solo se puede con el rol **Administrador**.

- [Preparar la hoja plantilla de un formulario](prepare-template.md)
- [Importar descripciones con una hoja de cálculo](import-spreadsheet.md)
- [Cambiar con una hoja descripciones que ya existen](update-descriptions.md)
- [Resolver los problemas de una importación](import-problems.md)
- [Exportar descripciones a una hoja de cálculo](export-descriptions.md)

## Consulta

- [Columnas de la hoja de importación](spreadsheet-columns.md)

## Lo que se puede personalizar

nubarchiva se puede configurar para cambiar qué roles importan y exportan, y para importar también desde un fichero XML.
