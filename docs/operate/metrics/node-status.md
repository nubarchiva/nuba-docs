---
audience: operator
type: task
tags:
  - Mantener la instalación
---

# Comprobar si cada nodo mide y guarda

En el **Estado**, la página con la que se abre **Métricas**, hay una fila por cada nodo que ha medido en las últimas 24
horas. Un nodo que empieza a medir aparece al minuto siguiente. La página no se actualiza sola, sino al pulsar
**Actualizar**.

![La tabla Nodos de la instalación, con Este nodo midiendo cada 30 s y el almacenamiento Activo.](../../assets/screenshots/es/metrics/node-status/nodes.png){ width="499" }

## Si el nodo mide

Si **Este nodo** ha dejado de medir en las últimas 24 horas, el motivo está en la columna **Medición**:

| Medición | Por qué no mide |
|---|---|
| «En pausa» | Se ha detenido solo en este nodo, hasta el próximo reinicio |
| «Desactivada» | Se ha detenido en toda la instalación |
| «Inactiva» | La configuración de arranque desactiva la medición, o se acaba de [volver a activar](stop-measurement.md#reanudar-la-medicion) y el nodo todavía no ha empezado |

Los demás nodos aparecen con «Mide» si en los últimos cinco minutos han dejado constancia en la base de datos de que miden,
aunque no guarden lo medido. Por eso, cuando uno deja de medir, sigue con «Mide» entre cinco y seis minutos más. Después pasa
a «Sin medir desde las» y la hora, sin indicar el motivo, aunque la medición se haya [detenido](stop-measurement.md) a
propósito.

## Si guarda lo que mide

Un nodo con el **Almacenamiento** en «Desactivado» está midiendo, pero no guarda nada. Si no mide, en esa columna sale «—».

El número de series que guarda un nodo tiene un límite. Las que lo superan se miden, pero no se guardan, y **Descartadas por
límite** indica cuántas son.

Después de [cambiar la política](change-policy.md), la columna **Política** puede mostrar durante un minuto y medio, como
mucho, «No ha aplicado todavía la revisión 3 de la política», aunque el nodo ya la esté aplicando.
