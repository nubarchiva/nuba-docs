---
audience: administrator
type: concept
tags:
  - Administrar
---

# El índice de búsqueda

La búsqueda no consulta la base de datos, sino una copia, el índice, que se actualiza cada vez que se guarda o se elimina una
descripción. Si no encuentra una descripción que acabas de guardar, o encuentra una que ya has eliminado, es que el índice no
coincide con la base de datos.

Se comprueba y se repara en **Administración**, apartado **Operaciones sobre los datos**, con **Índice de búsqueda**. Mientras se
está comprobando, reparando o reindexando no aparece ningún botón, aunque la tarea la haya empezado otro administrador, porque no
se puede hacer más de una a la vez.

## Comprobar el índice

La comprobación solo busca las diferencias: no cambia ni el índice ni la base de datos.

Los cambios sin confirmar aparecen aunque no hayas comprobado el índice. Son de descripciones que se guardaron sin que el índice
llegara a actualizarse, por ejemplo porque falló el motor de búsqueda. Hasta que se reparen, la búsqueda puede encontrar los datos
anteriores.

## Reparar

La reparación corrige en el índice las descripciones que tienen diferencias o cambios sin confirmar, y no cambia la base de datos.

**Comprobar y reparar** corrige las diferencias en cuanto termina la comprobación, sin mostrártelas antes. Para verlas primero,
elige **Solo comprobar** en el desplegable del botón. Este botón solo aparece si el índice no se ha comprobado nunca, después de
reindexarlo o cuando una comprobación o una reindexación no ha podido terminar.

## Reindexar todo

Solo hace falta reindexar todas las descripciones cuando lo indica una actualización del programa. Para corregir unas pocas basta
con comprobar y reparar. El botón **Reindexar todo** aparece si tienes permiso para reindexar.

En un archivo grande puede tardar horas, aunque la búsqueda sigue funcionando mientras tanto. Las descripciones eliminadas que
queden en el índice no se quitan al reindexar, sino al comprobarlo y repararlo.

Si la reindexación se corta, por ejemplo porque se para la aplicación, normalmente basta con **Comprobar y reparar**, que añade
solo las descripciones que faltan. Cuando haya que reindexarlo todo otra vez, la pantalla lo indicará.
