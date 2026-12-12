---
type: news
hide:
  - navigation
  - toc
---

# Novedades del portal de difusión

Lo que cambia en cada versión del portal de difusión para quien edita sus páginas y para quien las visita, de la más
reciente a la más antigua. Lo que cambia en el resto de nubarchiva está en [Novedades](index.md).

<!-- versions:begin -->

Ir a una versión:

- **2026**: [1.1.6](#1.1.6)

<!-- versions:end -->

## 1.1.6 · 3 de diciembre de 2026 { #1.1.6 }

### Añadido

#### Plantillas

- Cada plantilla de página guarda la página de la que toma su contenido. «Plantillas de página» avisa si esa página ha
  cambiado o ya no existe y ofrece «Actualizar desde la página»; el editor ofrece «Actualizar la plantilla «…»» en «Más
  acciones», y la biblioteca marca la página con «Origen de plantilla».
- «Ver» una plantilla antes de elegirla: en «Nueva página», junto a cada plantilla de «Empezar con», y en «Plantillas
  de página» abre en otra pestaña cómo queda la página con el contenido de la plantilla, también para quien no la
  mantiene. En «Páginas del portal», «Más acciones» de cada página ofrece «Vista previa».

#### Imágenes y vídeos

- «Imágenes y vídeos del portal» enseña el espacio que ocupan y, con cuota, avisa al acercarse a ella. Al subir desde
  esa pantalla o desde el editor, dice antes de enviar si un fichero no cabe y, si la subida se rechaza por falta de
  espacio, dice si es la cuota o el servidor y qué hacer.

### Cambiado

#### Editor de páginas

- En el editor, cada elemento se llama por lo que es, como «Añadir colección», también en las tarjetas, lo que falta,
  los avisos y el historial. Uno sin título se llama «Colección sin título» y, desde el segundo, «Colección sin título
  2». Una lista sin elegir dice «Sin elegir», y el panel no repite el tipo del bloque.
- En el editor y en la biblioteca, los diálogos llevan «Cancelar» a la izquierda y la acción a la derecha, con su
  nombre: «Publicar igualmente», «Quitar bloque», «Borrar página» o «Guardar igualmente». El panel de propiedades cabe
  en la ventana, también en un portátil, y al desplazar lo que no cabe, su cabecera no tapa nada.
- En el editor, quitar un bloque, una sección, una fila, una columna o un elemento con contenido pregunta antes y
  dice cómo se recupera: descartando los cambios sin publicar o desde el historial. Lo vacío se quita sin preguntar.
  Quitar una sección, una fila o una columna quita también sus bloques. La acción se llama «Quitar».
- En el editor, las listas de las opciones de un bloque, como los tipos de contenido de la caja de búsqueda, se editan
  con tarjetas, como las colecciones: nombre, dato corto y lo que falta, con subir, bajar y quitar. El formulario de una
  tarjeta ocupa el panel hasta «← Volver».
- En el editor, el panel de propiedades deja siempre a la vista el nombre del bloque y el botón de cerrar, mide el alto
  de la ventana y no lleva pestañas si el bloque no tiene elementos. Los grupos de opciones van sin caja.
- En el editor, cada casilla lleva su nombre al lado, y un lector de pantalla dice el nombre de cada campo del panel,
  también en las propiedades de la página.
- En el editor, los botones que quitan o mueven cada elemento de una lista del panel salen al pasar el ratón o llegar
  con el teclado; en una pantalla táctil están siempre a la vista.
- El editor ocupa todo el ancho de la ventana, y desde 1366 píxeles de ancho el panel de propiedades queda al lado de la
  página, no encima. Las demás pantallas del portal conservan su ancho.
- «Publicar» avisa antes si la página usa una imagen, un vídeo o un fichero que ya no está, con cada bloque y campo, y
  ofrece «Publicar igualmente» o «Volver».
- En el editor del portal, un dato que falta ya no impide guardar: se guarda y se marca donde está, y un resumen encima
  de las pestañas lleva a cada campo. «Publicar» avisa antes de lo que falta. Un valor que no vale, como un número
  fuera de rango, sigue sin guardarse y el campo conserva lo escrito.
- En el editor del portal, los elementos de un bloque también se guardan solos: cada dato al cambiarlo, y añadir,
  quitar o mover uno al pulsarlo. El formulario de un elemento ya no tiene botones de guardar ni de cancelar, y
  «← Volver» o cerrar el panel no pierden nada. El indicador lo dice en cada cambio.
- En el editor del portal, un aviso con botón, como «Deshacer la publicación», se queda hasta cerrarlo; el que solo
  informa se cierra solo. Si la página cambió en otra edición, el aviso lleva «Recargar», que trae lo guardado y conserva
  lo escrito en lo que no cambió. Salen abajo a la izquierda, sin tapar el panel.

#### Páginas del portal

- Las entradas del portal salen juntas en el apartado «Portal de difusión» de la administración, y no en «General»:
  «Páginas del portal», antes «Portal de Difusión», «Plantillas de página» e «Imágenes y vídeos del portal».
- Importar una página se llama importar en el menú, en el diálogo y en sus botones, «Revisar el archivo» e «Importar».

#### Bloques

- En el catálogo de bloques, la «Cuadrícula de elementos» pasa a llamarse «Cuadrícula de imágenes», y el «Carrusel de
  elementos», «Carrusel de varias imágenes».

### Corregido

#### Editor de páginas

- En el editor, un campo de imagen con una ficha que ya no está en el catálogo no enseña su referencia técnica.
- En el editor, tras el aviso de un elemento ya guardado al que le falta un dato, «Publicar» no dice que en ese bloque
  queda algo sin guardar mientras no se edite el elemento.

#### Páginas del portal

- «Descargar» en la tarjeta de una página, «Descargar YAML» en el editor y «Descargar todo como ZIP» dan la versión más
  reciente, también de una página sin publicar o con cambios sin publicar, que antes daban la publicada o un fichero
  vacío. Si la página ya no existe, avisan y no descargan.

#### Bloques

- Si un bloque de una página del portal no se puede mostrar, la página se ve sin él; antes, según el fallo, daba un error
  de la aplicación. En la vista previa y en «Visual», quien edita ve en su lugar un aviso que lo dice.
- Con dos bloques «Fondos y colecciones» que amplían sus imágenes en la misma página, cada uno abre su propio visor con sus
  imágenes y su título. Antes solo lo abría el primero, y el segundo no hacía nada.
- En «Fondos y colecciones», el título siempre visible va en una franja al pie de la portada, que antes quedaba tapada,
  y sin ratón cada tarjeta lleva su título en una franja al pie.
- Las flechas, los puntos y los textos de los carruseles y de la tira de imágenes se distinguen sobre cualquier foto, sin
  tocar estilos.
- El título de la caja de búsqueda y su enlace a la búsqueda avanzada se leen sobre la imagen de fondo, y sin estilos
  propios la caja tiene un alto mínimo.
- En «Fondos y colecciones» con «Ver sus imágenes ampliadas», una tarjeta sin imágenes no ofrece «Abrir galería». Con el
  pie de foto abajo, queda por encima del número de imagen y del botón de reproducir, que se ve entero.
- Al ampliar las imágenes de una colección sin miniaturas, el pie y el enlace a la ficha son los de la imagen que se ve.
- En un móvil, el pie de las imágenes ampliadas de una colección, arriba, no queda debajo del botón de ampliar.
- En un móvil, los menús que abren los filtros de la búsqueda avanzada en la caja de búsqueda se leen. En la experta, el
  botón que quita un campo se ve sin pasar el ratón.
- En la caja de búsqueda, la «×» que cierra la búsqueda abierta se ve sobre cualquier foto.
- «Ver sus imágenes ampliadas» de «Fondos y colecciones» funciona aunque delante, en la misma página, haya otro bloque
  de este tipo que no amplía sus imágenes.
- Al ampliar una imagen de la galería, las flechas se distinguen sobre cualquier foto.
- En la cuadrícula y el mosaico sin imágenes, el título se ve aunque «Mostrar los títulos» esté desactivado, y el
  elemento que no tiene título no aparece. En el mosaico, además, el título lleva a su enlace.
- En el texto enriquecido se ven la línea de separación, la barra de una cita y el fondo del código.
- Lo que está mal en una página se dice en castellano, con el bloque y el campo si es de uno, al importar, en «Editar
  YAML», al crear, duplicar y guardar, y si un error impide publicar.
