---
audience: operator
type: task
tags:
  - Mantener la instalación
---

# Comprobar si cada nodo mide y guarda

En el **Estado**, la página con la que se abre **Métricas**, hay una fila por cada nodo que ha medido en las últimas 24 horas. Un nodo
que empieza a medir aparece al minuto siguiente. La página no se actualiza sola, sino al pulsar **Actualizar**.

![La tabla Nodos de la instalación, con Este nodo midiendo cada 30 s y el almacenamiento Activo.](../../assets/screenshots/es/metrics/node-status/nodes.png){ width="498" }

## Si el nodo mide

La columna **Medición** de **Este nodo** indica cómo está en ese momento. Cuando no mide, puede ser por tres motivos:

| Medición | Por qué no mide |
|---|---|
| «En pausa» | Se ha detenido solo en este nodo, hasta el próximo reinicio |
| «Desactivada» | Se ha detenido en toda la instalación |
| «Apagada» | La medición no está activa en la configuración |

Los demás nodos aparecen con «Mide» si han anotado algo en la base de datos en los últimos cinco minutos. Por eso, cuando uno
deja de medir, sigue con «Mide» entre cinco y seis minutos más. Después pasa a «Sin medir desde las» y la hora, sin
indicar el motivo, aunque la medición se haya [detenido](stop-measurement.md) a propósito.

## Si guarda lo que mide

Un nodo con el **Almacenamiento** en «Apagado» está midiendo, pero no guarda nada. Si no mide, en esa columna sale «—».

Cada nodo guarda un número máximo de series. Las que pasan de ese máximo se miden y no se guardan, y **Descartadas por límite**
indica cuántas son.

Después de [cambiar la política](change-policy.md), cada nodo empieza a aplicarla en menos de 30 segundos, pero la columna
**Política** no lo recoge hasta que acaba ese minuto. Mientras tanto muestra «No ha aplicado todavía la revisión 3 de la
política», como mucho durante un minuto y medio.
