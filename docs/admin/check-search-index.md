---
audience: administrator
type: concept
tags:
  - Administrar
---
# El índice de búsqueda

La búsqueda no consulta la base de datos, sino el índice, una copia que se actualiza cada vez que se guarda o se elimina una
descripción. Si no encuentra una descripción que acabas de guardar, o encuentra una que ya has eliminado, es que el índice no
coincide con la base de datos.

Para comprobarlo y repararlo, en **Administración**, apartado **Operaciones sobre los datos**, pulsa **Índice de búsqueda**.
En la tarjeta **Estado del índice** aparecen solo los botones que sirven en ese momento.

Comprobar, reparar y reindexar no se pueden hacer a la vez. Mientras una de estas tareas está en marcha no aparece ningún
botón, tampoco a los demás administradores, que ven la misma tarea y su avance. Aunque salgas de la pantalla, la tarea
continúa.

## Comprobar el índice

La comprobación compara el índice con la base de datos y no cambia ninguno de los dos. Encuentra las descripciones que no
están en el índice, las que están anticuadas, porque el índice tiene los datos de antes de guardarlas, y las que siguen en él
después de eliminarlas. **Ver cuáles** abre la lista, que se puede descargar para abrirla con una hoja de cálculo.

Los cambios sin confirmar se ven aunque no se haga una comprobación. Cada vez que se guarda una descripción, el índice
confirma que ha recibido el cambio. Si no lo confirma, por ejemplo porque el motor de búsqueda ha fallado, ese cambio aparece en
la tarjeta, y la búsqueda puede encontrar todavía los datos anteriores de esa descripción.

## Reparar

**Reparar** corrige solo las descripciones que tienen diferencias o cambios sin confirmar: añade al índice las que faltan,
actualiza las anticuadas y quita las eliminadas. La base de datos no cambia.

## Reindexar todo

**Reindexar todo** vuelve a pasar al índice todas las descripciones de la base de datos. Hace falta cuando lo indica una
actualización del programa; para corregir unas pocas descripciones basta con comprobar y reparar. El botón solo aparece si
tienes permiso para reindexar.

En un archivo grande puede tardar horas. Mientras tanto la búsqueda sigue funcionando, pero no se puede comprobar ni reparar
el índice. Reindexar no quita del índice las descripciones eliminadas, que solo se encuentran al comprobarlo.
