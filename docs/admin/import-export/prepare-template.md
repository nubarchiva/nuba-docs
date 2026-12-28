---
audience: administrator
type: task
tags:
  - Administrar
---

# Preparar la hoja para importar con una plantilla

La hoja se puede generar desde una plantilla de descripción o subir ya preparada. En los dos casos se añade en **Hojas de
cálculo para importar**, con **Añadir hoja**.

Si la hoja, una vez rellena, se va a cargar en **Importación desde hoja de cálculo**, marca **Importable**, porque en esa
pantalla solo aparecen las que tienen esa marca. Lo que escribas en **Descripción** lo verá en el catálogo de hojas quien
vaya a importar.

![La pantalla «Hojas de cálculo para importar», con «Añadir hoja» a la derecha del título y, debajo, la hoja «Descripción de un Expediente», con su tipo y tamaño, «Sin descripción.», la marca «Importable» y las acciones «Editar», «Ocultar» y «Eliminar».](../../assets/screenshots/es/admin/import-export/prepare-template/catalog.png){ width="652" }

## Generar la hoja desde una plantilla

Con **Generarlo desde una plantilla de descripción**, la hoja tiene una columna por cada dato que se puede modificar con
la plantilla que elijas. Los valores que asigna la plantilla quedan escritos en la [pestaña
«Configuración»](spreadsheet-columns.md#la-pestana-configuracion) de la hoja, y se aplican a las descripciones nuevas
cuando su celda está vacía.

Si la plantilla tiene algún campo que la hoja de cálculo no admite, no se puede generar. Ocurre con las que trae
nubarchiva, por su campo **Tipo de documento**, así que para ellas hay que subir una hoja preparada a mano.

La hoja no se actualiza cuando cambia la plantilla: hay que volver a generarla.

## Subir una hoja preparada

Con **Subir un fichero** se pueden añadir al catálogo hojas `.xls`, `.xlsx` y `.ods`, pero las `.ods` no se pueden
importar. En la primera fila, la celda de cada columna tiene que llevar una nota, de las que se añaden en el programa de
hojas de cálculo, con [la definición de su campo](spreadsheet-columns.md). La pestaña «Configuración» es opcional.
