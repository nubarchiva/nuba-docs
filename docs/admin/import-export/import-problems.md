---
audience: administrator
type: task
tags:
  - Administrar
---

# Resolver los problemas de una importación

**Comprobar hoja** muestra los problemas antes de importar, cada uno con cómo corregirlo. Después de corregir la hoja hay que
volver a seleccionarla con **Elegir fichero…**.

![«Comprobación de la hoja» con «Sin contar las filas con errores, esta hoja creará 4 descripciones y no actualizará ninguna.», «2 filas correctas, 3 con problemas, 1 autoridad nueva.», los filtros «Todos», «Errores», «Avisos» e «Información», el botón «Descargar el informe» y la tabla con un error en la fila 5, dos avisos en las filas 3 y 4 y una información en la fila 6.](../../assets/screenshots/es/admin/import-export/import-problems/check-report.png){ width="638" }

## Los tres tipos de problema

- **Error**: la fila no se puede importar, por ejemplo porque indica una plantilla de descripción que no existe. Si importas la
  hoja sin corregirlo, la importación se detiene en esa fila.
- **Aviso**: la fila se importa, pero conviene revisarla. Si la descripción superior no existe, por ejemplo, la descripción
  se crea por debajo del **Cuadro de clasificación** elegido en la pantalla o, si no se eligió ninguno, en la raíz. También
  son avisos una signatura repetida y una columna con la definición mal escrita, que no se importa. Una fecha que no existe,
  como 31/04/1950, o un periodo que acaba antes de empezar se importan como están escritos, por si el documento lo dice así.
- **Información**: la fila se importa como indica la hoja. Aquí aparecen las autoridades nuevas, que se crean porque el
  nombre no coincide con ninguna. Si esa autoridad ya existía, escribe su nombre exactamente igual en la hoja.

## Signaturas repetidas

Si tu instalación controla las signaturas repetidas, hay un aviso por cada fila cuya signatura ya tiene otra descripción u
otra fila. Para cambiar las descripciones que ya existen en lugar de crearlas otra vez, [identifícalas en la
hoja](update-descriptions.md#como-reconoce-una-descripcion-que-ya-existe).

## Si la importación se detiene

Cuando la hoja tiene 2000 filas o menos, no se guarda ninguna. Corrige el error y vuelve a importarla entera.

![«Resultado de la importación» con «La importación no creó ninguna descripción y no actualizó ninguna.», «La importación se detuvo en la fila 5.» y «No se guardó ninguna fila.».](../../assets/screenshots/es/admin/import-export/import-problems/stopped.png){ width="652" }

Una hoja más larga se guarda por partes, de 2000 en 2000 filas, y el resultado indica hasta cuál se ha guardado. Lo que hay
que hacer después depende de si las filas llevan [su origen y su identificador en el
origen](update-descriptions.md#como-reconoce-una-descripcion-que-ya-existe). Si los llevan, corrige el error e importa otra
vez la hoja entera, con **Aplicar cambios**. Si no los llevan, quita antes de la hoja las filas guardadas, porque se crearían
otra vez.

Si quitas filas, no marques **Marcar como eliminadas descripciones no importadas** al importar. Si la marcas, [quedarían
marcadas](update-descriptions.md#marcar-como-eliminadas-las-que-faltan) las descripciones que ya se habían guardado.

## Deshacer una importación

No se puede hacer de una vez. Las descripciones nuevas que sobren hay que eliminarlas desde el cuadro de clasificación. Las
que ya existían recuperan sus datos anteriores si importas una hoja con ellos. En esa hoja, las columnas de los datos que
antes no tenían también tienen que estar, con la celda vacía, para que se borren.

El resultado de cada importación queda en **Tareas de larga duración**, con **Ver informe**.
