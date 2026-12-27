---
audience: administrator
type: task
tags:
  - Administrar
---

# Cambiar con una hoja descripciones que ya existen

La hoja se rellena y se importa [como cualquier otra](import-spreadsheet.md), pero cada fila tiene que identificar la descripción
que cambia.

## Cómo reconoce una descripción que ya existe

La fila puede identificar la descripción de dos formas:

- Con el **Identificador de la descripción** en nubarchiva, en la columna `idItem`. Es la forma más segura, pero revisa los
  números: si uno no existe, se crea una descripción nueva con él, y la comprobación no lo avisa.
- Con el **Origen de los datos** y el **Identificador en el origen de los datos** con los que se importó, en las columnas `origin`
  e `idOriginal`. El origen puede ir también en la pestaña «Configuración».

Una fila sin ninguno de los dos crea siempre una descripción nueva.

## Elegir qué hace con ella

En **Configuración avanzada**, debajo de **Valores por defecto**, se elige qué pasa **Si la descripción ya existe**:

- **Aplicar cambios**, la opción por defecto, la cambia con los datos de la fila.
- **No importar** la deja como está y se salta la fila.
- **Crear una nueva** crea otra descripción y conserva la que ya había.

![La parte «Valores por defecto» con «Configuración avanzada» desplegada: «Si la descripción ya existe» con «Aplicar cambios», «Conservar identificador descripción» marcado y «Marcar como eliminadas descripciones no importadas» sin marcar.](../../assets/screenshots/es/admin/import-export/update-descriptions/advanced.png){ width="638" }

## Qué cambia y qué se conserva

Solo cambian los campos que tienen columna en la hoja. Los demás se conservan, y también las digitalizaciones si la hoja no tiene
la columna `attachment`.

Una celda vacía borra ese dato de la descripción. Las excepciones son el formulario, el nivel, el archivo, el estado, la
visibilidad y la descripción superior, que se conservan aunque su celda esté vacía.

Cada campo se sustituye entero, con todos sus subcampos, por lo que la hoja tiene que llevar todas las columnas de cada campo que
cambies. Si lleva la fecha desde (`592$a`) y no la fecha hasta (`592$b`), la descripción pierde la fecha hasta.

Los valores por defecto de la pantalla y los de la pestaña «Configuración» no se aplican a las descripciones que ya existen.

## Conservar el identificador

**Conservar identificador descripción**, que está marcada por defecto, afecta a las descripciones nuevas. Si su identificador en
el origen es un número que no tiene ninguna otra descripción, se usa también como **Identificador de la descripción** en
nubarchiva.

## Marcar como eliminadas las que faltan

Con **Marcar como eliminadas descripciones no importadas**, todas las descripciones del mismo origen que no estén en la hoja quedan
marcadas como eliminadas. Úsala solo si la hoja tiene la lista completa de las descripciones de ese origen. No se borran: quedan
igual que [las que se marcan a mano](../../archivist/describe/delete-description.md#eliminar-muchas-descripciones), a la espera
del borrado definitivo.

El origen tiene que estar en la pestaña «Configuración». Si solo está en una columna, no se marca ninguna.

La casilla se guarda al importar y aparece marcada en la siguiente importación, aunque entretanto la hayas desmarcado o hayas
pulsado **Restablecer**, si saliste sin importar. Antes de cada importación, comprueba en **Configuración avanzada** que está como
quieres.
