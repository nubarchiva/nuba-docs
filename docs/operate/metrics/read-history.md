---
audience: operator
type: task
tags:
  - Mantener la instalación
---

# Ver la historia de una medida

La **Historia** está en la [ficha de la medida](find-measure.md). Lo guardado en el intervalo que elijas se ve en una gráfica
y, al desplegar **Ver los datos**, en una tabla.

## Elegir qué se muestra

Si eliges varios nodos, sus datos se pueden ver **Sumados** o **Por separado**, cada uno con su línea.

![Los controles de la historia: Cuándo, con Última hora elegida, Nodo, Nodos, Resolución y Estadístico.](../../assets/screenshots/es/metrics/read-history/controls.png){ width="638" }

Una medida con etiquetas tiene varias series, como `class=identified` y `class=preferred`, y cada una es una línea, o una por
nodo si los ves **Por separado**. La historia muestra 5 líneas como mucho, y avisa si alguna se queda fuera. Para elegir las
series, marca **En la historia** en la tabla **Series**, al final de la ficha.

## Leer la gráfica

Cuando hay una sola línea, la gráfica depende del tipo de la medida, que está junto a su nombre técnico:

| Tipo | Qué se dibuja |
|---|---|
| Indicador | La media, con una banda del mínimo al máximo |
| Contador | El total de cada periodo, en barras |
| Duración | El máximo y la media arriba, y el recuento en barras abajo |

Cuando hay varias, la gráfica y la tabla muestran solo el valor elegido en **Estadístico**.

Para ampliar un tramo, arrastra sobre la gráfica de un extremo a otro. Con **Ver todo el intervalo**, o con un doble clic, se
vuelve a ver entero. La ampliación no cambia la tabla ni [lo que se descarga](download-csv.md).

Un hueco en la línea es un periodo sin datos, y [su motivo está en la tabla](read-gap.md).
