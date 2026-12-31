---
audience: administrator
type: task
tags:
  - Administrar
---

# Importar descripciones con una hoja de cálculo

Se hace en **Administración**, apartado **Importación y exportación**, con **Importación desde hoja de cálculo**.

## Preparar la hoja

En **Hojas para importar y cómo rellenarlas** están las que se pueden descargar. No cambies la primera fila ni sus
notas, que indican en qué campo se guarda [cada columna](spreadsheet-columns.md).

![La parte «Hoja de cálculo» con «Hojas para importar y cómo rellenarlas (1)» desplegada: la hoja «Descripción de un Expediente» con «Descargar», el enlace «Ver en el catálogo para qué sirve cada una», el aviso de no cambiar la primera fila y, debajo, «Elegir fichero…».](../../assets/screenshots/es/admin/import-export/import-spreadsheet/templates.png){ width="638" }

Si una fila no indica su descripción superior, o la que indica no existe, la descripción se crea por debajo del **Cuadro de
clasificación** que elijas en la pantalla y, si no eliges ninguno, en la raíz del cuadro.

## Elegir los valores por defecto

El **Cuadro de clasificación**, el **Archivo**, el **Nivel de descripción** y la **Plantilla de descripción** que no
estén en la hoja se eligen en **Valores por defecto**, y solo se aplican a las descripciones nuevas. Si la fila no tiene
un valor propio, se usa el de la pestaña «Configuración» de la hoja, y el de la pantalla solo cuando tampoco está ahí.

![Elegido «expedientes.xlsx», el aviso «La pestaña «Configuración» de la hoja fija estos valores, que en las descripciones nuevas prevalecen sobre los elegidos en pantalla:», con el origen de los datos, el archivo, la plantilla de descripción y el nivel de descripción.](../../assets/screenshots/es/admin/import-export/import-spreadsheet/sheet-values.png){ width="652" }

Los **Valores por defecto** y las opciones de **Configuración avanzada** se guardan al importar, y en tu siguiente
importación desde el mismo navegador aparecen ya elegidos. Revísalos siempre, porque algunas de esas opciones [cambian
descripciones que ya existen](update-descriptions.md). La única que no se guarda es **Marcar como eliminadas descripciones
no importadas**. **Restablecer** vuelve a poner los que trae nubarchiva, pero tampoco
se guardan hasta que importas: si sales antes, la próxima vez volverán a aparecer los anteriores.

## Comprobar e importar

**Comprobar hoja** no guarda nada y dice cuántas descripciones creará la hoja y cuántas actualizará. Si esperabas solo
cambios y anuncia descripciones nuevas, revisa [cómo se identifica cada fila](update-descriptions.md#como-reconoce-una-descripcion-que-ya-existe).
Al terminar la importación, el resultado da las mismas cifras con lo que se ha hecho.

Si [encuentra problemas](import-problems.md), corrígelos en la hoja y vuelve a
seleccionarla antes de importar.

La importación continúa aunque salgas de la pantalla. Para ver después el resultado, busca «Importación de descripciones» en
**Tareas de larga duración**, en **Administración**, y pulsa **Ver informe**. Hace falta el rol **Administrador**.

## Importar un fichero CSV

En **Importación desde fichero CSV** se hace igual, pero no hay hojas para descargar ni pestaña «Configuración», y el
botón para revisarlo es **Comprobar fichero**. La primera fila y los datos [se escriben de otra
forma](spreadsheet-columns.md#fichero-csv).
