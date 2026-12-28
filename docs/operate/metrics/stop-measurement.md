---
audience: operator
type: task
tags:
  - Mantener la instalación
---

# Detener y reanudar la medición

Puedes detener la medición en un solo nodo, hasta que se reinicie, o en toda la instalación, hasta que la vuelvas a activar.
Lo que no se mide mientras tanto no se puede recuperar después.

## Detener la medición

Se hace en el **Estado**, con el botón **Detener la medición** de la fila **Este nodo**, que solo aparece si tienes [permiso
para cambiar la política](index.md#tareas).

**Hasta el próximo reinicio de la aplicación** la detiene en el momento, y solo en el nodo que te sirve la página. **Hasta
que se vuelva a activar** la detiene en toda la instalación, y los nodos siguen sin medir aunque se reinicien. En este caso,
cada uno deja de medir cuando vuelve a leer su configuración, en menos de un minuto.

En el **Estado**, los demás nodos siguen con «Mide» [entre cinco y seis minutos más](node-status.md#si-el-nodo-mide), aunque
ya no estén midiendo.

Si la configuración de arranque de la instalación ya establece si se mide o no, **Hasta que se vuelva a activar** no está
disponible. Para detener la medición en todos los nodos hay que cambiar esa configuración y reiniciar la aplicación, aunque
en un solo nodo se puede detener como siempre.

## Reanudar la medición

El botón para reanudarla está en el aviso que muestran todas las páginas de métricas mientras está detenida. Si solo se había
detenido en un nodo, **Reanudar la medición** la pone en marcha en el momento.

Si se había detenido en toda la instalación, con **Volver a activar la medición** cada nodo empieza a medir en menos de un
minuto, sin reiniciar. Hasta entonces, la medición de tu nodo aparece como «Inactiva» y la página avisa de que la instalación
no está midiendo.
