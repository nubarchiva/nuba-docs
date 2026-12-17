---
audience: administrator
type: concept
tags:
  - Administrar
---

# El índice de búsqueda

La búsqueda no consulta la base de datos, sino el índice: una copia que se actualiza cada vez que se guarda o se
elimina una descripción. Si la búsqueda no encuentra una descripción que acabas de guardar, o encuentra una que ya
eliminaste, el índice no coincide con la base de datos.

En **Administración**, apartado **Operaciones sobre los datos**, pulsa **Índice de búsqueda**. La tarjeta **Estado
del índice** dice cómo está y ofrece solo lo que sirve en ese momento.

## Comprobar el índice

Pulsa **Comprobar el índice**, o **Comprobar de nuevo** si ya se comprobó. La comprobación compara las descripciones
de la base de datos con el índice y no cambia ninguno de los dos. No pide confirmación.

Mientras dura, la tarjeta dice «Comprobando el índice…» con su avance, por ejemplo «6 de 14 descripciones
revisadas.». Primero revisa la base de datos y después busca en el índice las descripciones eliminadas. Puedes salir
de la pantalla: la comprobación continúa, y al volver ves cómo va.

Al terminar, si no hay diferencias, la tarjeta dice «El índice coincide con la base de datos» y cuándo se comprobó.

Si las hay, dice cuántas y una línea por cada tipo que ha encontrado. Por ejemplo:

«Hay 4 diferencias entre la base de datos y el índice»

- «1 descripción no está en el índice: la búsqueda no la encuentra.»
- «1 descripción está anticuada en el índice: la búsqueda encuentra lo que tenía antes de guardarla.»
- «1 descripción tiene un cambio guardado que el índice no ha confirmado: la búsqueda puede encontrar lo que tenía
  antes.»
- «1 descripción eliminada sigue en el índice: la búsqueda todavía la encuentra.»

**Ver cuáles** abre la lista de las descripciones afectadas, con su signatura, su título y qué le ocurre a cada una.
Las que siguen en la base de datos llevan a su ficha. **Descargar la lista** la descarga entera para abrirla con una
hoja de cálculo.

## Cambios sin confirmar

Cada vez que se guarda una descripción, el índice confirma que ha recibido el cambio. Si no lo confirma, por ejemplo
porque el motor de búsqueda falló al recibirlo, la tarjeta lo dice sin esperar a una comprobación: «1 cambio sin
confirmar en el índice», con la descripción y cuándo se guardó.

## Reparar

Pulsa **Reparar**: el botón dice cuántas diferencias o descripciones repara. Vuelve a indexar desde la base de datos
las descripciones que faltan, están anticuadas o tienen cambios sin confirmar, y retira del índice las eliminadas. No
cambia la base de datos ni pide confirmación.

Mientras dura, la tarjeta dice «Reparando el índice…» con su avance. Al terminar, dice cuántas descripciones ha
reparado. Si alguna ha quedado sin reparar, la nombra y ofrece repararla otra vez; si se repite, avisa al equipo
técnico.

Una vez reparadas, no se vuelven a ofrecer. Si la búsqueda sigue sin encontrar alguna descripción, comprueba el
índice de nuevo.

## Reindexar todo

**Reindexar todo** vuelve a indexar todas las descripciones desde la base de datos. Hace falta cuando lo indica una
actualización del programa; para corregir unas pocas, basta con comprobar y reparar. Pide confirmación, y la ventana
dice cuándo fue la última reindexación completa.

En un archivo grande puede tardar horas. Mientras tanto, la búsqueda sigue funcionando, pero no se puede comprobar ni
reparar el índice. Al terminar, la tarjeta recuerda que reindexar no quita del índice las descripciones eliminadas y
ofrece comprobarlo para encontrarlas.

Solo aparece si tu perfil puede reindexar.

## Una tarea cada vez

Comprobar, reparar y reindexar no se hacen a la vez. Mientras una está en marcha, la tarjeta no ofrece ninguna otra.
Cualquier administrador que abra la pantalla ve la misma tarea y su avance.

Si una tarea no puede terminar, la tarjeta lo dice y ofrece intentarlo de nuevo. El detalle del fallo está en
**Tareas de larga duración**.
