---
audience: administrator
type: task
tags:
  - Administrar
---

# Preparar la hoja para importar con una plantilla

La hoja queda en el catálogo de hojas, y quien importa la descarga desde la pantalla de importación para
rellenarla. En la nota de cada celda de su primera fila va el campo en el que se guarda esa columna
([Columnas de la hoja de importación](spreadsheet-columns.md)).

1. En **Administración**, apartado **Importación y exportación**, pulsa **Hojas de cálculo para importar**.
2. Pulsa **Añadir hoja**.
3. En **Fichero**, elige **Subir un fichero** para una hoja preparada en tu programa de hojas de cálculo ([más
   abajo](#subir-una-hoja-preparada)), o **Generarlo desde una plantilla de descripción** para que la escriba la
   aplicación ([más abajo](#generar-la-hoja-desde-una-plantilla)).
4. Marca **Importable** si la hoja, una vez rellena, se carga en **Importación desde hoja de cálculo**. Solo las
   importables salen en esa pantalla.
5. Pulsa **Guardar hoja**.

La hoja aparece en el catálogo con su nombre, que es el enlace para descargarla. La **Descripción** sale debajo, y
quien importa llega a ella desde la pantalla de importación. Cuenta en ella qué descripciones se cargan con la hoja.

![La hoja «Descripción de un Expediente» en el catálogo, bajo «Añadir hoja», con su tipo y tamaño, «Sin descripción.», la marca «Importable» y las acciones «Editar», «Ocultar» y «Eliminar».](../../assets/screenshots/es/admin/import-export/prepare-template/catalog.png){ width="638" }

Solo el rol **Administrador** añade y cambia hojas. Quien importa ve el catálogo y descarga sus hojas.

## Subir una hoja preparada

El catálogo admite `.xls`, `.xlsx` y `.ods`, pero la importación solo lee `.xls` y `.xlsx`. Cada columna necesita su
nota con la definición del campo, y la pestaña «Configuración» es opcional
([Columnas de la hoja de importación](spreadsheet-columns.md)).

## Generar la hoja desde una plantilla

Con **Generarlo desde una plantilla de descripción**, elige la **Plantilla de descripción**. La ventana propone el
nombre de la plantilla y una descripción que dice desde qué plantilla y en qué fecha se genera. Puedes cambiar los
dos.

La hoja tiene una columna por cada dato que se puede modificar con la plantilla, con su nombre como cabecera. Su
pestaña «Configuración» lleva ya escritos los valores que asigna la plantilla, y cada descripción nueva
los recibe si deja vacía su columna.

Si la plantilla tiene un campo que la hoja de cálculo no admite, la ventana lo nombra con su motivo y no guarda la
hoja. Les pasa a las plantillas que trae nubarchiva, por su campo **Tipo de documento**. Para esas plantillas, sube
una hoja preparada a mano.

La hoja no sigue sola los cambios de la plantilla. Si la plantilla cambia, genera otra vez la hoja.
