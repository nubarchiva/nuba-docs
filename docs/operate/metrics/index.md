---
audience: operator
type: area
tags:
  - Mantener la instalación
---

# Métricas

Las métricas están en **Administración**, apartado **Sistema**, **Métricas**. La medición viene desactivada. Para activarla,
pulsa **Volver a activar la medición** en el aviso que muestran todas las páginas de métricas, si tienes [permiso para
cambiar la política](#tareas), o cambia `nuba.metrics.enabled` a `true` en **Variables de configuración**. Cada nodo empieza
a medir en menos de un minuto, sin reiniciar. Si la configuración de arranque de la instalación ya establece si se mide o no,
hay que cambiarla ahí y reiniciar la aplicación.

Cada nodo guarda sus datos en la base de datos, y la historia de una medida reúne los de todos. En cambio, el valor actual es
solo el del nodo que te ha servido la página, que aparece como **Este nodo** en el [**Estado**](node-status.md). De los demás
solo se conoce lo que ya han guardado.

Por defecto se guarda un resumen por minuto, que se conserva 7 días, y otro por horas, que se conserva 90, aunque algunas
medidas tienen sus propias reglas. El conjunto de esas reglas es la [política de almacenamiento](read-policy.md). La política
se puede [cambiar desde la aplicación](change-policy.md), sin reiniciar, para toda la instalación o solo para algunas
medidas.

La [ficha de cada medida](find-measure.md) contiene [su historia](read-history.md), que se puede
[descargar](download-csv.md), y [el motivo](read-gap.md) por el que falta algún periodo.

La medición se puede [detener](stop-measurement.md) en un nodo o en toda la instalación. Lo que no se mide mientras tanto no
se puede recuperar después.

## Tareas

Para ver las métricas hace falta el permiso para ver la información del sistema. Para detener la medición y para ver o
cambiar la política se necesita, además, el permiso para cambiarla; sin él no aparecen **Política** ni **Detener la
medición**. Si no se han personalizado los permisos, los dos los tiene el rol **Administrador**.

- [Comprobar si cada nodo mide y guarda](node-status.md)
- [Detener y reanudar la medición](stop-measurement.md)
- [Ver qué política de almacenamiento rige](read-policy.md)
- [Cambiar la política de almacenamiento](change-policy.md)
- [Encontrar una medida](find-measure.md)
- [Ver la historia de una medida](read-history.md)
- [Saber por qué falta un periodo](read-gap.md)
- [Descargar los datos de una medida](download-csv.md)
