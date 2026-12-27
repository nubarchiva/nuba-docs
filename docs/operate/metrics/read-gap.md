---
audience: operator
type: task
tags:
  - Mantener la instalación
---

# Saber por qué falta un periodo

El motivo está en la tabla de la [historia de la medida](read-history.md), que se abre con **Ver los datos**. Los periodos
seguidos que faltan por el mismo motivo van juntos en una fila.

| Motivo | Qué ha pasado |
|---|---|
| «No consta nada de este nodo en este periodo: no estaba midiendo o no pudo escribir en la base de datos.» | El nodo no anotó nada, y no se puede saber cuál de las dos causas fue. Si mide ahora se ve en el [**Estado**](node-status.md) |
| «Detalle no guardado: no cambió desde el último valor guardado» | La política guarda el detalle de esta medida solo si cambia |
| «Detalle no guardado: no cumplió la condición de guardado» | La política guarda el detalle solo si se cumple una condición, como pasar de un valor |
| «Sin actividad de esta serie» | El nodo medía, pero no hubo nada que contar en esta serie |
| «No se guarda» | La política no guarda la medida o la serie |
| «Se midió y no se guardó porque el nodo estaba cargado» | El nodo usaba muchas conexiones a la base de datos, y mientras dura esa carga no escribe la historia |

Un motivo que termina con «(o un límite de series la dejó sin guardar en este nodo)» puede deberse también a que el nodo ya
guardaba su número máximo de series y esa quedó fuera.

En un indicador que se guarda solo si cambia, la gráfica no deja hueco: mantiene el último valor guardado hasta el siguiente.

Los motivos se deducen de la [política](read-policy.md) que rige hoy. Si ha cambiado después del periodo que miras, el motivo
puede no ser el que hubo entonces. Cuando el intervalo empieza antes del último cambio de esta instalación, una línea avisa de que
se aplican las reglas de hoy.
