---
audience: administrator
type: task
tags:
  - Administrar
---

# Preparar la hoja plantilla de un formulario

La hoja plantilla queda en el catálogo de hojas, y quien importa la descarga desde la pantalla de importación para
rellenarla. En la nota de cada celda de su primera fila va el campo en el que se guarda esa columna
([Columnas de la hoja de importación](spreadsheet-columns.md)).

1. En **Administración**, apartado **Importación y exportación**, pulsa **Hojas de cálculo plantilla**.
2. Pulsa **Añadir hoja**.
3. En **Fichero**, elige **Subir un fichero** para una hoja preparada en tu programa de hojas de cálculo
   ([más abajo](#subir-una-hoja-preparada)), o **Generarlo desde un formulario** para que la escriba la aplicación
   ([más abajo](#generar-la-hoja-desde-un-formulario)).
4. Marca **Importable** si la hoja, una vez rellena, se carga en **Importación desde hoja de cálculo**. Solo las
   importables salen en esa pantalla.
5. Pulsa **Guardar hoja**.

La hoja aparece en el catálogo con su nombre, que es el enlace para descargarla. La **Descripción** sale debajo, y
quien importa llega a ella desde la pantalla de importación. Cuenta en ella qué descripciones se cargan con la hoja.

![La pantalla «Hojas de cálculo plantilla», con «Añadir hoja» a la derecha del título y, debajo, la hoja «Descripción de un Expediente», con su tipo y tamaño, «Sin descripción.», la marca «Importable» y las acciones «Editar», «Ocultar» y «Eliminar».](../../assets/screenshots/es/admin/import-export/prepare-template/catalog.png){ width="652" }

Solo el rol **Administrador** añade y cambia hojas. Quien importa ve el catálogo y descarga sus hojas.

## Subir una hoja preparada

El catálogo admite `.xls`, `.xlsx` y `.ods`, pero la importación solo lee `.xls` y `.xlsx`. Cada columna necesita su
nota con la definición del campo, y la pestaña «Configuración» es opcional
([Columnas de la hoja de importación](spreadsheet-columns.md)).

## Generar la hoja desde un formulario

Con **Generarlo desde un formulario**, elige el **Formulario**. La ventana propone el nombre del formulario y una
descripción que dice desde qué formulario y en qué fecha se genera. Puedes cambiar los dos.

La hoja tiene una columna por cada dato que se puede modificar en el formulario, con su nombre como cabecera. Su
pestaña «Configuración» lleva ya escritos los valores que asigna el formulario, y cada descripción nueva
los recibe si deja vacía su columna.

Si el formulario tiene un campo que la hoja de cálculo no admite, la ventana lo nombra con su motivo y no guarda la
hoja. Les pasa a los formularios que trae nubarchiva, por su campo **Tipo de documento**. Para esos formularios, sube
una hoja preparada a mano.

La hoja no sigue sola los cambios del formulario. Si el formulario cambia, genera otra vez la hoja.
