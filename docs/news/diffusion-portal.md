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

- **2026**: [1.1.8](#1.1.8) · [1.1.7](#1.1.7) · [1.1.6](#1.1.6)

<!-- versions:end -->

## 1.1.8 · 17 de diciembre de 2026 { #1.1.8 }

### Añadido

#### Editor de páginas

- Al publicar, «Revisa la página antes de publicarla» avisa también de los enlaces a páginas que no están publicadas o
  a direcciones en las que no hay ninguna página.

#### Páginas del portal

- Una página puede ir dentro de otra, y entonces su dirección empieza por la de esa otra, como `/galerias/fotografos`.
  Se crea con «Añadir página dentro», en «Más acciones» de la página que la va a contener, en la lista o en el editor.
- Los visitantes ven en la miga de una página las páginas que la contienen, con su enlace.
- Una página se puede cambiar de sitio con «Mover o cambiar la dirección…», en «Más acciones» y en «Propiedades de la
  página». Las que tiene dentro se mueven con ella, los enlaces que llevan a ellas se corrigen solos y la dirección
  anterior sigue llevando a la nueva. Antes de moverla se muestra qué va a cambiar. La portada no se puede mover.
- «Comprobar páginas», en el menú de arriba de «Páginas del portal», busca las páginas publicadas a las que les falta
  contenido, como una imagen que ya no está, y las que enlazan a páginas que los visitantes no pueden ver. Desde cada
  resultado se abre el editor en el bloque afectado. En la lista, las páginas a las que les falta contenido llevan la
  marca «Le falta contenido».
- Si una página usa una ficha que el catálogo no publica, «Comprobar páginas», «Le falta contenido» y el aviso al
  publicar indican que los visitantes no la ven y que hay que publicarla o elegir otra.
- En «Páginas del portal» se puede buscar por título o dirección, sin distinguir tildes ni mayúsculas, y filtrar por
  «Dentro de» y «Estado».
- «Ver las páginas de dentro», en el menú de cada página, filtra la lista por esa página. Con ese filtro puesto,
  «Nueva página» crea la página dentro de ella.

#### [Mantener la instalación](../operate/index.md)

- Si la plantilla de la aplicación no tiene miga, el portal añade la suya en todas las páginas menos en la portada, y
  empieza por ella. Para que la miga siga como antes, sin las páginas que contienen a la actual, hay que poner
  `nubarchiva.diffusion.portal.breadcrumb.ancestors=false`.

### Cambiado

#### Editor de páginas

- La página que se edita empieza más arriba, porque ya no están el título «Editor de página del portal» ni el botón
  «Páginas». Para volver a la lista se pulsa «Páginas ›», encima del nombre de la página, donde aparecen también las
  páginas que la contienen.
- «Visual» se desplaza ahora como «Lienzo»: la página se ve entera, sin una barra de desplazamiento propia.
- En «Propiedades de la página», la dirección ya no se escribe a mano. Se cambia con «Mover o cambiar la dirección…».

#### Páginas del portal

- «Páginas del portal», que antes se titulaba «Administración del Portal de Difusión», es ahora una lista con una fila
  por página, en lugar de tarjetas. Las páginas que van dentro de otra aparecen debajo de ella y se pueden plegar. El
  menú de cada página sale al pasar el ratón, y «Descargar todo como ZIP» está en el menú de arriba.
- Al eliminar una página que tiene otras dentro se eliminan todas. Al ir a hacerlo se muestra cuáles son y qué enlaces
  dejarán de funcionar, y hay que marcar una casilla para confirmarlo. La acción se llama ahora «Eliminar», y no
  «Borrar».
- «Nueva página» tiene ahora dos pasos. En el primero se elige entre una página en blanco y una plantilla, que se
  puede ver antes con «Vista previa»; en el segundo, «Dentro de», el título y la dirección, que se rellena a partir de
  los otros dos. Si no hay plantillas, se empieza por el segundo.

#### Plantillas

- En «Plantillas de página», «Ver» se llama ahora «Vista previa».
  En la guía: [Mantener las plantillas de página](../admin/diffusion-portal/maintain-templates.md).

### Eliminado

#### [Mantener la instalación](../operate/index.md)

- El portal ya no lee las páginas guardadas en la forma antigua, con los seis bloques de galería y carrusel que se
  fundieron en dos o con opciones guardadas de otra manera. Las páginas se convirtieron al instalar la 1.1.7. Si queda
  alguna, hay que convertirla con la orden de conversión de esta versión, como indica la nota de actualización. La
  orden convierte ahora también los bloques guardados con otro nombre de la galería, del carrusel, de la caja de
  búsqueda o de «Imagen con pie».

### Corregido

#### Editor de páginas

- Al pulsar un bloque o cerrar el panel de propiedades, la página se movía y se perdía de vista lo que se estaba
  viendo. Ya no se mueve.
- Al escribir en «Visual» sobre un bloque de texto claro, como «Búsqueda avanzada» sobre una imagen, el texto podía
  quedar blanco sobre blanco. Ahora se lee mientras se escribe.
- En «Visual», los bloques salían más anchos que en la página publicada y, con algunas plantillas, los que tienen poco
  contenido, como una galería de portadas, se encogían. Ahora miden lo mismo que en la página publicada.

#### Páginas del portal

- «Duplicar» no funcionaba con una página que todavía no se había publicado: avisaba de que no encontraba el fichero
  de origen. Ahora la copia, con lo que muestra el editor.
- «Nueva página» no creaba la página si el título era muy largo o no tenía letras ni cifras, y tampoco se podía
  duplicar una con un título muy largo. Ahora vale cualquier título.

#### Plantillas

- No se podía guardar una plantilla con un nombre muy largo. Ahora sí.

## 1.1.7 · 13 de diciembre de 2026 { #1.1.7 }

### Añadido

#### Editor de páginas

- Al quitar algo con contenido, aparece un aviso con «Deshacer», que lo devuelve tal como estaba. Solo vale para lo
  último que has quitado y mientras la página no haya cambiado después. El aviso se queda hasta que lo pulsas o lo
  cierras.
- En «Lienzo», el menú de una fila tiene el campo «Columnas», de 1 a 6, que reparte el ancho por igual. Si bajas el
  número, los bloques de las columnas que sobran pasan a la última que queda.
- En «Lienzo», el menú de una columna permite juntarla con la de al lado, con «Juntar con la columna de la izquierda» y
  «Juntar con la columna de la derecha». Queda una sola, con el ancho y los bloques de las dos.
- Si las columnas de una fila no llegan a ocupar los 12 de ancho que tiene, el hueco se ve en «Lienzo» como «Libre: 4 de
  12», por ejemplo, y con «Añadir columna» se crea ahí una columna de ese ancho.
- Si una fila escrita a mano en «Editar YAML» pasa de esos 12, «Lienzo» la marca con un aviso y se corrige con «Repartir
  el ancho por igual».

#### Páginas del portal

- El buscador de Administración encuentra las opciones del portal también por palabras que no están en su nombre. Con
  «portada» aparece «Páginas del portal»; con «modelos», «Plantillas de página», y con «fotos», las de imágenes y
  vídeos.

#### Bloques

- En «Fondos y colecciones» puedes elegir cuántas colecciones van en cada fila y qué forma tienen las portadas, con
  «Colecciones por fila» y «Forma de las portadas», en «Aspecto». Si ya las habías escrito a mano, se conservan como
  «Personalizada» hasta que elijas otra opción.
- En la «Caja de búsqueda», el «Valor» de un filtro depende de lo que pongas en «Buscar por»: los archivos, los niveles
  de descripción y las opciones fijas se eligen entre los que hay, y un lugar, una persona o un nivel del cuadro se
  buscan en el catálogo. Una fecha que no existe se marca.
  En la guía: [Configurar la caja de búsqueda](../admin/diffusion-portal/search-box.md).

#### Imágenes y vídeos

- «Imágenes y vídeos del portal», «Imágenes y vídeos de las plantillas» y el selector de imágenes del editor muestran la
  miniatura de cada imagen y de cada vídeo. Lo que subiste antes de esta versión no la tendrá hasta que la regeneres, y
  puedes hacerlo con un fichero, con una carpeta o con el portal entero.
- En el menú de un fichero, «Cambiar miniatura…» sustituye a «Regenerar miniatura». Permite generarla de nuevo o poner
  una imagen tuya, que se reduce si es mayor que las demás miniaturas y que ya no cambia aunque se regeneren.
- Las miniaturas cuentan en el espacio ocupado cuando se recalcula, pero no impiden subir un fichero con la cuota casi
  llena.

### Cambiado

#### Editor de páginas

- Al pulsar «Publicar», un solo diálogo, «Revisa la página antes de publicarla», reúne lo que falta y los bloques que
  conservan textos o imágenes del ejemplo, con un enlace a cada sitio. Ya no sale la banda después de publicar.
- El panel de propiedades queda al lado de la página, sin taparla, desde 1200 píxeles de ancho de ventana. Antes hacían
  falta 1366. En «Visual», la página se reduce para caber junto al panel.
- En «Lienzo», las acciones de cada sección, fila y columna están en su menú «Más acciones», que se ve entero aunque la
  columna sea estrecha. El ancho de cada columna aparece en su cabecera y se cambia desde ese menú.
- En una pantalla táctil, los botones «Más acciones» de «Lienzo» y las acciones de cada bloque están siempre a la vista.
- Una columna no puede medir menos de 2 de 12, y por eso «Dividir en dos columnas» se ofrece a partir de 4. Los anchos
  que no caben en la fila salen desactivados, con el motivo.
- El diálogo que sale al quitar algo con contenido ya no remite al historial. Indica que se recupera con «Deshacer» y,
  si la página está publicada, también descartando los cambios sin publicar.
- Las opciones con más de ocho valores se eligen en un desplegable con buscador.
- Si un elemento de «Elementos» tiene un valor que no vale, el aviso ya no lo abre. Su tarjeta indica «Valor no válido:
  …» y, al pulsarla, el campo aparece marcado con el motivo.
- En el historial de versiones, lo que quitas aparece como «Quitaste…», en lugar de «Eliminaste…».

#### Páginas del portal

- En Administración, las opciones del portal están ahora en «Difusión», junto a «Búsquedas fijas» y «Portales
  monográficos». El apartado «Portal de difusión» desaparece.

#### Bloques

- Todos los bloques tienen el mismo aspecto en el portal: el título, la separación entre los de una columna, el color de
  los enlaces, las esquinas, sin sombra, y el efecto al pasar el ratón. Los pies de foto van en una franja abajo a la
  izquierda y, en «Fondos y colecciones», el título de cada portada se ve siempre. El aspecto de antes se puede
  recuperar en «Estilo personalizado».
- «Galería ajustada», «Cuadrícula de imágenes» y «Mosaico de fotos» son ahora un solo bloque, «Galería de imágenes». Con
  «Cómo se colocan» eliges filas, cuadrícula o mosaico, y con «Tamaño de las imágenes», pequeñas, medianas o grandes, y
  puedes cambiarlo sin rehacer el bloque.
- Las galerías que ya tenías pasan al bloque nuevo al instalar la versión, con su colocación. Las ajustadas se ven
  igual. Las cuadrículas y los mosaicos toman el tamaño y el título del bloque nuevo, y muestran las imágenes aunque
  antes no lo hicieran. La cuadrícula, además, las recorta todas a la misma forma.
- En las tres colocaciones de la «Galería de imágenes», al pulsar una imagen se amplía en la misma página o se va a su
  enlace, según elijas. Ya no se piden las imágenes por fila, las columnas, el ancho y el alto de cada imagen, «Mostrar
  las imágenes», «Cargar cada imagen al mostrarla», «Estilo de la cuadrícula» ni «Accesibilidad».
- «Carrusel de cabecera», «Tira de imágenes de cabecera» y «Carrusel de varias imágenes» son ahora un solo bloque,
  «Carrusel de imágenes». Con «Cuántas se ven a la vez» eliges una a todo el ancho, varias del mismo tamaño o varias
  cada una con su forma, y puedes cambiarlo sin rehacer el bloque. Los que ya tenías pasan al bloque nuevo al instalar
  la versión, con su forma.
  En la guía: [Montar un carrusel de imágenes](../admin/diffusion-portal/carousel.md).
- En el «Carrusel de imágenes», la altura, el tamaño y el tiempo se eligen por su nombre. Una altura o un tiempo que
  hubieras escrito a mano se conservan como «Personalizada».
- Todos los carruseles tienen las mismas flechas redondas. Con una imagen a todo el ancho, los puntos van centrados
  debajo, y «Puntos sobre la imagen» los deja donde estaban.
- El carrusel de varias imágenes del mismo tamaño ya no tiene puntos ni efectos, y cuántas se ven depende de «Tamaño de
  las imágenes». Todas son apaisadas, con el título y la descripción debajo, cortados si no caben. El título se puede
  ocultar.
- Todos los carruseles se paran con el ratón encima, dejan de pasar solos cuando el visitante los usa y se manejan con
  el teclado, así que esas opciones y «Accesibilidad» ya no se piden.
- El «Texto enriquecido» se escribe como en un procesador de textos, con una barra para el estilo, la negrita, la
  cursiva, las listas y los enlaces. En «Visual» se escribe sobre la propia página.
- El «Texto enriquecido» se guarda mientras escribes: a los dos segundos de parar o, si no paras, cada veinte. Si queda
  algo sin guardar, el navegador avisa antes de cerrar o recargar la pestaña.
- Dentro de un «Texto enriquecido» se pueden poner imágenes del portal, digitalizaciones o imágenes del catálogo, con el
  botón «Imagen». Si cambias de nombre o mueves una imagen del portal, se sigue viendo, y al borrarla se avisa de que
  está en uso.
- Los títulos y subtítulos de un «Texto enriquecido» se ven en el portal en negrita y algo más grandes que el texto,
  también los que ya estaban escritos. Antes parecían un párrafo más.
- En «Fondos y colecciones», «Al pulsar la portada» se elige en cada colección, que puede abrir una página, su galería o
  nada. Antes valía para todo el bloque, y las colecciones que ya tenías siguen haciendo lo mismo.
- La galería de una colección se edita con «Editar la galería» en la parte grande del editor, con una tarjeta por
  imagen. «Ver cómo se abren» la muestra como en el portal, con lo que aún no has publicado.
- En «Fondos y colecciones», «Cómo se ve la galería» queda en seis opciones, sin píxeles ni milisegundos: el pie de
  foto, el número de imagen, las miniaturas, si pasan solas, si vuelven a la primera y dónde se abre la ficha. Lo que
  tuvieras en las demás se conserva, aunque no se vea.
- En la «Caja de búsqueda», «Tipos de contenido» y «Opciones de filtro» son ahora una sola lista, «Filtros». «Cómo elige
  el visitante» decide si salen junto al campo, en botones o en una lista debajo. Con «Sin filtros» no se ven, pero se
  conservan.
  En la guía: [Configurar la caja de búsqueda](../admin/diffusion-portal/search-box.md).
- Las opciones de la «Caja de búsqueda» están agrupadas por lo que ve el visitante y solo aparecen cuando sirven. Por
  ejemplo, la página de búsqueda avanzada se pide solo con «Ir a otra página». Para no poner ese enlace, elige «No hay
  enlace» en «Al pulsar el enlace».
- La altura de la «Caja de búsqueda» se elige en «Altura»: baja, media o alta. Si la habías escrito en «Estilo
  personalizado», se conserva como «Personalizada» hasta que elijas otra.
- En la «Caja de búsqueda» desaparecen «Nombre corto de la opción», «Mostrar los tipos de contenido» y «Mostrar la
  imagen de fondo». La imagen se quita con «Quitar».
- «Imagen con pie» pregunta primero qué pasa «Al pulsar la imagen»: «Nada», «Ampliarla en la misma página» o «Ir a una
  página». Un bloque nuevo empieza en «Nada».
- Para poner un «Vídeo» de YouTube basta con pegar su dirección, sin copiar códigos. Si una dirección no es de YouTube o
  de Vimeo, se avisa junto al campo. Un vídeo que empieza solo va siempre sin sonido, porque los navegadores no lo
  permiten de otra forma.
  En la guía: [Poner un vídeo](../admin/diffusion-portal/video.md).
- Lo que le falta a un «Texto enriquecido», una «Imagen con pie», un «Vídeo», una «Caja de búsqueda» o una colección de
  «Fondos y colecciones» se marca, pero deja guardar. En los dos últimos se indica además qué pasa sin ese dato, como
  «Sin este dato, la colección no se ve en la página.», y en «Visual» la colección lleva una marca que los visitantes no
  ven.
- En «Visual», al pulsar una parte de una galería, un carrusel, una caja de búsqueda o una colección, como el título,
  una imagen o «Ver más», se abre su opción en el panel.
- Los ajustes de «Estilo personalizado» se eligen en una lista por su nombre, como «Proporción de las portadas
  (item-aspect-ratio)», y también puedes escribir uno que no esté. La lista la tienen «Caja de búsqueda», «Fondos y
  colecciones», «Imagen con pie», «Vídeo», «Texto enriquecido» y el «Carrusel de imágenes» con una a todo el ancho.
- Las miniaturas de «Añadir bloque» de la caja de búsqueda, el carrusel de cabecera, la imagen con pie, la galería
  ajustada y el texto muestran el bloque entero, con textos y fotografías de ejemplo.

#### Imágenes y vídeos

- Si subes una imagen con el nombre de la miniatura de un fichero que ya está, como `clip.mp4.thumbnail.jpg` junto a un
  vídeo sin miniatura, se reduce cuando es mayor que las demás miniaturas, y un aviso te lo indica.

#### Plantillas

- Actualizar una plantilla desde su página pide ahora confirmación, porque no se puede deshacer. Pasa con «Actualizar
  desde la página», en «Plantillas de página», con «Actualizar la plantilla «…»», en «Más acciones» del editor, y al
  guardar «Editar» con una página elegida en «Contenido».

#### [Mantener la instalación](../operate/index.md)

- La nota de actualización tiene un paso que convierte a los bloques y las opciones de esta versión todas las páginas
  guardadas, con sus borradores y su historial, y las plantillas.
- El tema puede dar a todos los bloques de un tipo el aspecto que antes había que escribir en el «Estilo personalizado»
  de cada uno, como los colores, las sombras o la franja del título de la caja de búsqueda. Lo que un bloque tenga en su
  «Estilo personalizado» sigue mandando.
- Con los tokens de cada bloque, el tema puede recuperar también el aspecto que tenían antes de esta versión, dejar las
  portadas de «Fondos y colecciones» sin título hasta pasar el ratón y dar tamaño al título de la página y a los de las
  secciones.
- El desplegable con buscador del editor lo aporta el módulo `diffusion-portal-nuba-resources`. Sin él, se sigue usando
  la lista del navegador.

### Corregido

#### Editor de páginas

- Al mover un bloque a otra columna, desaparecía de la página si su colocación estaba escrita en una sola línea en el
  fichero de la página. Ahora queda en la columna elegida. Cambiar el ancho de una columna escrita así tampoco da ya
  error.
- En «Lienzo» se podía dejar una fila de más de 12, y en la página su última columna bajaba a otra línea. Ya no se
  puede.
- Al cambiar una opción que muestra u oculta otras, se plegaban los grupos que tenías abiertos. Ahora se quedan como
  estaban.
- En «Elementos», un número mal escrito, como «5e», se perdía al volver a la lista. Ahora sigue ahí, marcado, cuando
  abres otra vez el elemento.
- Al guardar las opciones de un bloque en una página con comentarios en su YAML, los comentarios podían acabar junto a
  otra opción. Ahora cada uno se queda con la suya.
- Los botones desactivados indican el motivo al pasar el ratón. «Subir» en la primera tarjeta de una lista y «Bajar» en
  la última salen ya desactivados.
- Al moverse con el teclado, apenas se distinguía qué botón de solo icono tenía el foco. Ahora lleva un contorno del
  color principal de la aplicación.

#### Páginas del portal

- Si en la carpeta del portal había algo que no se podía abrir, la lista de páginas, el catálogo de plantillas y el
  historial no avisaban o lo contaban como una página. Ahora muestran lo demás, nombran lo que no pueden mostrar y piden
  que lo revise quien administra el servidor.

#### Bloques

- Un enlace de un «Texto enriquecido» a una página del portal o a una ficha del catálogo podía salir vacío. Ahora lleva
  a su dirección.
- Una «Imagen con pie» con «Ir a una página», pero sin página, llevaba al principio de la página al pulsarla. Ya no es
  un enlace. Tampoco lo es con «Nada» para quien usa el teclado o un lector de pantalla.
- Una «Imagen con pie» sin imagen y un «Vídeo» de una lista de YouTube con «Una imagen que abre YouTube» mostraban una
  imagen rota. Ahora la primera no muestra ninguna, y el segundo, el reproductor de la lista.
- Al recorrer con el teclado las imágenes de una galería, apenas se distinguía cuál tenía el foco. Ahora lleva un
  contorno del color principal. En los carruseles también se ve, y el foco ya no se queda en una imagen que no está a la
  vista.
- En el carrusel de varias imágenes, el color y el tamaño de las flechas escritos en «Estilo personalizado» no cambiaban
  nada. Ahora se aplican.

#### [Mantener la instalación](../operate/index.md)

- Cuando algo de una carpeta del portal no se puede abrir, el motivo queda en el log.

## 1.1.6 · 3 de diciembre de 2026 { #1.1.6 }

### Añadido

#### Páginas del portal

- En «Páginas del portal», «Más acciones» de cada página tiene ahora «Vista previa».

#### Imágenes y vídeos

- «Imágenes y vídeos del portal» muestra cuánto espacio ocupan. Si hay una cuota, avisa cuando están cerca de
  alcanzarla.
- Si un fichero no cabe, se avisa antes de enviarlo, tanto en esa pantalla como en el editor. Cuando una subida se
  rechaza por falta de espacio, el mensaje indica si se debe a la cuota o al servidor, y qué hacer.

#### Plantillas

- Cada plantilla guarda de qué página se tomó su contenido, y «Plantillas de página» avisa si esa página ha cambiado o
  ya no existe. La plantilla se pone al día allí mismo, con «Actualizar desde la página», o en el editor de la página,
  con «Actualizar la plantilla «…»», en «Más acciones». En la lista de páginas, las que han servido para una plantilla
  llevan la marca «Origen de plantilla».
- Con «Ver» se abre en otra pestaña cómo queda una página con el contenido de una plantilla. Está en «Nueva página»,
  junto a cada plantilla de «Empezar con», y en «Plantillas de página», también para quien no mantiene la plantilla.

### Cambiado

#### Editor de páginas

- Ya se puede guardar una página aunque falte algún dato. Lo que falta queda marcado en su sitio, un resumen encima de
  las pestañas lleva a cada campo y «Publicar» avisa antes de publicar. Los valores que no son válidos, como un número
  fuera de rango, siguen sin guardarse, pero el campo conserva lo que has escrito.
- Los elementos de un bloque, como las colecciones, también se guardan solos: cada dato, al cambiarlo, y al añadir,
  quitar o mover un elemento. Su formulario ya no tiene botones de guardar ni de cancelar, y no se pierde nada al
  pulsar «← Volver» o cerrar el panel.
- Antes de quitar un bloque, una sección, una fila, una columna o un elemento que tenga contenido, se pide
  confirmación y se explica cómo recuperarlo: descartando los cambios sin publicar o desde el historial. Con una
  sección, una fila o una columna se quitan también sus bloques. La acción se llama ahora «Quitar».
- «Publicar» avisa si la página usa una imagen, un vídeo o un fichero que ya no está, e indica en qué bloque y en qué
  campo. Puedes elegir entre «Publicar igualmente» y «Volver».
- Si la página ha cambiado en otra edición, el aviso tiene un botón «Recargar», que trae lo guardado y conserva lo que
  habías escrito en lo que no ha cambiado.
- Los avisos con botón, como «Deshacer la publicación», ya no desaparecen hasta que los cierras. Todos salen abajo a
  la izquierda, donde no tapan el panel.
- El editor ocupa todo el ancho de la ventana. Si tiene al menos 1366 píxeles, el panel de propiedades queda al lado
  de la página y no encima.
- El panel de propiedades cabe en la ventana, también en un portátil, y el nombre del bloque y el botón de cerrar
  están siempre a la vista.
- Las listas que hay entre las opciones de un bloque, como los tipos de contenido de la caja de búsqueda, se editan
  ahora con tarjetas, igual que las colecciones.
- Los botones para quitar o mover los elementos de una lista del panel aparecen al pasar el ratón o al llegar a ellos
  con el teclado. En una pantalla táctil se ven siempre.
- Cada elemento se llama por lo que es: el botón dice, por ejemplo, «Añadir colección», y una que no tiene título
  aparece como «Colección sin título», también en los avisos y en el historial.
- Los lectores de pantalla leen el nombre de cada campo del panel y de las propiedades de la página.

#### Páginas del portal

- Todo lo del portal está ahora junto en la administración, en el apartado «Portal de difusión», y ya no en «General»:
  «Páginas del portal», que antes se llamaba «Portal de Difusión», «Plantillas de página» e «Imágenes y vídeos del
  portal».

#### Bloques

- Dos bloques cambian de nombre en el catálogo: la «Cuadrícula de elementos» es ahora «Cuadrícula de imágenes», y el
  «Carrusel de elementos», «Carrusel de varias imágenes».

### Corregido

#### Editor de páginas

- Al publicar, se avisaba de que en un bloque quedaba algo sin guardar cuando a uno de sus elementos, ya guardado, le
  faltaba un dato. Ahora ese aviso solo puede salir si has vuelto a editar el elemento.

#### Páginas del portal

- Al descargar una página con cambios sin publicar se obtenía la versión publicada, y si nunca se había publicado, un
  fichero vacío. «Descargar», «Descargar YAML» y «Descargar todo como ZIP» dan ahora la versión más reciente. Si la
  página ya no existe, avisan y no descargan nada.
- Los errores de una página se explican ahora en castellano, con el bloque y el campo en que están. Se nota al
  importarla, crearla, duplicarla, guardarla o publicarla, y en «Editar YAML».

#### Bloques

- Un bloque que no se podía mostrar llegaba a dejar la página entera con un error de la aplicación. Ahora la página se
  ve sin ese bloque, y quien la edita encuentra un aviso en su lugar en la vista previa y en «Visual».
- Si había varios bloques «Fondos y colecciones» en una página, «Ver sus imágenes ampliadas» solo funcionaba en el
  primero, y no lo hacía si el primero no ampliaba las suyas. Ahora cada bloque abre sus propias imágenes, con su
  título.
- Al ampliar las imágenes de una colección sin miniaturas, el pie y el enlace a la ficha podían no ser los de la
  imagen que se estaba viendo. Ya lo son.
- En «Fondos y colecciones», la portada tapaba el título cuando se había elegido que estuviera siempre visible. Ahora
  va en una franja al pie, y así aparece también en todas las tarjetas cuando no se usa ratón.
- En «Fondos y colecciones», las tarjetas sin imágenes ofrecían «Abrir galería» si se había elegido «Ver sus imágenes
  ampliadas». Ya no lo hacen.
- Sobre algunas fotos no se distinguían las flechas, los puntos y los textos de los carruseles y de la tira de
  imágenes, ni las flechas de la galería ampliada. Ahora se distinguen sobre cualquiera.
- En la caja de búsqueda, el título, el enlace a la búsqueda avanzada y la «×» que cierra la búsqueda no siempre se
  veían bien sobre la imagen de fondo. Ahora sí.
- En el móvil no se podían leer los menús de los filtros de la búsqueda avanzada, en la caja de búsqueda, y en la
  experta no se veía el botón que quita un campo. Ya se ven.
- En las imágenes ampliadas de una colección, el pie de foto se montaba con el número de imagen y el botón de
  reproducir si iba abajo, y en el móvil quedaba debajo del botón de ampliar si iba arriba. Ahora se ve todo.
- En la cuadrícula y en el mosaico, con «Mostrar las imágenes» y «Mostrar los títulos» desactivados, los elementos se
  quedaban sin nada. Ahora se ve el título, y los que no lo tienen no aparecen. En el mosaico sin imágenes, además, el
  título lleva a su enlace.
- En el texto enriquecido no se veían la línea de separación, la barra de las citas ni el fondo del código. Ya se ven.
