---
audience: operator
type: task
tags:
  - Mantener la instalación
---

# Cambiar la política de almacenamiento

Un cambio de la política puede ser para toda la instalación, para un grupo de medidas, para una medida o para una de sus
series. Cada nodo lo aplica en menos de 30 segundos, sin reiniciar.

## Añadir un cambio

Hace falta el [permiso para cambiar la política](index.md#tareas). Se hace en **Política**, con **Añadir un cambio**, o en la
[ficha de una medida](find-measure.md), con **Cambiar qué se hace con ella**, que abre el mismo formulario con la medida ya
elegida. En las listas solo están los grupos, las medidas y las series que está midiendo **Este nodo**.

Lo que dejes en «sin cambio», o vacío en los días que se conservan, sigue dependiendo de las reglas que ya había. **Medir** y
**Volcar al log** no se pueden cambiar para toda la instalación a la vez, porque eso lo decide la configuración general.

![Los campos de un grupo de medidas, con Detalle cada cambiado a 5 minutos y el resto sin cambio.](../../assets/screenshots/es/metrics/change-policy/fields.png){ width="634" }

Antes de guardar, **3. Resultado** calcula a cuántas series de este nodo se aplica y cuántas filas al día se guardarían antes
y después. También puedes escribir tú la regla, como `nuba.process. period=5`, en **Escribir la regla**, y entonces se guarda
esa en lugar de lo que hayas elegido arriba.

No puede haber dos cambios para el mismo grupo, medida o serie, ni dos para toda la instalación. Si ya hay uno, **Guardar el
cambio** sigue desactivado hasta que lo quites.

## Quitar un cambio

Se hace en **Política**, con el botón **Quitar** del cambio, que no pide confirmación. Deja de aplicarse en menos de 30
segundos, y lo que ya se había guardado no se borra.

Los valores del producto y los ajustes del cliente no se pueden quitar, pero un cambio para la misma medida tiene
[preferencia sobre ellos](read-policy.md).
