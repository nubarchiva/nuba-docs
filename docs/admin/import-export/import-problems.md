---
audience: administrator
type: task
tags:
  - Administrar
---

# Resolver los problemas de una importación

Cada problema de la hoja sale con su fila, su columna y qué hacer para corregirlo. Mira la lista antes de importar con
**Comprobar hoja**, que no guarda nada.

1. En la pantalla de importación, con la hoja elegida, pulsa **Comprobar hoja**.

    ![«Comprobación de la hoja» con «2 filas correctas, 3 con problemas, 1 autoridad nueva.», los filtros «Todos», «Errores», «Avisos» e «Información», el botón «Descargar el informe» y la tabla con un error en la fila 5, dos avisos en las filas 3 y 4 y una información en la fila 6.](../../assets/screenshots/es/admin/import-export/import-problems/check-report.png){ width="638" }

2. Lee cada problema en **Problema y qué hacer**. Los filtros muestran solo los de un tipo.
3. Corrige la hoja en tu programa de hojas de cálculo y guárdala.
4. Elige otra vez la hoja con **Elegir fichero…** y vuelve a pulsar **Comprobar hoja**, hasta que diga «La hoja no
   tiene ningún problema.» o solo queden avisos que das por buenos.
5. Pulsa **Importar**.

Para trabajar la lista fuera de la aplicación, pulsa **Descargar el informe**.

## Los tres tipos de problema

- **Error**: la fila no se puede importar, por ejemplo porque cita un formulario de edición que no existe. Un error
  detiene la importación.
- **Aviso**: la fila se importa, pero no como dice la hoja, o deja una signatura repetida. Por ejemplo, una descripción
  superior que no existe hace que la descripción se cree bajo el **Cuadro de clasificación** elegido en pantalla, o en
  la raíz si no se eligió. También da un aviso una columna con la definición mal escrita, que no se importa.
- **Información**: la fila se importa como dice, y el mensaje cuenta algo que conviene saber. Por ejemplo, que se crea
  una autoridad nueva porque el valor no coincide con ninguna. Si debía coincidir con una que ya existe, escríbelo
  igual que en ella.

## Signaturas repetidas

Si tu instalación controla las signaturas repetidas, avisa de cada fila cuya signatura ya está en otra descripción o en
otra fila. Suele pasar al importar otra vez una hoja de altas, que crea las descripciones de nuevo. Para actualizarlas,
[identifica en la hoja la descripción de cada fila](update-descriptions.md). Con más de diez avisos, la lista los resume
en una línea; para verlos, pulsa **Mostrar las filas**.

## Si la importación se detiene

Si importas una hoja con un error, la importación se detiene en esa fila. El resultado dice en qué fila se detuvo y
qué filas se guardaron.

![«Resultado de la importación» con «La importación se detuvo en la fila 5.» y «No se guardó ninguna fila.».](../../assets/screenshots/es/admin/import-export/import-problems/stopped.png){ width="652" }

La importación guarda las filas por bloques grandes. En una hoja de menos de unos pocos miles de filas, un error hace
que no se guarde ninguna, ni siquiera las que estaban bien. Las filas con avisos que no se guardaron lo dicen en su tipo,
«Aviso (fila no guardada)».

Corrige el error y vuelve a importar la hoja entera.

En una hoja muy larga, el resultado puede decir que se guardaron las filas hasta una dada. Quita de la hoja esas filas
antes de importarla otra vez. Si la hoja da a cada fila su origen y su identificador en el origen, puedes importarla
entera con **Si la descripción ya existe** en **No importar**
([Cambiar con una hoja descripciones que ya existen](update-descriptions.md)). Sin ellos, las filas ya guardadas se
crearían otra vez.

## Deshacer una importación

La aplicación no deshace una importación. Si las descripciones nuevas no son las que querías, elimínalas desde el
cuadro de clasificación. Si cambiaste descripciones que ya existían, vuelve a importar una hoja con sus datos
anteriores.

El resultado de cada importación queda en **Tareas de larga duración**, con **Ver informe**.
