---
audience: administrator
type: task
tags:
  - Administrar
---

# Cambiar con una hoja descripciones que ya existen

Una hoja puede cambiar descripciones que ya están en el cuadro, en lugar de crear otras. Se importa como cualquier
hoja ([Importar descripciones con una hoja de cálculo](import-spreadsheet.md)). Lo que cambia es cómo reconoce cada
fila su descripción y qué hace con ella.

## Cómo reconoce una descripción que ya existe

La fila tiene que identificar la descripción de una de estas dos formas:

- Con el **Identificador de la descripción** en nubarchiva, en la columna `idItem`. Es la forma segura, pero revisa
  los números: con uno que no existe, la importación crea una descripción nueva con él, y la comprobación no lo avisa.
- Con el **Origen de los datos** y el **Identificador en el origen de los datos** con que se importó, en las columnas
  `origin` e `idOriginal`. El origen puede ir también en la pestaña «Configuración».

Una fila sin ninguno de los dos crea siempre una descripción nueva.

## Elegir qué hace con ella

1. Despliega **Configuración avanzada**, debajo de **Valores por defecto**.

    ![La parte «Valores por defecto» con «Configuración avanzada» desplegada: «Si la descripción ya existe» con «Aplicar cambios», «Conservar identificador descripción» marcado y «Marcar como eliminadas descripciones no importadas» sin marcar.](../../assets/screenshots/es/admin/import-export/update-descriptions/advanced.png){ width="638" }

2. En **Si la descripción ya existe**, elige:
    - **Aplicar cambios**, la opción de por defecto, para cambiar la descripción con los datos de la fila.
    - **No importar**, para dejarla como está y saltar la fila.
    - **Crear una nueva**, para crear otra descripción además de la que ya había.
3. Pulsa **Comprobar hoja** y, si todo está bien, **Importar**.

## Qué cambia y qué se conserva

Con la columna `idItem`, la fila cambia solo los campos que tienen columna en la hoja. Los demás se conservan. Cada
campo se sustituye entero, con todos sus subcampos: si la hoja trae la fecha desde (`592$a`) y no la fecha hasta
(`592$b`), la descripción pierde la fecha hasta. Incluye todas las columnas de cada campo que cambias.

Con el origen y su identificador, en cambio, la descripción queda como dice la fila. Los campos sin columna en la
hoja se borran, y también sus digitalizaciones si la hoja no trae la columna `attachment`. La comprobación no lo
avisa. Si solo quieres cambiar algunos campos, usa la columna `idItem`.

En los dos casos, una celda vacía borra ese dato de la descripción. Se conservan, aunque su celda esté vacía, el
formulario, el nivel, el archivo, el estado, la visibilidad y la descripción superior.

Los valores por defecto de la pantalla y de la pestaña «Configuración» solo cuentan para las descripciones nuevas.

## Conservar el identificador

**Conservar identificador descripción** viene marcada. Con ella, una descripción nueva cuyo identificador en el origen
es un número que no usa ninguna otra descripción recibe ese mismo número como **Identificador de la descripción** en
nubarchiva.

## Marcar como eliminadas las que faltan

Si la hoja es la lista completa de las descripciones de un origen, marca
**Marcar como eliminadas descripciones no importadas**. Las descripciones de ese origen que no están en la hoja quedan
marcadas como eliminadas. No desaparecen del cuadro. En los resultados de búsqueda llevan la marca «Borrada», y su
ficha, la fecha de la eliminación.

El origen tiene que estar en la pestaña «Configuración». Si solo va en una columna, la casilla no marca nada.

La pantalla guarda esta casilla al importar y la trae marcada en la siguiente importación, aunque luego la desmarques
o pulses **Restablecer** sin importar. Antes de cada importación, mira en **Configuración avanzada** que está como
quieres.
