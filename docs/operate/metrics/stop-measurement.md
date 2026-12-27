---
audience: operator
type: task
tags:
  - Mantener la instalación
---

# Detener y reanudar la medición

Puedes detener la medición en un solo nodo, hasta que se reinicie, o en toda la instalación, hasta que la vuelvas a activar.
Mientras está detenida no se mide ni se guarda nada, y ese tramo queda vacío en la historia para siempre.

## Detener la medición

Se hace en el **Estado**, con el botón **Detener la medición** de la fila **Este nodo**.

**Hasta el próximo reinicio de la aplicación** la detiene en el momento, y solo en el nodo que te sirve la página. **Hasta que se
vuelva a activar** la detiene en toda la instalación, y los nodos siguen sin medir aunque se reinicien. En este caso, cada uno
deja de medir cuando vuelve a leer su configuración, en menos de un minuto.

El **Estado** tarda un poco más en reflejarlo. Tu nodo pasa a «Desactivada» cuando lee la configuración, pero los demás siguen
con «Mide» entre cinco y seis minutos más, aunque ya no estén midiendo, porque de ellos [solo se sabe lo que anotan en la base
de datos](node-status.md).

Una instalación se puede configurar para que la medición se active o se desactive en su configuración de arranque. Entonces
**Hasta que se vuelva a activar** no está disponible, y para detenerla en todos los nodos hay que cambiar esa configuración y
reiniciar la aplicación. La pausa de un nodo sí se puede hacer.

## Reanudar la medición

Mientras la medición está detenida, las páginas de métricas muestran un aviso con el botón para reanudarla. Si solo se había
detenido en un nodo, **Reanudar la medición** la pone en marcha en el momento. También se reanuda al reiniciar ese nodo.

Si se había detenido en toda la instalación, con **Volver a activar la medición** cada nodo empieza a medir en menos de un minuto,
sin reiniciar. Hasta entonces, tu nodo aparece como «Apagada» y la página avisa de que la instalación no está midiendo. Para
comprobar que ya mide, pulsa **Actualizar** pasado ese tiempo.
