---
audience: operator
type: task
tags:
  - Mantener la instalación
---

# Ver qué política de almacenamiento rige

La **Política** reúne reglas de tres orígenes. Los **Valores del producto** son los que trae nubarchiva en cualquier instalación.
Los **Ajustes del cliente** son los de una instalación personalizada: se entregan con la aplicación y no se cambian desde esta
pantalla. Los **Cambios de esta instalación** son los que se han hecho [desde la propia aplicación](change-policy.md).

Una regla puede ser para toda la instalación, para un grupo de medidas, para una medida o para una de sus series, y siempre rige
la más concreta. El origen solo cuenta entre dos reglas igual de concretas: un cambio de esta instalación prevalece sobre un
ajuste del cliente, y un ajuste del cliente, sobre un valor del producto. Esto se decide valor a valor, así que una medida puede
tomar de una regla el detalle con que se guarda y de otra los días que se conserva.

El resultado para una medida concreta está [en **Medidas**](find-measure.md): al pulsar la frase de **Qué se hace** aparece cada
valor con la regla de la que sale.

Entre los valores del producto, el grupo **Toda la instalación** tiene la regla general, y los demás, como **cache** o **jvm**,
las de algunas medidas. Con el filtro **Capa** se eligen los orígenes que se muestran.

## Quién la ha cambiado

Cada cambio que se guarda o se quita crea una revisión. La que rige está al principio de la página, y todas, con su autor y su
fecha, en **Historial de cambios**. Los cambios que se han quitado ya no rigen, pero siguen en el historial. Si nadie ha cambiado
nada, no hay ninguna revisión.
