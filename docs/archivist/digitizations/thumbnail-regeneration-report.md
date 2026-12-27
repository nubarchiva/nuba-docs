---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Ver los ficheros sin miniatura nueva

Cuando termina una regeneración de miniaturas y alguna no se ha podido generar, **Ver los ficheros sin miniatura nueva**, en
la franja del gestor, muestra esos ficheros con su carpeta, el problema y qué hacer. La lista se limita a los cien primeros.
**Descargar el informe** guarda hasta cien mil en un fichero CSV.

![En el gestor, los ficheros sin miniatura nueva, con su carpeta, su nombre, el problema y qué hacer, y el botón Descargar el informe.](../../assets/screenshots/es/regenerar-miniaturas/informe.png){ width="614" }

Si la regeneración se hizo con **También las que ya existen**, incluye además las miniaturas que no se han podido rehacer y
las que no se han tocado, por haberse [asignado a mano](change-file-thumbnail.md) o no haberlas generado nubarchiva. De los
ficheros que [comparten miniatura](regenerate-thumbnails.md#los-ficheros-que-comparten-miniatura) aparece solo uno.

La lista y el informe son siempre los de la última regeneración, y se pierden si la aplicación se reinicia.

## Carpetas y contenido que no se pueden abrir

Si una carpeta del almacén no se puede abrir, sus ficheros se quedan sin revisar y no aparecen en la lista. El resultado solo
indica cuántas carpetas son; cuáles, está en el log de la aplicación.

Si la carpeta se abre, pero tiene un enlace a un fichero que ya no existe u otro elemento que no se puede leer, se revisa
todo lo demás. Ese elemento aparece en la lista y en el informe, con el motivo.

Los dos problemas los tiene que resolver quien administra el servidor.
