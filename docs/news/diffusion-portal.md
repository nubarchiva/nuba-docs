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

- En el editor del portal, una página puede ir dentro de otra, con su dirección debajo de la de ella, como
  `/galerias/fotografos`. «Añadir página dentro», en «Más acciones» de cada página de la lista y del editor, la crea
  ya dentro.
- «Comprobar páginas», en el menú de arriba de «Páginas del portal», dice a qué páginas publicadas les falta
  contenido, como una imagen que ya no está o una ficha que el catálogo ya no publica, y cuáles enlazan a páginas que
  los visitantes no pueden ver. Cada línea abre el editor con el bloque abierto.

#### Plantillas

- La miga del visitante de una página dentro de otra lleva las páginas de encima, con su enlace. Si la plantilla
  no trae miga, el portal pinta la suya en todas las páginas menos la portada, y empieza por ella. Para conservar la
  de antes: `nubarchiva.diffusion.portal.breadcrumb.ancestors=false`.

#### Otros cambios

- «Mover o cambiar la dirección…», en esos mismos menús y en «Propiedades de la página», mueve una página con las
  que tiene dentro. Dice antes lo que pasará; los enlaces que llevan a ellas se corrigen solos y la dirección
  anterior sigue llevando a la nueva. No se ofrece en la portada.
- En «Páginas del portal», un buscador por título o dirección, que filtra al escribir sin distinguir tildes ni
  mayúsculas, y los filtros «Dentro de» y «Estado», con la cuenta de páginas y «Limpiar filtros».
- «Ver las páginas de dentro», en el menú de cada página, deja puesto «Dentro de», y con él «Nueva página» empieza
  dentro de esa página.
- La fila de una página publicada a la que le falta contenido lo dice con «Le falta contenido».
- De una ficha que el catálogo no publica, «Comprobar páginas», «Le falta contenido» y el aviso al publicar dicen que
  los visitantes no la ven y que hay que publicarla o elegir otra.
- Al publicar, «Revisa la página antes de publicarla» avisa también de los enlaces a páginas que no están publicadas o
  a direcciones sin página.

### Cambiado

#### Editor de páginas

- En el editor del portal, la miga va en su propia línea, encima del nombre de la página, con las páginas de encima;
  con más de una, las del medio se pliegan en «…». El nombre ocupa hasta dos líneas y su dirección va debajo.
- En el panel del editor del portal, las opciones que se eligen de una en una van en tarjetas solo si cada una lleva
  su explicación, como «Cómo se colocan» de la galería; si no, en lista simple, como «De dónde sale» del vídeo. Las
  casillas de varias opciones, también. Lo que se guarda no cambia.
- En «Lienzo», los rótulos «Sección» y «Fila», con sus tres puntos, van sobre el borde de su recuadro, y la franja del
  ancho de cada columna es más baja: los bloques se ven más arriba. Un nombre de sección que no cabe se corta y se
  lee entero al pasar el ratón. Los menús se abren igual.
- En el editor del portal, la página empieza más arriba: encima solo quedan «Páginas ›», que vuelve a la lista, el
  nombre de la página como título y, a la derecha, el estado, las vistas y los demás botones. Ya no están el título
  «Editor de página del portal» ni el botón «Páginas» de encima.
- En el editor del portal, «Visual» se desplaza como «Lienzo»: la página entera, con la rueda o con el teclado, sin una
  barra propia en la vista, y el pie de la aplicación queda al final, tras toda la página que se edita.

#### Páginas del portal

- «Páginas del portal», antes «Administración del Portal de Difusión», es una lista con una fila por página, en lugar
  de tarjetas. Las páginas de dentro van sangradas bajo la suya, que se pliega. El menú de cada página sale al pasar el
  ratón y «Descargar todo como ZIP» pasa al menú de arriba.

#### Bloques

- La orden de conversión de las páginas del portal pasa también al bloque de ahora, con sus opciones, los bloques
  guardados con otro nombre de la galería, del carrusel, de la caja de búsqueda o de «Imagen con pie», y sigue pasando
  los seis fundidos.

#### Plantillas

- «Nueva página» va en dos pasos: primero, con qué empezar, en blanco o desde una plantilla con su «Vista previa»;
  después, «Dentro de», el título y la dirección, que se compone con la de la página de encima y el título. Sin
  plantillas, el primer paso no sale.
- En «Plantillas de página», «Ver» pasa a llamarse «Vista previa». En «Importar desde archivo…», «Cancelar» va a la
  izquierda.
  En la guía: [Mantener las plantillas de página](../admin/diffusion-portal/maintain-templates.md).

#### Otros cambios

- En «Propiedades de la página», la dirección ya no se escribe a mano: se ve y se cambia con «Mover o cambiar la
  dirección…».
- Eliminar una página con otras dentro las elimina todas: el diálogo las enumera, dice qué enlaces dejan de
  funcionar y pide marcar que se eliminan también las de dentro. La acción dice «Eliminar», no «Borrar».

### Eliminado

#### Bloques

- El portal ya no lee las páginas en la forma de antes: los seis bloques de galería y carrusel que se fundieron en
  dos, ni las opciones guardadas de otra forma. Las páginas se convirtieron al instalar la 1.1.7; la que quede sin
  convertir la convierte la orden de conversión de esta versión, como pide la nota.

### Corregido

#### Editor de páginas

- En el editor del portal, las pestañas de «Elegir imagen», «Elegir vídeo» y «Elegir enlace» se ven como las del panel
  de propiedades, con los colores del tema. Antes podían salir en el color de los enlaces, y la primera, gris al abrir
  el diálogo, como si estuviera pulsada.
- En el editor del portal, la cabecera del panel de propiedades va en una línea, con la misma letra en cada bloque y
  en «Añadir bloque». Un nombre que no cabe se corta y se lee entero al pasar el ratón. Antes el tipo podía partirse
  en dos líneas y «Añadir bloque» iba en negrita.
- En la vista previa de una página del portal, «Móvil», «Tableta» y «Escritorio» se ven como «Lienzo» y «Visual» del
  editor, con su letra y sus colores: antes salían en un azul que no aparecía en ningún otro sitio.
- En «Lienzo», los bloques de una misma fila miden lo mismo de alto aunque uno diga más que otro, como «6 colecciones»,
  y sus «Añadir bloque» quedan a la misma altura, al pie de la fila. En una pantalla estrecha, con las columnas una
  debajo de otra, no cambia nada.
- En el editor del portal, el panel de propiedades termina donde termina el editor y ya no pisa el pie de la aplicación
  al final de la página. En una ventana baja conserva un alto mínimo. En una página corta, como una recién creada, el
  editor llega hasta abajo de la ventana y el panel aprovecha ese alto.
- En el editor del portal, una dirección larga de un campo de enlace, como «Enlace a la ficha» de cada imagen de la
  galería de una colección, se parte en varias líneas y no se sale de su tarjeta.
- En el editor del portal, pulsar un bloque o cerrar el panel de propiedades ya no mueve la página: lo que se estaba
  viendo sigue a la vista.
- En «Páginas del portal», «Duplicar» copia también una página que todavía no se ha publicado; antes no creaba la
  copia y avisaba de que no encontraba el fichero de origen. La copia sale con lo que enseña el editor.

#### Bloques

- En «Imagen con pie», la ayuda del «Título» dice que es el título del bloque y va encima de la imagen: antes decía
  «Va sobre la imagen», que se leía como si el título tapara parte de ella.
- En «Visual», cada bloque mide lo que mide en la página publicada: antes salía más ancho y, en algunas plantillas, un
  bloque sin nada que empujara su ancho, como una galería de portadas, se encogía. Solo se ocultan la cabecera y el
  pie.
- En «Visual», el texto de un bloque que se escribe sobre la página se lee mientras se escribe, también el que el
  bloque pinta en claro, como «Búsqueda avanzada» sobre una imagen: antes podía quedar blanco sobre blanco.

#### Plantillas

- Cualquier título crea una página del portal, también uno muy largo o sin letras ni cifras, como ya se podía poner
  al duplicarla o en sus propiedades; antes «Nueva página» no la creaba. También se duplica una página de título muy
  largo y se guarda una plantilla con un nombre muy largo, que antes fallaban.

#### Otros cambios

- En el menú de acciones de la lista de resultados, «Copiar búsqueda para el portal» lleva el icono de copiar y queda
  alineada con las demás entradas.

## 1.1.7 · 13 de diciembre de 2026 { #1.1.7 }

### Añadido

#### Editor de páginas

- En el lienzo del editor del portal, el menú de una columna ofrece «Juntar con la columna de la izquierda» y «…de la
  derecha»: queda una columna con el ancho y los bloques de las dos.
- El menú de una fila del lienzo tiene el campo «Columnas», de 1 a 6, que reparte el ancho de la fila por igual. Al
  bajar el número, los bloques de las columnas que sobran pasan a la última que queda.
- En el lienzo del editor del portal, lo que queda libre en una fila que no llega a 12 se ve como una columna más,
  «Libre: N de 12», con «Añadir columna», que crea ahí una columna vacía de ese ancho.
- Una fila que pasa de 12, escrita a mano en «Editar YAML», sale marcada en el lienzo con un aviso y «Repartir el ancho
  por igual», que reparte los 12 entre sus columnas.
- Tras quitar algo con contenido en el editor del portal, un aviso con «Deshacer», que se queda hasta que lo pulsas o
  lo cierras, lo devuelve tal como estaba. Solo deshace lo último que has quitado y, si la página ha cambiado entre
  medias, no deshace nada y lo dice.

#### Páginas del portal

- El buscador de Administración encuentra las opciones del portal también por palabras que no están en su nombre:
  «portada» encuentra «Páginas del portal»; «modelos», «Plantillas de página», y «fotos», las de imágenes y vídeos.

#### Bloques

- En «Fondos y colecciones», «Aspecto» tiene «Colecciones por fila» y «Forma de las portadas», que se eligen por su
  nombre, como «Tres, dos en el móvil» o «Cuadradas». Unas columnas o una forma escritas a mano se conservan y el campo
  dice «Personalizada»; al elegir otra, se descartan. Sin elegir nada, el bloque se ve como antes.
- En la «Caja de búsqueda», el «Valor» de cada filtro se pide según «Buscar por». Las opciones fijas se eligen en
  cajas; los archivos y los niveles de descripción, en una lista, y un lugar, una persona o un nivel del cuadro se
  buscan en el catálogo. Una fecha que no existe se marca. Lo guardado no cambia.
  En la guía: [Configurar la caja de búsqueda](../admin/diffusion-portal/search-box.md).

#### Imágenes y vídeos

- «Imágenes y vídeos del portal» y «Imágenes y vídeos de las plantillas» muestran la miniatura de cada imagen y vídeo
  subido, y el selector de imágenes del editor también. Se regenera desde el gestor, la de un fichero o las de una
  carpeta o del portal entero. Lo subido antes se ve como hasta ahora hasta regenerarlo.
- La miniatura no impide subir con la cuota casi llena y, como en digitalizaciones, cuenta en el espacio ocupado cuando
  se recalcula. Tras subir, la lista enseña lo subido sin volver al principio.
- La dirección pública de una imagen o un vídeo de «Imágenes y vídeos del portal» da también su miniatura, como la de
  una digitalización, y la vista previa del editor la muestra también para las de las plantillas; ningún bloque la
  pide todavía. La miniatura de una digitalización llega como imagen, también la de un PDF.
- En «Imágenes y vídeos del portal» y «Imágenes y vídeos de las plantillas», «Cambiar miniatura…» sustituye a
  «Regenerar miniatura» en el «⋮» de un fichero y deja generarla de nuevo o usar una imagen propia, que se reduce si es
  mayor que las demás miniaturas y avisa de lo que no encaja con ellas. Ninguna regeneración la cambia.

### Cambiado

#### Editor de páginas

- En el editor del portal, «Publicar» reúne en un solo diálogo, «Revisa la página antes de publicarla», lo que falta
  y los bloques que conservan textos o imágenes del ejemplo, cada uno con su enlace al sitio. Ya no sale la banda
  después de publicar.
- En el editor del portal, cada ajuste de «Estilo personalizado» se elige de una lista con su nombre, como
  «Proporción de las portadas (item-aspect-ratio)», o se escribe uno que no está. Tienen lista «Caja de búsqueda»,
  «Fondos y colecciones», «Imagen con pie», «Vídeo» y «Texto enriquecido». Lo guardado no cambia.
- En el editor del portal, el «Texto enriquecido» se escribe como en un procesador de textos, con una barra para el
  estilo, la negrita, la cursiva, las listas y el enlace, que se elige como en los demás campos. «Título» va primero
  y el texto que falta se marca sin impedir guardar. Las páginas guardadas se ven igual.
- En el editor, el «Texto» de un «Texto enriquecido» tiene «Imagen»: inserta una imagen del portal, una
  digitalización o una del catálogo, que se ve en el editor y se describe al pulsarla. El portal y la vista previa la
  pintan en su sitio. Como en un bloque, avisa al borrarla y la sigue al renombrarla o moverla.
- En «Visual» del editor del portal, el texto de un «Texto enriquecido» se escribe sobre la propia página: al pulsarlo
  sale su barra encima del bloque y el cursor queda donde se pulsó. Se guarda al salir, como en el panel.
- En el editor del portal, el texto de un «Texto enriquecido» se guarda mientras se escribe, en el panel y sobre la
  página: a los dos segundos de dejar de teclear y, si no se para, cada veinte, sin mover el cursor. Si algo no se ha
  guardado, cerrar o recargar la pestaña avisa antes.
- En el editor del portal, «Imagen con pie» pregunta primero qué pasa «Al pulsar la imagen»: «Nada», «Ampliarla en
  la misma página» o «Ir a una página», y solo con la última pide la página. Un bloque nuevo no lleva a ninguna. Lo
  que falta se marca sin impedir guardar.
- En el editor del portal, el «Vídeo» de YouTube se pone pegando su dirección, sin copiar códigos. Un vídeo que empieza
  solo va siempre sin sonido, porque los navegadores no dejan que suene solo. Lo que falta se marca sin impedir
  guardar. Las páginas guardadas se ven igual.
  En la guía: [Poner un vídeo](../admin/diffusion-portal/video.md).
- En el editor del portal, una dirección que no es de YouTube o de Vimeo lo dice junto al campo: «Esta dirección no es
  de YouTube.»
- En el editor del portal, la «Caja de búsqueda» agrupa sus opciones por lo que ve el visitante: «Textos», «Fondo»,
  «Filtros», «Búsqueda avanzada», «Colocación», «Al buscar» y «Otros ajustes». Cada opción sale solo cuando sirve: el
  subtítulo, con título; la página de búsqueda avanzada, con «Ir a otra página»; las alineaciones, cuando se aplican.
  En la guía: [Configurar la caja de búsqueda](../admin/diffusion-portal/search-box.md).
- Un filtro sin texto o con «Buscar por» y sin «Valor», e «Ir a otra página» sin página, se marcan con lo que pasa y
  dejan guardar. En «Visual», el título, el subtítulo, el campo, los filtros y el enlace llevan a su opción.
- En el editor del portal, cambiar una opción que enseña u oculta otras ya no pliega los grupos abiertos ni mueve el
  foco.
- En el editor del portal, lo que una opción oculta y se conserva, como los filtros con «Sin filtros», no cuenta como
  dato que falta.
- En el editor del portal, un campo con más de ocho opciones se elige con el desplegable con buscador: enseña todas las
  opciones al abrirlo y, al escribir, las que coinciden. Con ocho o menos sigue siendo la lista del navegador, como en
  una instalación sin el módulo `diffusion-portal-nuba-resources`, que es el que lo aporta.
- En «Elementos» del editor del portal, el aviso de un valor que no vale en un elemento ya no abre ese
  elemento: su tarjeta dice «Valor no válido: …» y, al pulsarla, el formulario marca el campo con su motivo.
- En el editor del portal, el panel de propiedades queda al lado de la página desde 1200 píxeles de ancho de ventana,
  sin taparla; antes, desde 1366. En «Visual», la página se ve como en un escritorio, reducida para caber junto al
  panel: a 1280 píxeles, al 82 % más o menos.
- En el editor del portal, el aviso de un fichero cuya ruta no admite el portal ya no repite «fichero».

#### Bloques

- Los bloques del portal se ven como una sola familia: el mismo título, el mismo hueco entre bloques de una columna,
  enlaces en el color de enlace (subrayados dentro de un párrafo), el mismo radio sin sombra, el mismo ascenso al
  pasar el ratón y el anillo del foco del producto.
- Los pies de foto van en una franja abajo a la izquierda, también en «Fondos y colecciones», donde el título se ve
  siempre; un tema puede dejar la portada limpia hasta pasar el ratón.
- Los tres carruseles llevan las mismas flechas redondas y los mismos puntos, centrados bajo la imagen; en el de una
  imagen, «Puntos sobre la imagen» los deja donde estaban.
- Lo de antes se recupera con los tokens de cada bloque en el tema o en «Estilo personalizado», y el tema da tamaño al
  título de la página y al de las secciones.
- Los avisos para lector de pantalla de los carruseles dicen «Imagen anterior», «Imagen siguiente» e «Ir a la imagen
  3».
- «Galería ajustada», «Cuadrícula de imágenes» y «Mosaico de fotos» pasan a ser un solo bloque, «Galería de
  imágenes». «Cómo se colocan» elige en filas, en cuadrícula o en mosaico, y «Tamaño de las imágenes», pequeñas,
  medianas o grandes, sin rehacer el bloque.
- En la «Galería de imágenes», pulsar una imagen la amplía en la misma página o va a su enlace, en las tres
  colocaciones. El enlace de cada imagen solo se pide para ir a él. En «Visual», pulsar el título, una imagen o «Ver
  más» lleva a su opción.
- La galería deja de pedir las imágenes por fila, las columnas, el ancho y el alto de cada imagen, «Mostrar las
  imágenes», «Cargar cada imagen al mostrarla», «Estilo de la cuadrícula» y «Accesibilidad».
- Una página con uno de esos tres bloques pasa a «Galería de imágenes», con su colocación, al instalar la versión.
  Una «Galería ajustada» se ve igual.
- Una cuadrícula o un mosaico ya añadidos toman el tamaño y el título de la galería. La cuadrícula recorta todas las
  imágenes a la misma forma y, si no mostraban las imágenes, pasan a mostrarlas.
- «Carrusel de cabecera», «Tira de imágenes de cabecera» y «Carrusel de varias imágenes» pasan a ser un solo bloque,
  «Carrusel de imágenes». «Cuántas se ven a la vez» elige una a todo el ancho, varias del mismo tamaño o varias con su
  forma, sin rehacer el bloque. Altura, tamaño y tiempo se eligen por su nombre.
- Una página con uno de esos tres bloques pasa a «Carrusel de imágenes», con su forma, al instalar la versión. Un
  carrusel de cabecera o una tira se ven igual.
  En la guía: [Montar un carrusel de imágenes](../admin/diffusion-portal/carousel.md).
- Una altura o un tiempo escritos a mano se conservan como «Personalizada», sin redondear. La altura vale también en
  vmin, vmax o dvh, o calculada con calc(), min(), max() o clamp(), en las dos formas que la usan.
- El carrusel de varias imágenes del mismo tamaño ya no lleva puntos ni efectos, y «Tamaño de las imágenes» decide
  cuántas se ven en cada ancho. Puede ocultar el título de cada imagen, y la que no tiene fichero se queda en su sitio.
- En ese carrusel, cada imagen es apaisada, con la proporción de la galería en cuadrícula, y lleva debajo su título y
  su descripción, cortados con puntos suspensivos si no caben. El carrusel mide lo que sus imágenes, así que con
  imágenes más pequeñas es más bajo, y sus flechas van a media altura de la imagen.
- Con el tabulador, la imagen del carrusel que tiene el foco se ve marcada, y el foco no se queda en una imagen que ya
  no se ve.
- Las tres formas se detienen con el ratón encima o con el foco dentro, dejan de pasar solas al usarlas, se manejan
  con el teclado y cargan cada imagen al llegar a ella. Por eso dejan de pedirse esas opciones y «Accesibilidad».
- En «Visual», pulsar el título o una imagen del carrusel lleva a su opción. Los puntos se pulsan en una zona mayor,
  sin cambiar cómo se ven y sin pisar la del vecino. Con una imagen a todo el ancho, «Estilo personalizado» ofrece sus
  ajustes por su nombre, menos la altura, que se elige en «Altura».
- El tema de una instalación puede dar a todos los bloques de un tipo el aspecto que hasta ahora había que escribir
  en el «Estilo personalizado» de cada uno: colores, sombras y la franja del título de la caja de búsqueda. Lo que
  escribe un bloque en su «Estilo personalizado» sigue mandando.
- En el portal, los títulos y subtítulos de un «Texto enriquecido» van en negrita y algo más grandes que el texto,
  también los que ya estaban escritos; antes se veían como un párrafo más. El editor los enseña igual. En el móvil,
  ningún título de un texto queda menor que el del nivel siguiente.
- En el portal, un enlace de un «Texto enriquecido» a una página del portal o a una ficha del catálogo, guardado como
  referencia, lleva a su dirección; antes salía vacío.
- En el portal, una «Imagen con pie» con «Nada» al pulsarla ya no es un enlace para el teclado ni para un lector de
  pantalla, y sin imagen no enseña una imagen rota. Un «Vídeo» de una lista de YouTube con «Una imagen que abre
  YouTube» enseña el reproductor de la lista en lugar de una imagen rota.
- En el portal, una «Imagen con pie» con «Ir a una página» y sin página ya no es un enlace que lleva al principio de la
  página.
- En la «Caja de búsqueda», «Tipos de contenido» y «Opciones de filtro» pasan a ser una sola lista, «Filtros».
  «Cómo elige el visitante» dice dónde salen: junto al campo, en botones o en una lista debajo. «Buscar por» va en
  grupos, con las técnicas al final. Con «Sin filtros», los filtros se conservan.
  En la guía: [Configurar la caja de búsqueda](../admin/diffusion-portal/search-box.md).
- En la «Caja de búsqueda» desaparecen «Nombre corto de la opción», «Mostrar los tipos de contenido» y «Mostrar la
  imagen de fondo»; la imagen se quita con «Quitar».
  En la guía: [Configurar la caja de búsqueda](../admin/diffusion-portal/search-box.md).
- La «Caja de búsqueda» tiene «Altura»: Baja, Media o Alta. Una altura escrita a mano en «Estilo personalizado» pasa
  a «Personalizada» y se conserva; elegir otra la quita. «Al pulsar el enlace» ofrece «No hay enlace». Sus listas no
  ofrecen «Sin elegir».
  En la guía: [Configurar la caja de búsqueda](../admin/diffusion-portal/search-box.md).
- Las páginas guardadas no cambian y se ven igual. Al editar una caja de búsqueda guardada antes, se guarda con la
  forma nueva.
- En «Fondos y colecciones», cada colección elige en «Al pulsar la portada» si abre una página, su galería o nada.
  Su formulario enseña solo el enlace o la galería que usa, y «Opciones», solo lo que usa alguna colección; lo oculto
  no se borra. Las páginas guardadas no cambian: sus colecciones hacen lo que decía el bloque.
- En «Fondos y colecciones», «Cómo se ve la galería» enseña seis opciones dichas como se ven, sin píxeles ni
  milisegundos: el pie de foto, el número de imagen, las miniaturas, si pasan solas, si vuelven a la primera y dónde
  abre la ficha. Las demás se conservan sin enseñarse; un valor escrito a mano sale como «Personalizada».
- La galería de una colección se edita en la parte grande del editor: «Editar la galería» la enseña en lugar de la
  página, con una tarjeta por imagen que se mueve o se quita. «Ver cómo se abren» la abre en el visor del portal, con
  lo que aún no has publicado. Las páginas guardadas no cambian.
- En «Visual», pulsar una colección de «Fondos y colecciones» abre su formulario, y pulsar su «Ver más» o el enlace del
  pie abre esa opción en el panel, señalada. Con el bloque ya seleccionado, el texto que se escribe en la página se
  sigue escribiendo al pulsarlo. Las páginas guardadas y el portal no cambian.
- En «Fondos y colecciones», si a una colección le falta la portada, el enlace o la galería, el editor dice qué pasa
  sin ello junto al campo, en su tarjeta y en la lista de «Publicar». Por ejemplo: «Sin este dato, la colección no se ve en
  la página.»
- En «Visual», el sitio de esa colección en la página lleva una marca con lo que le falta, y pulsarla lleva al campo.
  Una colección sin portada se ve como un hueco con borde discontinuo donde iría. Los visitantes no ven nada nuevo, y
  las páginas guardadas no cambian.

#### Plantillas

- Al instalar la versión, todas las páginas guardadas, con sus borradores, su historial y las plantillas, pasan de una
  vez a los bloques y las opciones de ahora, con un paso de la nota de actualización. Se ven y se editan igual.
- En los gestores de imágenes y vídeos del portal y de las plantillas y en el editor, la imagen que se sube con el
  nombre de la miniatura de un fichero que ya está, como `clip.mp4.thumbnail.jpg` junto a un vídeo sin miniatura, se
  reduce si es mayor que las demás miniaturas, y un aviso lo dice.

### Cambiado

#### Editor de páginas

- En el lienzo del editor del portal, cada sección, fila y columna tiene su menú «Más acciones», que se ve entero
  aunque la columna sea estrecha o el panel de propiedades esté abierto. La cabecera de cada columna enseña su ancho,
  que se cambia desde su menú. Tras una acción, el foco vuelve al botón del menú.
- En una pantalla táctil, los botones «Más acciones» del lienzo y las acciones de cada bloque se ven sin pasar el
  ratón.
- Los botones «Más acciones» de cada sección, fila y columna del lienzo son tres puntos sin recuadro, que caben en su
  cabecera; el fondo sale al pasar el ratón o al enfocarlo.
- En el lienzo del editor del portal, el botón «Más acciones» de la página y las acciones de cada bloque (subir, bajar,
  duplicar y quitar) se ven como los tres puntos: solo el icono, con el fondo al pasar el ratón o al enfocarlo. Quitar
  sale en rojo.
- En el lienzo del editor del portal, una columna no baja de 2 de 12, y «Dividir en dos columnas» se ofrece desde 4. Los
  anchos que no caben en la fila salen desactivados en el menú de la columna, cada uno con su motivo.
- En el historial de versiones del editor del portal, lo que quitas aparece como «Quitaste…» en lugar de «Eliminaste…», y
  el separador dice que al descartar la edición sin publicar «se borra». En la tabla de entradas de un bloque, el botón de
  quitar una fila dice «Quitar».
- El diálogo de quitar algo con contenido dice que se recupera con «Deshacer» y, si la página está publicada, también
  descartando los cambios sin publicar. Ya no remite al historial.

#### Páginas del portal

- En Administración, las entradas del portal salen en el bloque «Difusión», junto a «Búsquedas fijas» y «Portales
  monográficos». El bloque «Portal de difusión» deja de estar.

#### Bloques

- En «Añadir bloque», las miniaturas de la caja de búsqueda, el carrusel de cabecera, la imagen con pie, la galería
  ajustada y el texto enseñan el bloque con textos de ejemplo que no nombran a ninguna institución y fotografías de
  dominio público, y se ven enteras, con su título.

#### Plantillas

- Actualizar una plantilla de página desde su página pide confirmación y avisa de que no se puede deshacer: en
  «Actualizar desde la página» de «Plantillas de página», en «Actualizar la plantilla «…»» de «Más acciones» del
  editor y al guardar «Editar» con una página elegida en «Contenido». «Cancelar» no cambia nada.

### Corregido

#### Editor de páginas

- Al guardar las opciones de un bloque de una página con comentarios en su YAML, cada comentario se queda junto a la
  opción que comenta, también si se quita la anterior, y una opción nueva ya no aparece bajo el comentario que
  encabeza el bloque siguiente.
- En «Elementos» del editor del portal, un número mal escrito en un elemento, como «5e», sigue escrito y marcado al
  volver a la lista y abrir otra vez el elemento; antes volvía vacío. Mientras tanto, la tarjeta del elemento dice
  qué valor no es válido.
- Dividir una columna cuyo ancho solo está escrito para el móvil o la tableta en el fichero de la página
  reparte ese ancho; antes la partía como si ocupara toda la fila.
- Desde el lienzo del editor ya no se puede dejar una fila de más de 12, que en la página bajaba su última columna a
  otra línea.
- En el editor del portal, «Subir» de la primera tarjeta de una lista y «Bajar» de la última se ven desactivados. Los
  botones desactivados dicen por qué al pasar el ratón, también «Añadir columna», «−» y «+». Con la
  fila completa, el menú de una columna avisa bajo «Ancho» de que hay que estrechar otra.

#### Bloques

- Con el teclado se ve dónde está el foco en las imágenes de una galería del portal y en los botones de solo icono del
  editor: llevan el contorno del color principal de toda la aplicación, en lugar del halo claro que apenas se
  distinguía.
- En «Carrusel de elementos», el color y el tamaño de las flechas y de los puntos escritos en su «Estilo
  personalizado» se aplican; antes no cambiaban nada.
- Mover a otra columna un bloque cuya colocación está escrita en una sola línea en el fichero de la página lo deja en
  esa columna; antes desaparecía de la página. Cambiar el ancho de una columna cuya rejilla está escrita en una línea
  ya no da error.

#### Plantillas

- Si una carpeta del portal tiene algo que no se puede abrir, la lista de páginas, el catálogo de plantillas y el
  historial enseñan lo demás, nombran lo que no pueden mostrar y piden que lo revise quien administra el servidor. El
  motivo va al log. Antes unas lo callaban y otras lo contaban como página.

## 1.1.6 · 3 de diciembre de 2026 { #1.1.6 }

### Añadido

#### Imágenes y vídeos

- «Imágenes y vídeos del portal» enseña el espacio que ocupan y, con cuota, avisa al acercarse a ella. Al subir desde
  esa pantalla o desde el editor, dice antes de enviar si un fichero no cabe y, si la subida se rechaza por falta de
  espacio, dice si es la cuota o el servidor y qué hacer.

#### Plantillas

- Cada plantilla de página guarda la página de la que toma su contenido. «Plantillas de página» avisa si esa página ha
  cambiado o ya no existe y ofrece «Actualizar desde la página»; el editor ofrece «Actualizar la plantilla «…»» en «Más
  acciones», y la biblioteca marca la página con «Origen de plantilla».
- «Ver» una plantilla antes de elegirla: en «Nueva página», junto a cada plantilla de «Empezar con», y en «Plantillas
  de página» abre en otra pestaña cómo queda la página con el contenido de la plantilla, también para quien no la
  mantiene. En «Páginas del portal», «Más acciones» de cada página ofrece «Vista previa».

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
