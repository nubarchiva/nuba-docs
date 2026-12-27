---
audience: administrator
type: task
tags:
  - Administrar
---

# Resolver los problemas de una importación

**Comprobar hoja** muestra los problemas antes de importar, cada uno con su fila, su columna y cómo corregirlo. Cuando corrijas la
hoja, vuelve a seleccionarla con **Elegir fichero…** y compruébala otra vez. Impórtala cuando no quede ningún problema o solo
queden avisos que aceptes.

![«Comprobación de la hoja» con «2 filas correctas, 3 con problemas, 1 autoridad nueva.», los filtros «Todos», «Errores», «Avisos» e «Información», el botón «Descargar el informe» y la tabla con un error en la fila 5, dos avisos en las filas 3 y 4 y una información en la fila 6.](../../assets/screenshots/es/admin/import-export/import-problems/check-report.png){ width="638" }

## Los tres tipos de problema

- **Error**: la fila no se puede importar, por ejemplo porque indica un formulario de edición que no existe. Si importas la hoja
  sin corregirlo, la importación se detiene en esa fila.
- **Aviso**: la fila se importa, pero no como indica la hoja, o deja una signatura repetida. Si la descripción superior no existe,
  por ejemplo, la descripción se crea por debajo del **Cuadro de clasificación** elegido en la pantalla o, si no se eligió ninguno,
  en la raíz. También es un aviso una columna con la definición mal escrita, que no se importa.
- **Información**: la fila se importa como indica la hoja. Aquí aparecen las autoridades nuevas, que se crean porque el valor no
  coincide con ninguna. Si tenía que coincidir con una que ya existe, escríbelo igual que en ella.

## Signaturas repetidas

Si tu instalación controla las signaturas repetidas, hay un aviso por cada fila cuya signatura ya tiene otra descripción u otra
fila. Suele ocurrir al importar dos veces la misma hoja. Para cambiar las descripciones que ya existen en lugar de crearlas otra
vez, [identifícalas en la hoja](update-descriptions.md#como-reconoce-una-descripcion-que-ya-existe).

## Si la importación se detiene

El resultado indica en qué fila se ha detenido y qué filas se han guardado. Si la hoja no pasa de unos pocos miles de filas, no se
guarda ninguna, y los avisos de las demás aparecen como «Aviso (fila no guardada)». Corrige el error y vuelve a importar la hoja
entera.

![«Resultado de la importación» con «La importación se detuvo en la fila 5.» y «No se guardó ninguna fila.».](../../assets/screenshots/es/admin/import-export/import-problems/stopped.png){ width="652" }

En una hoja más larga pueden haberse guardado las filas hasta una determinada. Quítalas de la hoja antes de volver a importarla,
porque si no, se crearían otra vez. Si cada fila lleva [su origen y su identificador en el
origen](update-descriptions.md#como-reconoce-una-descripcion-que-ya-existe), también puedes importarla entera, con **Si la
descripción ya existe** en **No importar**.

## Deshacer una importación

La aplicación no puede deshacer una importación. Las descripciones nuevas que sobren hay que eliminarlas desde el cuadro de
clasificación. Las que ya existían se recuperan importando una hoja con sus datos anteriores, en la que los datos que antes no
tenían llevan su columna con la celda vacía, para que se borren.

El resultado de cada importación queda en **Tareas de larga duración**, con **Ver informe**.
