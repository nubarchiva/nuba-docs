---
audience: operator
type: task
tags:
  - Mantener la instalación
---

# Descargar los datos de una medida

**Descargar CSV** está debajo de la gráfica de la [historia de la medida](read-history.md). El fichero lleva los datos del
intervalo, los nodos, la resolución y las series que hayas elegido ahí.

El fichero sigue el RFC 4180, en UTF-8, con la coma como separador y el punto para los decimales. Las horas están en UTC y en
formato ISO 8601, así que pueden no coincidir con las que ves en la pantalla.

Cada fila es un periodo guardado o un tramo sin datos, con estas columnas:

| Columna | Qué contiene |
|---|---|
| `row` | `summary` en un periodo guardado y `gap` en un tramo sin datos |
| `reason` | El código del [motivo](read-gap.md) por el que faltan los datos. En esas filas, los valores van vacíos |
| `node_id` | El nodo. Vacío si los nodos están sumados |
| `resolution`, `period_start`, `period_minutes` | La resolución, el comienzo del periodo y los minutos que dura |
| `metric`, `tags`, `kind`, `base_unit` | El nombre de la medida, las etiquetas de la serie, el tipo y la unidad |
| `sample_count`, `total`, `min`, `max`, `mean`, `last` | Los valores del periodo |
| `episode` | Si el periodo empieza, sigue o cierra un episodio |
