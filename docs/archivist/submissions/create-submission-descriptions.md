---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Crear las descripciones de un ingreso

Con la hoja de cálculo que relaciona los documentos de un ingreso, la aplicación crea una descripción por cada fila
de la hoja. Así no describes a mano lo que la oficina ya ha relacionado.

La hoja es como la de cualquier importación de descripciones, en `.xls` o `.xlsx`: una fila por descripción y una
columna por dato ([Columnas de la hoja de importación](../../admin/import-export/spreadsheet-columns.md)). En el
ingreso no hay **Valores por defecto**. Por eso, la pestaña «Configuración» de la hoja lleva el formulario, el nivel
de descripción y el archivo de las descripciones
([La pestaña «Configuración»](../../admin/import-export/spreadsheet-columns.md#la-pestana-configuracion)).

Los tres se escriben por su identificador, que te da quien administra nubarchiva.

Si la hoja tiene la columna del identificador en el origen (`idOriginal`), cada fila con datos necesita uno distinto. Una
fila que solo tiene ese identificador cuenta como vacía. Al copiar una fila, escribe uno nuevo en la copia.

1. Registra el ingreso o ábrelo desde su fila con **Editar** ([Registrar un ingreso](register-submission.md)).
2. En **Relación de documentos**, junto a «Adjuntar hoja de cálculo con el inventario de documentos remitidos», elige
   la hoja. Aparece el botón **Crear descripciones ...**.
3. Pulsa **Crear descripciones ...**. Se abre la ventana **Crear descripciones de archivo**.
4. Pulsa **Crear descripciones**. El ingreso se guarda y se abre la página de la importación.
5. Espera al **Resultado de la importación**. Si todo ha ido bien, dice, por ejemplo, «La importación ha terminado
   sin incidencias: 2 filas procesadas.».
6. Pulsa **volver** para regresar al ingreso.

Las descripciones quedan en el archivo que dice la hoja, y la búsqueda las encuentra por su título.

Si el resultado trae problemas, cada uno dice su fila, su columna y qué hacer
([Resolver los problemas de una importación](../../admin/import-export/import-problems.md)). Antes de adjuntar la
hoja, puedes comprobarla con **Comprobar hoja**, que no guarda nada. Está en **Administración**, apartado
**Importación y exportación**, **Importación desde hoja de cálculo**. Esa comprobación no avisa del identificador en el
origen que falta o se repite: lo dice el resultado de la importación del ingreso, que se detiene en esa fila.

## Ver las descripciones del ingreso

Con las descripciones creadas, el ingreso dice cuántas tiene en **Relación de documentos**, por ejemplo «Este ingreso
tiene 2 descripciones asociadas.». Pulsa el número, **2 descripciones asociadas**, para verlas en los resultados de la
búsqueda.

Un ingreso con descripciones no se puede eliminar. Si pulsas **Eliminar** en su fila, el **Libro de ingresos** avisa
«No se puede eliminar el ingreso porque contiene descripciones asociadas.».
