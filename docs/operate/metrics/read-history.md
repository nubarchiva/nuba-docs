---
audience: operator
type: task
tags:
  - Mantener la instalación
---

# Ver la historia de una medida

La **Historia** de la ficha muestra lo que se guardó de una medida en el intervalo que eliges, con los nodos sumados o
cada uno por separado. Lo muestra en una gráfica y en una tabla.

Abre la ficha de la medida ([Encontrar una medida](find-measure.md)). La historia va debajo de **Qué se hace con
ella**.

## Elegir el intervalo y los nodos

1. En **Cuándo**, elige **Última hora**, **24 h**, **7 días**, **30 días**, **Un día** o **Personalizado**.
2. En **Nodo**, deja **Todos** o marca los nodos que quieras ver.
3. En **Nodos**, elige **Sumados** para ver los nodos juntos o **Por separado** para ver cada nodo en su línea.
4. En **Resolución**, deja **Automática** o elige **Por minuto** o **Por horas**.

![Los controles de la historia: Cuándo, con Última hora elegida, Nodo, Nodos, Resolución y Estadístico.](../../assets/screenshots/es/metrics/read-history/controls.png){ width="638" }

La historia se vuelve a leer con cada elección. Con **Un día**, eliges el día en **Día** o pasas de uno a otro con
**Día anterior** y **Día siguiente**. Con **Personalizado**, escribes **Desde** y **Hasta** y pulsas **Aplicar**.

## Leer la gráfica

Con una sola línea, el dibujo depende del tipo de la medida, que la ficha dice junto a su nombre técnico:

- Un indicador, como «Hilos vivos de la JVM», se dibuja como su media, con una banda del mínimo al máximo.
- Un contador se dibuja en barras, con el total de cada periodo.
- Una duración se dibuja en dos gráficas. Arriba van **Máximo** y **Media**, y abajo, el **Recuento** en barras.

Con varias líneas, por ejemplo una por serie o una por nodo, cada línea se dibuja con el valor que eliges en
**Estadístico**.

1. Pasa el puntero por la gráfica. Debajo, la leyenda da el **Instante** y el valor de cada línea en él.
2. Para ampliar un tramo, arrastra sobre la gráfica de un extremo a otro del tramo. Con dos gráficas, las dos se
   amplían a la vez.
3. Para volver al intervalo entero, pulsa **Ver todo el intervalo** o haz doble clic sobre la gráfica.
4. Para ocultar una línea, pulsa su nombre en la leyenda. Vuelve a pulsarlo para que aparezca otra vez.

Ampliar un tramo no cambia el intervalo de la historia, ni la tabla, ni lo que descargas.

Un periodo sin datos es un hueco que la línea no cruza, y su valor sale como «—». Si en todo el intervalo no hay nada
guardado, en lugar de la gráfica sale un aviso con el motivo.

## Leer los datos

Para ver los números, despliega **Ver los datos**. La tabla tiene una fila por periodo. Con una sola línea, sus
columnas son los valores del periodo, como **mínimo**, **máximo**, **media** y **último** en un indicador. Con varias
líneas, cada línea va en una columna con el valor que eliges en **Estadístico**. Los periodos sin datos van en una
fila con su motivo ([Saber por qué falta un periodo](read-gap.md)).

## Elegir las series

Una medida con etiquetas tiene varias series, como `class=identified` y `class=preferred`. La historia lleva como
mucho 5 líneas, una por serie. Con **Por separado**, cada serie ocupa una línea por nodo. Si quedan líneas fuera, un
aviso lo dice.

Para ver otras series, ve a **Series**, al final de la ficha, y marca **En la historia** en las que quieras. Si la
medida tiene muchas, filtra antes la lista por el valor de sus etiquetas.
