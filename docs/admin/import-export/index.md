---
audience: administrator
type: area
tags:
  - Administrar
---

# Importación y exportación

Con una hoja de cálculo o un fichero CSV creas muchas descripciones de una vez, o cambias las que ya existen. Cada
fila es una descripción, y cada columna, uno de sus datos. La exportación hace lo contrario: deja descripciones en una
hoja. También cargas con una hoja las materias y los lugares del archivo, ordenados en un tesauro.

## Tareas

- [Preparar la hoja plantilla de un formulario](prepare-template.md)
- [Importar descripciones con una hoja de cálculo](import-spreadsheet.md)
- [Cambiar con una hoja descripciones que ya existen](update-descriptions.md)
- [Resolver los problemas de una importación](import-problems.md)
- [Exportar descripciones a una hoja de cálculo](export-descriptions.md)
- [Importar un tesauro](import-thesaurus.md)

## Consulta

- [Columnas de la hoja de importación](spreadsheet-columns.md)

## Antes de empezar

Las pantallas están en **Administración**, apartado **Importación y exportación**.

**Importación desde hoja de cálculo** lee hojas `.xls` y `.xlsx`. Ofrece las hojas plantilla para descargarlas, lee
la hoja en cuanto la eliges y la comprueba entera antes de importarla.

**Importación desde fichero CSV** lee un fichero de texto con las columnas separadas por punto y coma. Tiene los mismos
valores por defecto y comprueba el fichero con **Comprobar fichero**. No ofrece hojas plantilla ni lee una pestaña
«Configuración» ([Fichero CSV](spreadsheet-columns.md#fichero-csv)).

**Hojas de cálculo plantilla** es el catálogo de las hojas que se descargan para rellenarlas.

**Exportación de descripciones** deja en una hoja todas las descripciones, o las que encuentra una búsqueda si se
abre desde sus resultados.

**Importación de un tesauro** carga las materias o los lugares, cada uno dentro del que lo contiene.

De serie, importan los usuarios con el rol **Archivero** o **Administrador**. Solo el rol **Administrador** añade
hojas al catálogo, ve el resultado de cada importación en **Tareas de larga duración** y exporta descripciones.

Una importación no se puede deshacer desde la aplicación. Comprueba antes la hoja, sobre todo si cambia descripciones
que ya existen.

## Lo que se puede personalizar

nubarchiva se puede configurar para:

- Dar las pantallas de importación y exportación a otros roles, o quitárselas a estos.
- Ofrecer la importación desde un fichero XML.
