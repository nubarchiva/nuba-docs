---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Cambiar varias descripciones a la vez

Esta opción viene desactivada. La activa un administrador en **Variables de configuración**, con
`opac.web.massMods.enabled` a `true`.

Las descripciones se cambian desde los resultados de búsqueda, en **Más acciones** (⋮), con **Realizar modificaciones sobre
los resultados obtenidos ...**. Se cambian todas las de la búsqueda. Si solo quieres cambiar algunas, márcalas antes de entrar.

Si añades varias acciones, se aplican en el orden en que las pongas, cada una sobre el resultado de la anterior.

Los cambios no se pueden deshacer ni parar. Una vez en marcha, siguen aunque salgas de la pantalla.

## Operaciones

- **Sustituir** sale en los campos que se eligen de una lista, y **Sustituir Texto**, en los que se escriben. La segunda distingue
  mayúsculas y tildes.
- **Convertir rango abierto de fechas en fecha única** deja como única la fecha que haya, sea la de principio o la de final.
  Si tiene las dos, no cambia.
- **Cambiar a mayúsculas la primera palabra** no la pone entera en mayúsculas, solo su letra inicial.
- **Añadir ceros por la izquierda** pide la longitud total, no cuántos ceros se añaden: con un 5, `12` y `0012` pasan a ser
  `00012`.
