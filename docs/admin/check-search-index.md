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

Se comprueba y se repara en **Administración**, apartado **Operaciones sobre los datos**, con **Índice de búsqueda**.

Comprobar, reparar y reindexar no se pueden hacer a la vez. Mientras una de estas tareas está en marcha no aparece ningún
botón, tampoco a los demás administradores, que ven la misma tarea y su avance. Aunque salgas de la pantalla, la tarea
continúa.

## Comprobar el índice

La comprobación compara el índice con la base de datos y no cambia ninguno de los dos. Encuentra las descripciones que no
están en el índice, las que siguen en él después de eliminarlas y las anticuadas, es decir, las que están en el índice con
los datos de antes del último cambio. **Ver cuáles** abre la lista, que se puede descargar para abrirla con una hoja de
cálculo.

La misma pantalla muestra, aunque no se haga una comprobación, los cambios sin confirmar. Son los de las descripciones que se
han guardado sin que el índice haya confirmado el cambio, por ejemplo porque el motor de búsqueda ha fallado. Hasta que se
reparen, la búsqueda puede encontrar los datos anteriores.

## Reparar

La reparación corrige solo las descripciones que tienen diferencias o cambios sin confirmar: añade al índice las que faltan,
actualiza las anticuadas y quita las eliminadas. Tampoco cambia la base de datos.

**Comprobar y reparar** repara lo que encuentra en cuanto termina la comprobación, sin que tengas que esperar para pulsar otro
botón. Si prefieres ver antes las diferencias, elige **Solo comprobar** en el desplegable del botón. La
ventana de las diferencias se puede ampliar con **Agrandar**, y la próxima vez se abre como la dejaste. El
botón aparece si nunca se ha comprobado el índice, al terminar de reindexarlo y cuando una comprobación o una reindexación no
ha podido terminar.

## Reindexar todo

**Reindexar todo** vuelve a pasar al índice todas las descripciones de la base de datos. Hace falta cuando lo indica una
actualización del programa; para corregir unas pocas descripciones basta con comprobar y reparar. El botón solo aparece si
tienes permiso para reindexar.

En un archivo grande puede tardar horas. Mientras tanto la búsqueda sigue funcionando. Reindexar no quita del índice las
descripciones eliminadas: para eso hay que comprobar el índice y repararlo.

Si la reindexación se corta, por ejemplo porque se para la aplicación, normalmente no hace falta empezar de cero: **Comprobar
y reparar** añade solo las descripciones que faltan. La pantalla avisa de cuándo hay que reindexarlo todo.
