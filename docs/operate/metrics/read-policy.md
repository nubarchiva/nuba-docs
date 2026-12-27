---
audience: operator
type: task
tags:
  - Mantener la instalación
---

# Ver qué política de almacenamiento rige

La **Política** reúne reglas de tres orígenes: los **Valores del producto**; los **Ajustes del cliente**, que se entregan con
una instalación personalizada, y los **Cambios de esta instalación**, los únicos que se hacen [desde la propia
aplicación](change-policy.md).

Una regla puede ser para toda la instalación, para un grupo de medidas, para una medida o para una de sus series, y siempre
se aplica la más concreta. El origen solo cuenta entre dos reglas igual de concretas: un cambio de esta instalación prevalece
sobre un ajuste del cliente, y un ajuste del cliente, sobre un valor del producto. Esto se decide valor a valor, así que una
medida puede tomar de una regla el detalle con que se guarda y de otra los días que se conserva.

El resultado para una medida concreta está [en **Medidas**](find-measure.md): al pulsar la frase de **Qué se hace** aparece
cada valor con la regla de la que sale.

El filtro **Capa** sirve para ver solo las reglas de uno de los orígenes. La regla general está en el grupo **Toda la
instalación** de los valores del producto.

## Quién la ha cambiado

Cada cambio que se guarda o se quita crea una revisión. Todas están, con su autor y su fecha, en **Historial de cambios**,
también las de los cambios que ya se han quitado.
