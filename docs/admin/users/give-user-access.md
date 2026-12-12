---
audience: administrator
type: task
tags:
  - Administrar
---

# Dar acceso a un usuario a varios archivos

En la ficha de un usuario eliges a qué archivos accede y con qué roles. Marcas y desmarcas casillas en una tabla, y
nada cambia hasta que pulsas **Guardar cambios**.

Para abrir la ficha, pulsa el nombre del usuario en la lista de usuarios ([Encontrar un usuario](find-user.md)). En
**Archivos y roles**, la tabla tiene una fila por cada archivo al que accede y una columna por cada rol. Cada casilla
marcada es un rol que tiene en ese archivo. La primera fila, **Sin archivo**, recoge los roles que no se ciñen a
ningún archivo.

## Darle acceso a otro archivo

1. Escribe en **Buscar archivo** una parte de su nombre. La tabla muestra los archivos que coinciden, aunque el
   usuario no acceda a ellos.
2. En la fila del archivo, marca los roles que quieres darle. Junto a su nombre aparece **Nuevo**.
3. Pulsa **Guardar cambios**.

## Quitarle el acceso a un archivo

1. En la fila del archivo, desmarca todos sus roles. Junto a su nombre aparece **Sin acceso**.
2. Pulsa **Guardar cambios**.

Sin ningún rol en un archivo, el usuario deja de acceder a él.

## Dar o quitar un rol en todos los archivos a la vez

1. Si quieres cambiar solo algunos archivos, búscalos antes en **Buscar archivo**.
2. Pulsa el nombre del rol en la cabecera de su columna.
3. Elige **Marcar en las 3 filas** o **Desmarcar en las 3 filas**, con el número de filas que ves sin contar **Sin
   archivo**. Si has buscado,
   las opciones terminan en «que cumplen la búsqueda» y solo cambian esas filas.
4. Pulsa **Guardar cambios**.

El menú del rol solo aparece si la tabla muestra más de un archivo. No cambia la fila **Sin archivo**.

## Antes de guardar

Las casillas que has cambiado aparecen resaltadas. Debajo de la tabla, una frase dice qué cambiará al guardar, por
ejemplo «Sin guardar: 2 roles que se asignarán y 1 rol que se quitará.». Si el usuario va a dejar de acceder a algún
archivo, la frase también lo dice.

**Descartar cambios** devuelve la tabla a lo que estaba guardado. Si sales de la página con cambios sin guardar, el
navegador te pide que lo confirmes.

Al guardar, la frase pasa a «No hay cambios sin guardar.» y encima de la tabla se indica a cuántos archivos accede,
por ejemplo «Accede a 3 archivos.».

Para crear un usuario que ya tenga sus archivos y roles, consulta [Crear un usuario](create-user.md). Si la tabla
termina en la columna **Otros roles**, consulta [Dar un rol de «Otros roles»](other-roles.md).
