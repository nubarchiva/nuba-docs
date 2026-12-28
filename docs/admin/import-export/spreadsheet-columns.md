---
audience: administrator
type: reference
tags:
  - Administrar
---

# Columnas de la hoja de importación

En la primera fila, cada celda lleva un título libre y una nota con la definición de la columna, que indica dónde se guarda
el dato.

## Campos de la descripción

La definición es la etiqueta MARC y el subcampo, como `245$a` para el título o `600$a` para las personas.

Los subcampos de un campo pueden ocupar columnas seguidas. La nota de la primera los enumera, como `592$a,$b` para las fechas
desde y hasta, y las demás van sin ella.

Si una definición está mal escrita, la columna no se importa y la comprobación lo avisa. En cambio, no avisa de una etiqueta
que no existe, como `999$z`.

## Datos que no son campos

| Definición | Dato |
|---|---|
| `idItem` | **Identificador de la descripción** en nubarchiva. Para [cambiar descripciones que ya existen](update-descriptions.md). |
| `origin` | **Origen de los datos**: un nombre que agrupa las descripciones que vienen de la misma fuente. |
| `idOriginal` | **Identificador en el origen de los datos**. Con el origen, sirve para reconocer la descripción al importar otra vez. |
| `idParent` | **Descripción superior en el origen de los datos**, por su identificador en el origen. |
| `originParent` | **Origen de los datos de la descripción superior**, si no es el de la propia fila. |
| `idParentNative` | **Descripción superior**, por su identificador en nubarchiva. |
| `shortDescriptionLevel` | **Nivel de descripción (abreviatura)**: `GF` Grupo de Fondos, `FO` Fondo, `SC` Sección, `SR` Serie, `CA` Caja, `EX` Expediente, `DO` Documento. |
| `idForm` | **Plantilla de descripción**, por su identificador. |
| `idArchive` | **Archivo**, por su identificador. |
| `state` | **Estado**: `D` Remitida, `P` Descrita, `B` Prestada, `E` Expurgada, `N` No devuelta, `T` Transferida, `R` Eliminada. |
| `visibility` | **Visibilidad**: `F` Acceso Libre, `R` Archivo, `P` Privado. |
| `attachment` | **Digitalización asociada**: la ruta de un fichero que ya está en el almacén de digitalizaciones. |

La comprobación avisa de los ficheros de `attachment` que no están en el almacén.

## La pestaña «Configuración»

La segunda pestaña, «Configuración», da valores comunes a toda la hoja. Cada fila lleva una definición, como `origin`, en la
primera columna y su valor en la segunda.

Estos valores solo se aplican a las descripciones nuevas, y [prevalecen sobre los de la
pantalla](import-spreadsheet.md#elegir-los-valores-por-defecto).

Si la hoja no indica el origen, se usa la fecha y la hora de la importación, y otra importación no podrá reconocer esas
descripciones por `idOriginal`.

## Varios valores en una celda

- `#` separa los valores de un campo que se repite: `Nota A#Nota B` crea dos notas.
- `|` separa los valores de un subcampo que se repite.
- `\` se escribe delante de uno de esos signos cuando forma parte del valor.
- Las rutas de `attachment` se separan con punto y coma.

La pestaña «Configuración» puede cambiar los dos primeros signos con las filas `repeatedValueSeparator` y
`repeatedSubfieldSeparator`. Si tiene alguna de las dos, como las hojas generadas desde una plantilla, las rutas también
se separan con el primero.

## Fichero CSV

Las definiciones son las mismas, pero:

- La primera fila lleva las definiciones, no títulos ni notas. Una definición de varias columnas, como `592$a,$b`, ocupa una
  sola celda, así que esa fila tiene menos celdas que las demás.
- Las columnas se separan con punto y coma, y un valor que lo lleve va entre comillas dobles.
- Se guarda con la codificación Windows-1252 (Europa occidental), no en UTF-8.
- Los valores comunes se eligen en **Valores por defecto**, porque no hay pestaña «Configuración».
