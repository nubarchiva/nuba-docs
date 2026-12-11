---
audience: administrator
type: reference
tags:
  - Administrar
---

# Columnas de la hoja de importación

En la primera fila de la hoja, cada celda lleva el título de la columna y una nota con su definición. El título es
libre. La definición dice en qué campo se guarda la columna.

## Campos de la descripción

La definición de una columna es la etiqueta MARC de su campo y el subcampo, como `245$a` para el título o `600$a` para
las personas.

Un campo con varios subcampos puede ocupar columnas seguidas. La nota de la primera los enumera, como `592$a,$b` para
las fechas desde y hasta, y las siguientes van sin nota.

Una columna cuya definición no corresponde a ningún campo no se importa, y la comprobación lo avisa.

## Datos que no son campos

| Definición | Dato |
|---|---|
| `idItem` | **Identificador de la descripción** en nubarchiva. Solo para cambiar descripciones que ya existen. |
| `origin` | **Origen de los datos**: un nombre que agrupa las descripciones que vienen de la misma fuente. |
| `idOriginal` | **Identificador en el origen de los datos**. Con el origen, reconoce la descripción al importar otra vez. |
| `idParent` | **Descripción superior en el origen de los datos**, por su identificador en el origen. |
| `originParent` | **Origen de los datos de la descripción superior**, si no es el de la propia fila. |
| `idParentNative` | **Descripción superior**, por su identificador en nubarchiva. |
| `shortDescriptionLevel` | **Nivel de descripción (abreviatura)**: `GF` Grupo de Fondos, `FO` Fondo, `SC` Sección, `SR` Serie, `CA` Caja, `EX` Expediente, `DO` Documento. |
| `idForm` | **Formulario de edición**, por su identificador. |
| `idArchive` | **Archivo**, por su identificador. |
| `state` | **Estado**: `D` Remitida, `P` Descrita, `B` Prestada, `E` Expurgada, `N` No devuelta, `T` Transferida, `R` Eliminada. |
| `visibility` | **Visibilidad**: `F` Acceso Libre, `R` Archivo, `P` Privado. |
| `attachment` | **Digitalización asociada**: la ruta de un fichero que ya está en el almacén de digitalizaciones. |

Sube antes al almacén las digitalizaciones de la hoja. La comprobación avisa de las que faltan.

## La pestaña «Configuración»

Una segunda pestaña, llamada «Configuración», da valores comunes a toda la hoja: una fila por valor, con la definición
en la primera columna y el valor en la segunda. Por ejemplo, `idArchive` con el identificador del archivo, o `origin`
con el origen de los datos.

En las descripciones nuevas, estos valores mandan sobre los **Valores por defecto** de la pantalla, y la columna de la
fila manda sobre los dos.

Si la hoja no da un origen, la importación usa uno distinto cada vez, y esas descripciones no se reconocen en otra
importación.

## Varios valores en una celda

Separa con `#` los valores de un campo que se repite: `Nota A#Nota B` crea dos notas.

Separa con `|` los valores repetidos de un subcampo. Si un valor lleva uno de estos signos, escribe antes `\`.

Las rutas de la columna `attachment` se separan, en cambio, con punto y coma: `exp/hoja-1.png;exp/hoja-2.png`.

La pestaña «Configuración» puede cambiar los dos signos.

## Fichero CSV

El fichero CSV sigue las mismas definiciones, con estas diferencias:

- La primera fila lleva las definiciones, no títulos ni notas. Una definición de varias columnas, como `592$a,$b`,
  ocupa una sola celda de la cabecera.
- Las columnas se separan con punto y coma, y un valor con punto y coma va entre comillas dobles.
- El fichero se guarda con la codificación de Windows para Europa occidental (Windows-1252), no en UTF-8.
- No hay pestaña «Configuración». Los valores comunes se eligen en **Valores por defecto**.
