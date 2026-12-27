---
audience: operator
type: task
tags:
  - Mantener la instalación
---

# Saber por qué falta un periodo

El motivo está en la tabla de la [historia de la medida](read-history.md), que se abre con **Ver los datos**.

| Motivo | Qué ha pasado |
|---|---|
| «No consta nada de este nodo en este periodo: no estaba midiendo o no pudo escribir en la base de datos.» | No se puede saber cuál de las dos causas fue. Si mide ahora se ve en el [**Estado**](node-status.md) |
| «Detalle no guardado: no cambió desde el último valor guardado» | La política guarda el detalle de esta medida solo si cambia |
| «Detalle no guardado: no cumplió la condición de guardado» | La política guarda el detalle solo si se cumple una condición, como que se supere un valor |
| «Sin actividad de esta serie» | El nodo medía, pero no hubo nada que contar en esta serie |
| «No se guarda» | La política no guarda la medida o la serie |
| «Se midió y no se guardó porque el nodo estaba cargado» | El nodo usaba muchas conexiones a la base de datos, y mientras dura esa carga no escribe la historia |

Algunos motivos terminan con «(o un límite de series la dejó sin guardar en este nodo)». En ese caso, también puede ser que
el nodo hubiera llegado al [límite de series que guarda](node-status.md#si-guarda-lo-que-mide).

En un indicador que se guarda solo si cambia, la gráfica no deja hueco: mantiene el último valor guardado hasta el siguiente.

Los motivos se deducen de la [política](read-policy.md). Los cambios hechos desde la aplicación se tienen en cuenta como
estaban en ese periodo, pero los valores del producto y los ajustes del cliente son siempre los de hoy. Si una versión
posterior los ha cambiado, el motivo que se muestra puede no ser el verdadero.
