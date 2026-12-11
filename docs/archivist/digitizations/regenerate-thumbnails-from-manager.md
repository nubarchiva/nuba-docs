---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Regenerar las miniaturas desde el gestor

Desde el gestor de digitalizaciones, «Imágenes y vídeos del portal» o «Imágenes y vídeos de las plantillas» regeneras
las miniaturas de una carpeta, de los ficheros y carpetas que seleccionas o de todo el almacén. Mientras se regeneran, puedes seguir trabajando. Qué ficheros tienen miniatura y cuáles cambian se
explica en [Qué miniaturas genera la aplicación](regenerate-thumbnails.md).

1. Abre el gestor: en **Administración**, apartado **Imágenes y digitalizaciones**, **Gestión de digitalizaciones**; o, en el
   apartado **Difusión**, **Imágenes y vídeos del portal** o **Imágenes y vídeos de las plantillas**.
2. Elige qué regeneras:
    - una carpeta, con sus subcarpetas: pulsa **Más acciones** (⋮) en su fila y, en el menú, **Regenerar miniaturas**;
    - los ficheros y carpetas que has seleccionado: pulsa **Regenerar miniaturas** en la barra de la selección;
    - todo el almacén: en el árbol de carpetas, pulsa **Más acciones** (⋮) junto a **Inicio** y, en el menú,
      **Regenerar miniaturas**. Si no ves el árbol, pulsa **Carpetas** en la barra del gestor.
3. En **Qué miniaturas se generan**, deja **Solo las que faltan** o elige **También las que ya existen**, y pulsa
   **Regenerar**.

Una franja encima de las carpetas dice cuántos ficheros lleva revisados, por ejemplo «Regenerando miniaturas. Ficheros
revisados: 100.». Puedes salir del gestor y volver: la franja sigue ahí. Al terminar, da el resultado y las miniaturas a
la vista se ven nuevas sin recargar la página. Si algo no se ha podido generar, la franja ofrece **Ver los ficheros sin
miniatura nueva** ([Ver los ficheros sin miniatura nueva](thumbnail-regeneration-report.md)). Cierra el resultado con la
X.

Si la regeneración se corta por un fallo del servidor, la franja lo dice, por ejemplo «La regeneración de miniaturas no
ha terminado por un error del servidor. Ficheros revisados: 250. Lo ya hecho se conserva. Vuelve a lanzarla y, si se
repite, avisa a quien administra el servidor.».

Para pararla antes de que termine, pulsa **Detener** en la franja ([Detener una regeneración y seguirla
después](stop-thumbnail-regeneration.md)).

Si ya hay una regeneración en marcha en ese almacén, el gestor avisa «Ya se están regenerando miniaturas. Espera a que
terminen o detenlas.» y no lanza otra.

La instalación se puede configurar para que solo algunos usuarios regeneren varias miniaturas a la vez. Si no ves
**Regenerar miniaturas**, pide a quien administra la instalación que la lance o que te dé ese permiso.

Si el almacén es de solo lectura, el gestor no ofrece **Regenerar miniaturas**.
