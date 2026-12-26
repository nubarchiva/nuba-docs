---
audience: administrator
type: task
tags:
  - Administrar
---

# Importar descripciones con una hoja de cálculo

Cada fila de la hoja se guarda como una descripción en el cuadro de clasificación.

1. En **Administración**, apartado **Importación y exportación**, pulsa **Importación desde hoja de cálculo**.
2. Despliega **Hojas para importar y cómo rellenarlas** y pulsa **Descargar** en la hoja que corresponde a las
   descripciones que vas a cargar.

    ![La parte «Hoja de cálculo» con «Hojas para importar y cómo rellenarlas (1)» desplegada: la hoja «Descripción de un Expediente» con «Descargar», el enlace «Ver en el catálogo para qué sirve cada una», el aviso de no cambiar la primera fila y, debajo, «Elegir fichero…».](../../assets/screenshots/es/admin/import-export/import-spreadsheet/templates.png){ width="638" }

3. Rellena una fila por descripción. No cambies la primera fila ni sus notas, que indican en qué campo se guarda cada
   columna ([Columnas de la hoja de importación](spreadsheet-columns.md)).
4. Pulsa **Elegir fichero…** y elige la hoja rellena. La pantalla la lee en ese momento. Si su pestaña «Configuración»
   fija valores, los enumera en un aviso.

    ![Elegido «expedientes.xlsx», el aviso «La pestaña «Configuración» de la hoja fija estos valores, que en las descripciones nuevas prevalecen sobre los elegidos en pantalla:», con el origen de los datos, el archivo, la plantilla de descripción y el nivel de descripción.](../../assets/screenshots/es/admin/import-export/import-spreadsheet/sheet-values.png){ width="652" }

5. En **Valores por defecto**, elige lo que la hoja no dice: **Cuadro de clasificación**, **Archivo**,
   **Nivel de descripción** y **Plantilla de descripción**. Solo se aplican a las descripciones nuevas, y solo cuando ni
   su fila ni la pestaña «Configuración» dan ese valor.
6. Pulsa **Comprobar hoja**. La pantalla revisa la hoja entera sin guardar nada y resume cuántas filas están bien,
   cuántas tienen problemas y cuántas autoridades se crearían. Si hay problemas, corrígelos antes
   ([Resolver los problemas de una importación](import-problems.md)).
7. Pulsa **Importar**.

La aplicación pasa a la pantalla de seguimiento, que al acabar muestra el **Resultado de la importación**.

![«Resultado de la importación» con «La importación ha terminado sin incidencias: 4 filas procesadas.».](../../assets/screenshots/es/admin/import-export/import-spreadsheet/result.png){ width="668" }

## Dónde quedan las descripciones

Cada descripción cuelga de la descripción superior que indica su fila. Para las filas que no la indican, elige en
**Valores por defecto** el **Cuadro de clasificación** del que van a colgar. Si la fila cita una superior que no
existe, la descripción se crea bajo ese **Cuadro de clasificación**, o en la raíz del cuadro si no elegiste ninguno.

## Si sales de la pantalla

La importación sigue aunque salgas. Para ver luego su resultado, abre **Tareas de larga duración** en **Administración**.
La importación aparece como «Importación de descripciones», y **Ver informe** muestra el mismo resultado. Esta pantalla
solo la tiene el rol **Administrador**.

## Las opciones que recuerda la pantalla

La pantalla guarda al importar los **Valores por defecto** y las opciones de **Configuración avanzada**, y los trae
en tu siguiente importación desde el mismo navegador. En otro navegador o en otro equipo empiezas con los de por
defecto. **Restablecer** los devuelve a los de por defecto en la pantalla, pero no los guarda hasta
que importas. Antes de cada importación, revisa que siguen siendo los que quieres
([Cambiar con una hoja descripciones que ya existen](update-descriptions.md)).

## Importar un fichero CSV

En **Importación desde fichero CSV** los pasos son los mismos, salvo el 2, porque no hay plantillas, y el 4, porque el
fichero no tiene pestaña «Configuración». La comprobación se hace con **Comprobar fichero**
([Fichero CSV](spreadsheet-columns.md#fichero-csv)).
