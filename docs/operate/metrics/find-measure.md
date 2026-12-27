---
audience: operator
type: task
tags:
  - Mantener la instalación
---

# Encontrar una medida

En **Medidas** puedes buscar una medida por su descripción o por su nombre técnico, que es el que aparece en el log. También se
puede filtrar por una etiqueta, con la forma `clave=valor`.

![El catálogo de Medidas con «hilos» en Buscar: las tres medidas de hilos de la Máquina virtual de Java, con su tipo, sus series y qué se hace con ellas.](../../assets/screenshots/es/metrics/find-measure/catalog.png){ width="638" }

El número de series y el valor de ahora son solo los del nodo que te sirve la página. La columna **Qué se hace** resume la
[política](read-policy.md) de la medida y, al pulsar la frase, aparece la regla de la que sale cada valor.

Al pulsar la descripción se abre la ficha de la medida, con [su historia](read-history.md) y sus series. Desde ahí también se
puede [cambiar su política](change-policy.md), con **Cambiar qué se hace con ella**, si tienes permiso.
