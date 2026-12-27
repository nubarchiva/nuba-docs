---
audience: administrator
type: task
tags:
  - Administrar
---

# Preparar la hoja plantilla de un formulario

La plantilla se añade en **Hojas de cálculo plantilla**, con **Añadir hoja**. Puede generarla la aplicación a partir de un
formulario, o puedes subir una que hayas preparado tú.

Marca **Importable** si la hoja, una vez rellena, se va a cargar en **Importación desde hoja de cálculo**, porque en esa pantalla
solo aparecen las que tienen esa marca. Explica en **Descripción** qué descripciones se cargan con ella: quien importa
puede consultarlo en el catálogo de hojas.

![La hoja «Descripción de un Expediente» en el catálogo, bajo «Añadir hoja», con su tipo y tamaño, «Sin descripción.», la marca «Importable» y las acciones «Editar», «Ocultar» y «Eliminar».](../../assets/screenshots/es/admin/import-export/prepare-template/catalog.png){ width="638" }

## Generar la hoja desde un formulario

Con **Generarlo desde un formulario**, la hoja tiene una columna por cada dato que se puede modificar en el formulario que
elijas. Los valores que el formulario asigna quedan escritos en su [pestaña
«Configuración»](spreadsheet-columns.md#la-pestana-configuracion), y los reciben las descripciones nuevas que dejen vacía la
columna correspondiente.

Si el formulario tiene algún campo que la hoja de cálculo no admite, no se puede generar, y la ventana indica qué campo es y
por qué. Ocurre con los formularios que trae nubarchiva, por su campo **Tipo de documento**, así que para ellos hay que subir
una hoja preparada a mano.

La hoja no se actualiza cuando cambia el formulario: hay que volver a generarla.

## Subir una hoja preparada

Con **Subir un fichero**, el catálogo admite hojas `.xls`, `.xlsx` y `.ods`, pero las `.ods` no se pueden importar. En la primera
fila, cada columna tiene que llevar una nota con [la definición de su campo](spreadsheet-columns.md). La pestaña «Configuración»
es opcional.
