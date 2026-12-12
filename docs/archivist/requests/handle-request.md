---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Atender una solicitud

Al atender un préstamo, cada documento que prestas pasa a **Préstamos** con su fecha límite de devolución, y la
solicitud queda cerrada como **Resuelta** o **Rechazada** cuando terminas.

## Prestar un documento

1. En el menú, pulsa **Solicitudes**. Pasa el puntero por la fila de la solicitud y pulsa **Editar**.
2. En la tabla **Documentos:**, pasa el puntero por la fila del documento y pulsa **Editar**. Se abre **Gestión de
   documentos**.
3. En **Estado:**, elige **Prestado**.
4. Revisa las fechas. **Fecha de prestamo:** trae la de hoy y **Fecha límite de devolución:**, la de
   hoy más el plazo de devolución, que de serie es de 30 días naturales. El plazo se puede configurar para otro número
   de días.
5. Pulsa **Aceptar**. El documento queda **Prestado el** y la fecha.
6. Repite los pasos 2 a 5 con cada documento que prestas y pulsa **Guardar**.

Al prestar el primer documento de una solicitud **Enviada**, su **Estado:** pasa solo a **Aceptada**. Los documentos
prestados ya están en [Préstamos](view-loans.md), con la fecha del préstamo y la fecha límite.

## Cerrar la solicitud

Cuando ya has atendido lo que vas a atender, abre la solicitud, elige en **Estado:** cómo queda y pulsa **Guardar**:

- **Resuelta**, si la has atendido.
- **Rechazada**, si no la vas a atender.

En los dos casos, los documentos que siguen **Sin atender** se rechazan al guardar.

Si al elegir el estado hay documentos que se van a rechazar, se abre **Cambio de estado de documentos** con el aviso,
por ejemplo «Cuando guarde la solicitud, los documentos que estén sin atender serán rechazados.». Pulsa **Cerrar** y
después **Guardar**. Debajo del estado sale **Fecha de resolución:**, con la de hoy.

Una solicitud cerrada sale de la lista sin filtro. Para verla, pulsa **Mostrar filtro**, marca **Resuelta** o
**Rechazada** en **Estado solicitud:** y pulsa **Filtrar búsqueda**.

Cerrar la solicitud no devuelve los documentos prestados, tanto si queda **Resuelta** como si queda **Rechazada**.
Cada préstamo sigue en **Préstamos** como **Prestado** hasta que [registras su devolución](register-return.md).
