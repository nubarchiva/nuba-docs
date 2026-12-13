---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Ver los ficheros sin miniatura nueva

Al terminar una regeneración de miniaturas, puedes ver de qué ficheros no se ha podido generar, con su carpeta, el
problema y qué hacer, y descargar la lista.

1. Abre la lista: pulsa **Ver los ficheros sin miniatura nueva** en la franja del gestor, sea el de digitalizaciones, el
   de «Imágenes y vídeos del portal» o el de «Imágenes y vídeos de las plantillas».
2. Para tenerlos todos en un fichero CSV, que se abre con una hoja de cálculo, pulsa **Descargar el informe**.

![En el gestor, los ficheros sin miniatura nueva, con su carpeta, su nombre, el problema y qué hacer, y el botón Descargar el informe.](../../assets/screenshots/es/regenerar-miniaturas/informe.png){ width="638" }

Con **También las que ya existen** salen además las que no se han podido rehacer y las que no se han tocado, por
haberse [asignado a mano](change-file-thumbnail.md) o no haberlas generado la aplicación. Si por ejemplo un PDF está dañado, te pide que lo abras y
lo sustituyas por una copia correcta, y si falta un programa en el servidor, te dice cuál hay que instalar.

La lista muestra los cien primeros. En el fichero, una celda que empieza por «=», «+», «-» o «@» lleva un apóstrofo
delante, para que la hoja de cálculo no la tome por una fórmula. Si pasan de cien mil, el informe guarda los primeros y
la lista lo avisa.

De los ficheros que comparten miniatura sale uno solo, el que tiene preferencia para generarla. El resultado y el informe
son los de la última regeneración, y se pierden al parar la aplicación. Para verlos otra vez, vuelve a lanzarla.

## Carpetas y contenido que no se pueden abrir

Si alguna carpeta del almacén no se ha podido abrir, la regeneración sigue con las demás y el resultado dice cuántas son.
Sus digitalizaciones no se han revisado: avisa a quien administra el servidor.

Si dentro de una carpeta hay algo que no se puede abrir, como un enlace a un fichero que ya no existe o un enlace que
lleva a sí mismo, a la carpeta donde está o a una que la contiene, la regeneración revisa el resto de esa carpeta. El
resultado dice cuántos son, y la lista y el informe los nombran con su carpeta y el motivo. Pide a quien administra el
servidor que los revise.
