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

Al guardar una descripción puede ocurrir que el índice no llegue a actualizarse, por ejemplo porque ha fallado el motor de
búsqueda. La pantalla avisa de estas descripciones sin que compruebes el índice, y las llama «cambios sin confirmar». Las demás
diferencias solo se encuentran al comprobarlo.

## Reparar

La reparación corrige en el índice las descripciones que tienen diferencias o cambios sin confirmar, y no cambia la base de datos.

**Comprobar y reparar** corrige las diferencias en cuanto termina la comprobación, sin mostrártelas antes. Para verlas primero,
elige **Solo comprobar** en su desplegable. Este desplegable no está siempre. Si el índice ya se ha comprobado,
el botón solo comprueba, y se repara después, cuando hay diferencias. **Comprobar y reparar** vuelve a aparecer al terminar de
reindexar, o si una comprobación o una reindexación no ha podido terminar.

## Reindexar todo

Reindexar todas las descripciones hace falta cuando lo indica una actualización del programa, no para corregir unas pocas. El permiso
para hacerlo es distinto del de comprobar y reparar, y sin él no aparece el botón **Reindexar todo**.

En un archivo grande puede tardar horas, aunque la búsqueda sigue funcionando mientras tanto. Las descripciones eliminadas que
queden en el índice no se quitan al reindexar, sino al comprobarlo y repararlo.

Si la reindexación se corta, por ejemplo porque se para la aplicación, normalmente basta con **Comprobar y reparar**, que añade
solo las descripciones que faltan. En algunos casos no basta, y el aviso de la pantalla dice cuáles.
