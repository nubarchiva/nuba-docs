---
audience: operator
type: area
tags:
  - Mantener la instalación
---

# Métricas

Las métricas están en **Administración**, apartado **Sistema**, **Métricas**. Cada nodo mide por su cuenta y guarda en la base
de datos un resumen de lo suyo, así que la historia reúne lo de todos. En cambio, los valores de ahora son solo los del nodo que
te sirve la página, el que tiene la etiqueta **Este nodo** en el [**Estado**](node-status.md). De los demás solo se sabe lo que
van anotando en la base de datos.

Qué se guarda de cada medida, con qué detalle y durante cuánto tiempo depende de la [política de
almacenamiento](read-policy.md). Por defecto se guarda un resumen por minuto, que se conserva 7 días, y otro por horas, que se
conserva 90, aunque algunas medidas tienen sus propias reglas. La política se puede [cambiar desde la
aplicación](change-policy.md), sin reiniciar, para toda la instalación o solo para algunas medidas.

La historia de una medida está en su ficha, a la que se llega [desde **Medidas**](find-measure.md). Allí se ve [en una gráfica y
en una tabla](read-history.md), y se puede [descargar](download-csv.md). Donde no hay datos, la tabla indica [el
motivo](read-gap.md).

La medición se puede [detener](stop-measurement.md) en un nodo o en toda la instalación. Lo que no se mide mientras tanto no se
puede recuperar después.

## Tareas

Para ver las métricas hace falta el permiso para ver la información del sistema. Para detener la medición y para ver o cambiar la
política se necesita, además, el permiso para cambiarla; sin él no aparecen **Política** ni **Detener la medición**. Si no se han
personalizado los permisos, los dos los tiene el rol **Administrador**.

- [Comprobar si cada nodo mide y guarda](node-status.md)
- [Detener y reanudar la medición](stop-measurement.md)
- [Ver qué política de almacenamiento rige](read-policy.md)
- [Cambiar la política de almacenamiento](change-policy.md)
- [Encontrar una medida](find-measure.md)
- [Ver la historia de una medida](read-history.md)
- [Saber por qué falta un periodo](read-gap.md)
- [Descargar los datos de una medida](download-csv.md)
