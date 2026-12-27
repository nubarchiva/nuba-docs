---
audience: operator
type: task
tags:
  - Mantener la instalación
---

# Ver la historia de una medida

La **Historia** está en la [ficha de la medida](find-measure.md). Muestra lo que se ha guardado en el intervalo que elijas, en una
gráfica y, al desplegar **Ver los datos**, en una tabla.

## Elegir qué se muestra

En **Nodo** se eligen los nodos, y en **Nodos**, si se ven **Sumados** o **Por separado**, cada uno con su línea.

![Los controles de la historia: Cuándo, con Última hora elegida, Nodo, Nodos, Resolución y Estadístico.](../../assets/screenshots/es/metrics/read-history/controls.png){ width="638" }

Una medida con etiquetas tiene varias series, como `class=identified` y `class=preferred`, y cada una es una línea. Con los nodos
**Por separado**, cada serie tiene una línea por nodo. La historia muestra 5 líneas como mucho, y avisa si alguna se queda fuera.
Para elegir las series, marca **En la historia** en la tabla **Series**, al final de la ficha.

## Leer la gráfica

Cuando hay una sola línea, la gráfica depende del tipo de la medida, que está junto a su nombre técnico:

| Tipo | Qué se dibuja |
|---|---|
| Indicador | La media, con una banda del mínimo al máximo |
| Contador | El total de cada periodo, en barras |
| Duración | El máximo y la media arriba, y el recuento en barras abajo |

Cuando hay varias, todas se dibujan con el valor elegido en **Estadístico**, que es también el que tienen en la tabla.

Para ampliar un tramo, arrastra sobre la gráfica de un extremo a otro. **Ver todo el intervalo**, o un doble clic, la devuelve a
su tamaño. La ampliación no cambia la tabla ni [lo que se descarga](download-csv.md). Las líneas se ocultan y se vuelven a mostrar
al pulsar su nombre en la leyenda.

Los periodos sin datos quedan como un hueco en la línea, y su valor sale como «—». El motivo de cada uno [está en la
tabla](read-gap.md).
