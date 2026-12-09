# Comprobar que el índice de búsqueda coincide con la base de datos

La comprobación compara las descripciones guardadas en la base de datos con el índice de búsqueda y te dice en qué
difieren. No modifica ninguno de los dos. Sirve, por ejemplo, cuando la búsqueda no encuentra una descripción que
acabas de guardar o encuentra una que ya eliminaste.

## Comprobar

1. En **Administración**, apartado **Operaciones sobre los datos**, pulsa **Comprobación de coherencia con el
   índice**.
2. Pulsa **Comprobar ahora** y, en la ventana, **Iniciar el proceso**.

Antes de pulsarlo, puedes elegir en el calendario **Indexadas desde** e **Indexadas hasta**. Las dos fechas son
opcionales, y **Indexadas hasta** incluye el día que eliges. Solo acotan la búsqueda de descripciones eliminadas que
siguen en el índice. Las que faltan en el índice o están anticuadas se buscan siempre entre todas.

La comprobación se hace en segundo plano. Al terminar, la pantalla muestra «Resultado de la comprobación del» con la
fecha y la hora, por ejemplo «Resultado de la comprobación del 09/12/2026 a las 10:32».

## Leer el resultado

Si no hay diferencias, dice «La base de datos y el índice coinciden.».

Si las hay, dice cuántas y, debajo, muestra una línea por cada tipo que ha encontrado. Por ejemplo:

«Hay 5 diferencias entre la base de datos y el índice:»

- «2 descripciones no están en el índice, así que la búsqueda no las encuentra.»
- «2 descripciones están anticuadas en el índice, así que la búsqueda encuentra lo que tenían antes de guardarlas.»
- «1 descripción eliminada sigue en el índice, así que la búsqueda todavía la encuentra.»

Un tipo que no ha encontrado no tiene línea.

## Reparar las diferencias

Solo si hay diferencias, debajo del resultado tienes dos botones:

- **Reparar las diferencias** vuelve a indexar desde la base de datos las descripciones que faltan o están
  anticuadas, y retira del índice las eliminadas. No modifica la base de datos.
- **Descargar el informe** descarga un fichero de texto con las descripciones afectadas, su número y el tipo de
  diferencia.

La reparación también se hace en segundo plano. La pantalla avisa «La reparación se ha puesto en marcha. Su avance
aparece en las tareas en segundo plano; cuando termine, vuelve a comprobar para confirmar que la base de datos y el
índice coinciden.».

## Escrituras pendientes de indexar

Debajo del resultado, el apartado **Escrituras pendientes de indexar** lista lo que se ha guardado y no consta como
recibido en el índice, con su tipo, su identificador y cuándo se anotó. Pasa, por ejemplo, si el motor de búsqueda
falló al recibirlo o si el proceso se interrumpió antes de enviarlo.

Si hay alguna, pulsa **Reparar las pendientes**. Se vuelven a indexar desde la base de datos, y las que ya no existen
se retiran del índice. Una deja de estar pendiente cuando el índice confirma que la ha recibido. La pantalla avisa «La
reparación se ha puesto en marcha. Su avance aparece en las tareas en segundo plano.».

Si no hay ninguna, el apartado dice «No hay escrituras pendientes de indexar.».
