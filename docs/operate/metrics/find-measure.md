---
audience: operator
type: task
tags:
  - Mantener la instalación
---

# Encontrar una medida

En **Medidas** puedes buscar una medida por su descripción o por su nombre técnico, que es el que aparece en el log. También
se puede filtrar por una etiqueta, con la forma `clave=valor`.

![El catálogo de Medidas con «hilos» en Buscar: las tres medidas de hilos de la Máquina virtual de Java, con su tipo, sus series y qué se hace con ellas.](../../assets/screenshots/es/metrics/find-measure/catalog.png){ width="638" }

El número de series y el **Valor ahora** son solo los de **Este nodo**. Al pulsar la frase de **Qué se hace** aparece la
regla de la [política](read-policy.md) de la que sale cada valor.

La ficha de la medida, con [su historia](read-history.md) y sus series, se abre al pulsar su descripción. Desde ella también
se puede [cambiar su política](change-policy.md), si tienes permiso.
