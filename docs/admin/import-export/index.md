---
audience: administrator
type: area
tags:
  - Administrar
---

# Importación y exportación

Las descripciones se importan con una hoja de cálculo que tiene una fila por descripción. La primera celda de cada
columna lleva una nota, añadida a la celda con el programa de hojas de cálculo, que indica en qué campo se guarda el
dato. Un administrador puede [preparar hojas para importar](prepare-template.md) que ya tienen esas notas, y quien
importa solo tiene que descargarlas y rellenarlas. En una hoja hecha a mano, cada nota se escribe con [la definición de
su columna](spreadsheet-columns.md).

Una hoja también puede [cambiar descripciones que ya existen](update-descriptions.md), si cada fila lleva el
identificador de su descripción. Las filas sin identificador crean siempre una descripción nueva.

Una importación no se puede deshacer desde la aplicación. Por eso, antes de [importar la hoja](import-spreadsheet.md) se
puede comprobar entera sin guardar nada, y de cada problema se indica la fila, la columna y [cómo
corregirlo](import-problems.md).

Las hojas tienen que estar en `.xls` o `.xlsx`. También se pueden importar ficheros CSV, que se escriben [con algunas
diferencias](spreadsheet-columns.md#fichero-csv) y para los que no hay hojas preparadas.

Al exportar se genera una hoja con todas las descripciones o [con las que encuentra una
búsqueda](export-descriptions.md).

Las materias y los lugares, cada uno dentro del que lo contiene, se cargan con [una hoja aparte](import-thesaurus.md).

## Tareas

Están en **Administración**, apartado **Importación y exportación**. Por defecto, puedes descargar las hojas e
importarlas con el rol **Archivero** o **Administrador**. Prepararlas, exportar descripciones y consultar las
importaciones en **Tareas de larga duración** solo se puede con el rol **Administrador**.

- [Preparar la hoja para importar con una plantilla](prepare-template.md)
- [Importar descripciones con una hoja de cálculo](import-spreadsheet.md)
- [Cambiar con una hoja descripciones que ya existen](update-descriptions.md)
- [Resolver los problemas de una importación](import-problems.md)
- [Exportar descripciones a una hoja de cálculo](export-descriptions.md)
- [Importar un tesauro](import-thesaurus.md)

## Consulta

- [Columnas de la hoja de importación](spreadsheet-columns.md)

## Lo que se puede personalizar

nubarchiva se puede configurar para cambiar qué roles importan y exportan, y para importar también desde un fichero XML.
