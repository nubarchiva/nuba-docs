---
audience: operator
type: task
tags:
  - Mantener la instalación
---

# Cambiar la política de almacenamiento

Puedes cambiar la política de toda la instalación, de un grupo de medidas, de una medida o de una de sus series. El cambio rige en
cada nodo en menos de 30 segundos, sin reiniciar.

## Añadir un cambio

Se hace en **Política**, con **Añadir un cambio**, o en la [ficha de una medida](find-measure.md), con **Cambiar qué se hace con
ella**, que abre el mismo formulario con la medida ya elegida. En las listas solo están los grupos, las medidas y las series que
mide en ese momento el nodo que te sirve la página.

La columna **Ahora** muestra cada valor y la regla de la que sale. Solo cambia lo que elijas en **Cambiar a**. Lo que dejes en «sin
cambio», o vacío en los días que se conservan, sigue dependiendo de las reglas que ya había. Para toda la instalación no se pueden
cambiar **Medir** ni **Volcar al log**, que dependen de su interruptor general.

![Los campos de un grupo de medidas, con Detalle cada cambiado a 5 minutos y el resto sin cambio.](../../assets/screenshots/es/metrics/change-policy/fields.png){ width="634" }

Antes de guardar, **3. Resultado** calcula a cuántas series de este nodo se aplica el cambio y cuántas filas al día se
guardarían antes y después. Debajo está la regla que se va a guardar, como `nuba.process. period=5`. También puedes escribirla tú
en **Escribir la regla**, y entonces se guarda esa en lugar de lo que hayas elegido arriba.

En esta instalación solo puede haber un cambio para cada grupo, medida o serie, y uno para toda la instalación. Si ya hay uno,
**Guardar el cambio** sigue desactivado hasta que lo quites.

## Quitar un cambio

Se hace en **Política**, con el botón **Quitar** del cambio, que no pide confirmación. Deja de regir en menos de 30 segundos, y lo
que ya se había guardado no se borra. El cambio sigue en [**Historial de cambios**](read-policy.md).

Los valores del producto y los ajustes del cliente no se pueden quitar desde la aplicación.
