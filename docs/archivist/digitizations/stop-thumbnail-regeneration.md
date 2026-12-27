---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Detener una regeneración y seguirla después

Una regeneración de miniaturas se detiene con **Detener**, en la franja que aparece en el gestor mientras está en marcha. Lo
que ya se ha hecho se conserva. También se detiene sola si el servidor se queda sin espacio, y entonces hay que avisar a
quien lo administra antes de seguirla.

Para seguirla, vuelve a [lanzarla como la primera vez](regenerate-thumbnails-from-manager.md), con la misma opción, que ya
aparece elegida. Con **Solo las que faltan** no se repite nada, porque las miniaturas que se generaron ya existen.

Con **También las que ya existen** hay además un campo de fecha, **Rehacer solo las generadas antes de**, con el que no se
repiten las que ya se han rehecho. El gestor lo rellena con un momento justo anterior al comienzo de la regeneración que
detuviste, y lo mantiene aunque la detengas varias veces. Si lo dejas vacío, se rehacen todas.

Si la aplicación se ha reiniciado entretanto, aparece elegida **Solo las que faltan** y la fecha no está puesta. Para seguir
una de **También las que ya existen** hay que elegir esa opción y escribir la fecha y la hora en que empezó, según el reloj
del servidor.
