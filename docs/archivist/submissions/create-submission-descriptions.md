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

1. Registra el ingreso o ábrelo desde su fila con **Editar** ([Registrar un ingreso](register-submission.md)).
2. En **Relación de documentos**, junto a «Adjuntar hoja de cálculo con el inventario de documentos remitidos», elige
   la hoja. Aparece el botón **Crear descripciones ...**.
3. Pulsa **Crear descripciones ...**. Se abre la ventana **Crear descripciones de archivo**.
4. Pulsa **Crear descripciones**. El ingreso se guarda y se abre la página de la importación.
5. Espera al **Resultado de la importación**. Si todo ha ido bien, dice, por ejemplo, «La importación ha terminado
   sin incidencias: 2 filas procesadas.».
6. Pulsa **volver** para regresar al ingreso.

Las descripciones quedan en el archivo que dice la hoja, y la búsqueda las encuentra por su título. La hoja queda
adjunta al ingreso: su nombre, en **Relación de documentos**, es el enlace para descargarla.

Si el resultado trae problemas, cada uno dice su fila, su columna y qué hacer
([Resolver los problemas de una importación](../../admin/import-export/import-problems.md)). Antes de adjuntar la
hoja, puedes comprobarla en la pantalla de importación con **Comprobar hoja**, que no guarda nada.
