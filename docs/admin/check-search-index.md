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

La comprobación compara el índice con la base de datos y no cambia ninguno de los dos.

Al guardar una descripción puede ocurrir que el índice no llegue a actualizarse, por ejemplo porque ha fallado el motor de
búsqueda. Estas descripciones salen en la pantalla como «cambios sin confirmar», aunque no hayas comprobado el índice. Las demás
diferencias solo se encuentran al comprobarlo.

## Reparar

La reparación corrige en el índice las descripciones que tienen diferencias o cambios sin confirmar, y no cambia la base de datos.

**Comprobar y reparar** corrige las diferencias en cuanto termina la comprobación, sin mostrártelas antes. Para verlas primero,
elige **Solo comprobar** en su desplegable. Si el índice ya se ha comprobado o hay
cambios sin confirmar, en lugar de ese botón está **Comprobar de nuevo** o **Comprobar el índice**, que no reparan: las diferencias
se reparan después, con otro botón. **Comprobar y reparar** vuelve a estar después de reindexar, si no quedan cambios sin confirmar,
o si una comprobación o una reindexación no ha podido terminar.

## Reindexar todo

Reindexar todas las descripciones hace falta cuando lo indica una actualización del programa, no para corregir unas pocas. El botón
**Reindexar todo** solo aparece si tienes permiso para reindexar.

En un archivo grande puede tardar horas, aunque la búsqueda sigue funcionando mientras tanto. Las descripciones eliminadas que
queden en el índice no se quitan al reindexar, sino al comprobarlo y repararlo.

Si la reindexación se corta, por ejemplo porque se para la aplicación, normalmente basta con **Comprobar y reparar**, que añade
solo las descripciones que faltan. Si hay que reindexarlo todo otra vez, lo indica el aviso de la pantalla.
