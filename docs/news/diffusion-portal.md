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

- Al publicar, la ventana «Revisa la página antes de publicarla» incluye también los enlaces a páginas que no están
  publicadas o a direcciones en las que no hay ninguna página.

#### Páginas del portal

- Una página puede ir dentro de otra. Su dirección se añade a la de la página que la contiene, como en
  `/galerias/fotografos`. Se crea con «Añadir página dentro», en «Más acciones» de la página que la va a contener, en la
  lista o en el editor.
- La ruta de navegación que ven los visitantes incluye las páginas que contienen a la actual, con su enlace.
- Una página se puede cambiar de sitio con «Mover o cambiar la dirección…», en «Más acciones» y en «Propiedades de la
  página». Las que tiene dentro se mueven con ella, los enlaces que llevan a ellas se corrigen solos y la dirección
  anterior sigue llevando a la nueva. La portada no se puede mover.
- «Comprobar páginas», en el menú de arriba de «Páginas del portal», busca las páginas publicadas con enlaces a páginas
  que los visitantes no pueden ver o con contenido que ya no está, como una imagen eliminada. Al pulsar un resultado se
  abre el editor en el bloque afectado. Las páginas a las que les falta contenido llevan además en la lista la marca «Le
  falta contenido».
- También se avisa, ahí y al publicar, si una página usa una ficha que el catálogo no publica, porque los visitantes no
  la ven. Hay que publicar la ficha o elegir otra.
- En «Páginas del portal» se puede buscar por título o dirección, sin distinguir tildes ni mayúsculas, y filtrar por
  «Dentro de» y «Estado».
- «Ver las páginas de dentro», en el menú de cada página, filtra la lista por esa página. Con ese filtro puesto,
  «Nueva página» crea la página dentro de ella.

#### [Mantener la instalación](../operate/index.md)

- La ruta de navegación puede seguir como antes, sin las páginas que contienen a la actual, si se pone
  `nubarchiva.diffusion.portal.breadcrumb.ancestors=false`.
- Si la plantilla de la aplicación no tiene ruta de navegación, el portal añade la suya, que empieza por la portada, en
  todas las páginas menos en esta. Con esa propiedad a `false`, el portal no la añade.

### Cambiado

#### Editor de páginas

- El botón «Páginas» ya no está. Para volver a la lista se pulsa «Páginas ›», encima del nombre de la página.
- En «Visual», la página se ve entera, sin una barra de desplazamiento propia, como ya pasaba en «Lienzo».
- En «Propiedades de la página», la dirección ya no se escribe a mano. Se cambia con «Mover o cambiar la dirección…».

#### Páginas del portal

- «Páginas del portal», que antes se titulaba «Administración del Portal de Difusión», es ahora una lista con una fila
  por página, en lugar de tarjetas. «Descargar todo como ZIP» está en el menú de arriba.
- Al eliminar una página que tiene otras dentro se eliminan todas. La ventana de confirmación muestra cuáles son y qué
  enlaces dejarán de funcionar, y hay que marcar una casilla para seguir.
- «Nueva página» tiene ahora dos pasos. En el primero, que no aparece si no hay plantillas, se elige entre una página en
  blanco y una plantilla. En el segundo se rellenan el título y dónde va, y la dirección se propone a partir de esos
  datos.

#### Plantillas

- En «Plantillas de página», «Ver» se llama ahora «Vista previa».
  En la guía: [Mantener las plantillas de página](../admin/diffusion-portal/maintain-templates.md).

### Eliminado

#### [Mantener la instalación](../operate/index.md)

- El portal ya no lee los seis bloques de galería y carrusel anteriores a la 1.1.7 ni las opciones que se guardaban de
  otra forma. Las páginas se convirtieron al instalar esa versión. Si queda alguna, hay que convertirla con la orden de
  conversión de esta, como indica la nota de actualización.
- La orden de conversión reconoce también los bloques de galería, de carrusel, de caja de búsqueda y de «Imagen con pie»
  que se guardaron con un nombre anterior.

### Corregido

#### Editor de páginas

- Al pulsar un bloque o cerrar el panel de propiedades, la página se movía y se perdía de vista lo que se estaba
  viendo. Ya no se mueve.
- En «Visual», al escribir en un bloque con letras de color claro, como «Búsqueda avanzada» sobre una imagen, el texto
  podía quedar blanco sobre blanco. Ahora se lee mientras se escribe.
- En «Visual», los bloques salían más anchos que en la página publicada y, con algunas plantillas, los que tienen poco
  contenido, como una galería de portadas, se encogían. Ahora miden lo mismo que en la página publicada.

#### Páginas del portal

- «Duplicar» no funcionaba con una página que todavía no se había publicado: avisaba de que no encontraba el fichero de
  origen. Ahora se duplica, con el contenido que tiene en el editor.
- «Nueva página» no creaba la página si el título era muy largo o no tenía letras ni cifras, y tampoco se podía
  duplicar una con un título muy largo. Ahora vale cualquier título.

#### Plantillas

- No se podía guardar una plantilla con un nombre muy largo. Ahora se admite cualquier longitud.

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
- Si las columnas de una fila no ocupan todo su ancho, que es de 12, en «Lienzo» se ve el hueco que queda y «Añadir
  columna» crea ahí una columna de ese ancho.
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
- En la «Caja de búsqueda», el «Valor» de cada filtro depende de lo que pongas en «Buscar por»: unos se eligen de una
  lista, otros se buscan en el catálogo y los demás se escriben. Si escribes una fecha que no existe, se marca.
  En la guía: [Configurar la caja de búsqueda](../admin/diffusion-portal/search-box.md).

#### Imágenes y vídeos

- «Imágenes y vídeos del portal», «Imágenes y vídeos de las plantillas» y el selector de imágenes del editor muestran la
  miniatura de cada imagen y de cada vídeo. Lo que subiste antes de esta versión no la tendrá hasta que la regeneres, y
  puedes hacerlo con un fichero, con una carpeta o con el portal entero.
- En el menú de un fichero, «Cambiar miniatura…» sustituye a «Regenerar miniatura». Permite generarla de nuevo o poner
  una imagen tuya, que se reduce si es mayor que las demás miniaturas y que ya no cambia aunque se regeneren.
- El espacio ocupado incluye las miniaturas cuando se recalcula. Aunque la cuota esté casi llena, no impiden subir un
  fichero.

### Cambiado

#### Editor de páginas

- Al pulsar «Publicar», la ventana «Revisa la página antes de publicarla» reúne lo que falta y los bloques que conservan
  textos o imágenes del ejemplo, con un enlace a cada sitio. Antes, una parte se avisaba después de publicar.
- El panel de propiedades queda al lado de la página, sin taparla, desde 1200 píxeles de ancho de ventana, en lugar de
  1366. En «Visual», la página se reduce para caber junto al panel.
- En «Lienzo», las acciones de cada sección, fila y columna están en su menú «Más acciones», que se ve entero aunque la
  columna sea estrecha. El ancho de cada columna aparece en su cabecera y se cambia desde ese menú.
- En una pantalla táctil, los botones «Más acciones» de «Lienzo» y las acciones de cada bloque están siempre a la vista.
- Una columna no puede medir menos de 2 de 12, y por eso «Dividir en dos columnas» se ofrece a partir de 4. Los anchos
  que no caben en la fila salen desactivados, con el motivo.
- Las opciones con más de ocho valores se eligen en un desplegable con buscador.
- En «Elementos», al avisar de un valor no válido se abría el formulario del elemento. Ahora se indica en su tarjeta, y
  al pulsarla aparece marcado el campo, con el motivo.

#### Páginas del portal

- En Administración, las opciones del portal están ahora en «Difusión», junto a «Búsquedas fijas» y «Portales
  monográficos». El apartado «Portal de difusión» desaparece.

#### Bloques

- Los bloques comparten ahora el estilo del título, la separación, el color de los enlaces, las esquinas y el efecto al
  pasar el ratón, y ya no llevan sombra. En «Fondos y colecciones», el título de cada portada se ve siempre. Esto cambia
  el aspecto de las páginas que ya tenías publicadas, y el anterior se puede recuperar en «Estilo personalizado».
- «Galería ajustada», «Cuadrícula de imágenes» y «Mosaico de fotos» son ahora un solo bloque, «Galería de imágenes». Con
  «Cómo se colocan» eliges filas, cuadrícula o mosaico, y con «Tamaño de las imágenes», pequeñas, medianas o grandes, y
  puedes cambiarlo sin rehacer el bloque.
- Las galerías que ya tenías pasan al bloque nuevo al instalar la versión, con su colocación. Las ajustadas se ven
  igual. Las cuadrículas y los mosaicos cambian: toman el tamaño y el título del bloque nuevo, y siempre muestran las
  imágenes. La cuadrícula, además, las recorta todas a la misma forma.
- En la «Galería de imágenes», al pulsar una imagen se amplía en la misma página o se va a su enlace, según elijas. Ya
  no hay que indicar las imágenes por fila, las columnas ni el ancho y el alto de cada imagen.
- «Carrusel de cabecera», «Tira de imágenes de cabecera» y «Carrusel de varias imágenes» son ahora un solo bloque,
  «Carrusel de imágenes». Con «Cuántas se ven a la vez» eliges una a todo el ancho, varias del mismo tamaño o varias
  cada una con su forma, y puedes cambiarlo sin rehacer el bloque. Los que ya tenías pasan al bloque nuevo al instalar
  la versión, con su forma.
  En la guía: [Montar un carrusel de imágenes](../admin/diffusion-portal/carousel.md).
- En el «Carrusel de imágenes», la altura, el tamaño y el tiempo se eligen entre varias opciones, sin escribir medidas.
  Una altura o un tiempo que hubieras escrito a mano se conservan como «Personalizada».
- Todos los carruseles tienen las mismas flechas redondas. Con una imagen a todo el ancho, los puntos van ahora debajo
  de ella. Con «Puntos sobre la imagen» se quedan donde estaban.
- El carrusel de varias imágenes del mismo tamaño ya no tiene puntos ni efectos, y cuántas se ven depende de «Tamaño de
  las imágenes». Todas son apaisadas, con el título y la descripción debajo.
- En todos los carruseles, las imágenes dejan de pasar solas mientras el ratón está encima y cuando el visitante los
  usa. También se manejan todos con el teclado. Por eso ya no se piden esas opciones ni «Accesibilidad».
- El «Texto enriquecido» se escribe como en un procesador de textos, con una barra para el estilo, la negrita, la
  cursiva, las listas y los enlaces. En «Visual» se escribe sobre la propia página.
- El «Texto enriquecido» se guarda mientras escribes. Si queda algo sin guardar, el navegador avisa antes de cerrar o
  recargar la pestaña.
- Dentro de un «Texto enriquecido» se pueden poner imágenes, con el botón «Imagen»: una de las subidas al portal, una
  digitalización o la de una ficha del catálogo. Si cambias de nombre o mueves una del portal, se sigue viendo, y al
  borrarla se avisa de que está en uso.
- Los títulos y subtítulos de un «Texto enriquecido» se ven en el portal en negrita y algo más grandes que el texto,
  también los que ya estaban escritos. Antes no se distinguían.
- En «Fondos y colecciones», «Al pulsar la portada» se elige en cada colección, que puede abrir una página, su galería o
  nada. Antes valía para todo el bloque, y las colecciones que ya tenías siguen haciendo lo mismo.
- La galería de una colección se edita con «Editar la galería», que la abre en lugar de la página, con una tarjeta por
  imagen. «Ver cómo se abren» la muestra como en el portal, con lo que aún no has publicado.
- En «Fondos y colecciones», «Cómo se ve la galería» tiene ahora solo seis opciones, sin píxeles ni milisegundos. Lo que
  tuvieras en las que ya no están se conserva.
- En la «Caja de búsqueda», «Tipos de contenido» y «Opciones de filtro» son ahora una sola lista, «Filtros». En «Cómo
  elige el visitante» se indica si salen junto al campo, en botones o en una lista debajo. Con «Sin filtros» no se ven,
  pero se conservan.
  En la guía: [Configurar la caja de búsqueda](../admin/diffusion-portal/search-box.md).
- Las opciones de la «Caja de búsqueda» están agrupadas por lo que ve el visitante, y las que dependen de otra solo
  aparecen cuando la eliges. La página de búsqueda avanzada, por ejemplo, se pide solo con «Ir a otra página».
- La «Caja de búsqueda» puede ser baja, media o alta. Si habías escrito su altura en «Estilo personalizado», se conserva
  como «Personalizada» hasta que elijas otra.
- En la «Caja de búsqueda» desaparecen «Nombre corto de la opción», «Mostrar los tipos de contenido» y «Mostrar la
  imagen de fondo». Para que no haya imagen de fondo, se quita.
- En «Imagen con pie» se elige qué pasa «Al pulsar la imagen»: «Nada», «Ampliarla en la misma página» o «Ir a una
  página». En un bloque nuevo está puesto «Nada».
- Para poner un «Vídeo» de YouTube basta con pegar su dirección, sin copiar códigos. Si la dirección no es de YouTube, o
  de Vimeo en los suyos, se avisa junto al campo. Los vídeos que se reproducen solos van siempre sin sonido, porque los
  navegadores no lo permiten de otra forma.
  En la guía: [Poner un vídeo](../admin/diffusion-portal/video.md).
- Si a un bloque le falta un dato, se marca sin impedir que lo guardes, también en una «Imagen con pie» sin página o en
  un «Vídeo» sin dirección. En las colecciones se indica además si, sin ese dato, no se ven en el portal.
- En «Visual», al pulsar una parte de una galería, un carrusel, una caja de búsqueda o una colección, como el título,
  una imagen o «Ver más», se abre su opción en el panel.
- Los ajustes de «Estilo personalizado» se eligen en una lista por su nombre, como «Proporción de las portadas
  (item-aspect-ratio)», y también puedes escribir uno que no esté. No todos los bloques tienen esa lista.

#### Imágenes y vídeos

- A un vídeo o una imagen sin miniatura se le puede poner una subiendo una imagen con el nombre que le corresponde, como
  `clip.mp4.thumbnail.jpg` para `clip.mp4`. Ahora esa imagen se reduce si es mayor que las demás miniaturas, y un aviso
  te lo indica.
- En los gestores de imágenes y vídeos del portal y de las plantillas, la previsualización de un fichero es una ventana
  grande con sus datos, «Descargar» y «Más acciones». Con «‹ ›» o las flechas del teclado pasas al fichero anterior o
  siguiente. Al cerrarla, la lista muestra marcado el último que has visto.
- En esos dos gestores ya no está el panel «Detalles». Un clic en la fila o en la tarjeta solo la marca. Para abrir un
  fichero o entrar en una carpeta, pulsa su nombre o, en el mosaico, su miniatura. El doble clic ya no abre nada.
- Las estadísticas de una carpeta, con sus ficheros, sus subcarpetas y el tamaño total, se abren con «Ver estadísticas»,
  en su menú «⋮». Ese menú está siempre a la vista en cada fila.

#### Plantillas

- Actualizar una plantilla desde su página pide ahora confirmación, porque no se puede deshacer.

#### [Mantener la instalación](../operate/index.md)

- Al instalar esta versión hay que convertir las páginas guardadas y las plantillas a los bloques y las opciones nuevos,
  con el paso de la nota de actualización. Incluye los borradores y el historial. Si no se hace, la versión siguiente
  dejará de leer los bloques anteriores.
- El tema puede dar a todos los bloques de un tipo el aspecto que antes había que escribir en el «Estilo personalizado»
  de cada uno, como los colores, las sombras o la franja del título de la caja de búsqueda. Si un bloque tiene su propio
  «Estilo personalizado», se aplica el suyo.
- Con las variables de estilo de cada bloque, el tema puede recuperar también el aspecto que tenían antes de esta
  versión, dejar las portadas de «Fondos y colecciones» sin título hasta pasar el ratón y dar tamaño al título de la
  página y a los de las secciones.
- El desplegable con buscador del editor lo aporta el módulo `diffusion-portal-nuba-resources`. Sin él, se sigue usando
  la lista del navegador.

### Corregido

#### Editor de páginas

- Al mover un bloque a otra columna, podía desaparecer de la página si se había colocado a mano en el YAML. Por lo
  mismo, cambiar el ancho de una columna podía dar error. Ya no ocurre.
- En «Lienzo» se podía dejar una fila de más de 12, y en la página su última columna bajaba a otra línea. Ya no se
  puede.
- Al cambiar una opción que muestra u oculta otras, se plegaban los grupos que tenías abiertos. Ahora se quedan como
  estaban.
- En «Elementos», un número mal escrito, como «5e», se perdía al volver a la lista. Ahora sigue ahí, marcado, cuando
  abres otra vez el elemento.
- Al guardar las opciones de un bloque en una página con comentarios en su YAML, los comentarios podían acabar junto a
  otra opción. Ahora no cambian de sitio.
- Los botones desactivados indican el motivo al pasar el ratón. «Subir» en la primera tarjeta de una lista y «Bajar» en
  la última salen ya desactivados.
- Al moverse con el teclado, apenas se distinguía qué botón de solo icono tenía el foco. Ahora lleva un contorno del
  color principal de la aplicación.

#### Páginas del portal

- Si en la carpeta del portal había algo que no se podía abrir, la lista de páginas, el catálogo de plantillas y el
  historial no avisaban o lo contaban como una página. Ahora muestran lo demás, y un aviso indica qué tiene que revisar
  quien administra el servidor.

#### Bloques

- Un enlace de un «Texto enriquecido» a una página del portal o a una ficha del catálogo podía salir vacío. Ahora lleva
  a su dirección.
- Una «Imagen con pie» con «Ir a una página», pero sin página, llevaba al principio de la página al pulsarla. Ya no es
  un enlace.
- Una «Imagen con pie» con «Nada» se comportaba como un enlace para el teclado y los lectores de pantalla. Ya no.
- Una «Imagen con pie» sin imagen mostraba una imagen rota. Ahora no muestra ninguna.
- Un «Vídeo» de una lista de YouTube con «Una imagen que abre YouTube» mostraba una imagen rota. Ahora muestra el
  reproductor de la lista.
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
- Si otra persona ha cambiado la página mientras la editas, o la has cambiado en otra pestaña, el aviso tiene un botón
  «Recargar». Trae lo último guardado sin que pierdas lo que estabas escribiendo, salvo en los datos que han cambiado.
- Los avisos con botón, como «Deshacer la publicación», ya no desaparecen hasta que los cierras. Todos salen abajo a
  la izquierda, donde no tapan el panel.
- El editor ocupa todo el ancho de la ventana. Si tiene al menos 1366 píxeles, el panel de propiedades queda al lado
  de la página y no encima.
- Las listas que hay entre las opciones de un bloque, como los tipos de contenido de la caja de búsqueda, se editan
  ahora con tarjetas, igual que las colecciones.
- Los elementos tienen el nombre de lo que son: el botón es «Añadir colección», por ejemplo, y una sin título aparece
  como «Colección sin título».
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

- Al publicar podía salir un aviso de que quedaba algo sin guardar en un bloque cuando en realidad estaba guardado y
  solo le faltaba un dato. Ya no sale.

#### Páginas del portal

- Al descargar una página con cambios sin publicar se obtenía la versión publicada, y si nunca se había publicado, un
  fichero vacío. «Descargar», «Descargar YAML» y «Descargar todo como ZIP» dan ahora la versión más reciente. Si la
  página ya no existe, avisan y no descargan nada.
- Los errores de una página salen ahora en castellano, con el bloque y el campo en que están.

#### Bloques

- Un bloque que no se podía mostrar llegaba a dejar la página entera con un error de la aplicación. Ahora la página se
  ve sin ese bloque, y quien la edita encuentra un aviso en su lugar en la vista previa y en «Visual».
- Si había varios bloques «Fondos y colecciones» en una página, «Ver sus imágenes ampliadas» solo funcionaba en el
  primero, y no lo hacía si el primero no ampliaba las suyas. Ahora cada bloque abre sus propias imágenes, con su
  título.
- Al ampliar las imágenes de una colección sin miniaturas, el pie y el enlace a la ficha podían ser los de otra imagen.
  Ahora son siempre los de la que se ve.
- En «Fondos y colecciones», la portada tapaba el título cuando se había elegido que estuviera siempre visible. Ahora
  va en una franja al pie, y así aparece también en todas las tarjetas cuando no se usa ratón.
- En «Fondos y colecciones», las tarjetas sin imágenes ya no tienen «Abrir galería» cuando se ha elegido «Ver sus
  imágenes ampliadas».
- Las flechas, los puntos y los textos de los carruseles y de la tira de imágenes, y las flechas de la galería ampliada,
  no se distinguían sobre algunas fotos. Ahora se ven sobre cualquiera.
- Tampoco se distinguían siempre sobre la imagen de fondo el título de la caja de búsqueda, su enlace a la búsqueda
  avanzada y la «×» que cierra la búsqueda.
- En el móvil no se podían leer los menús de los filtros de la búsqueda avanzada en la caja de búsqueda, ni se veía el
  botón que quita un campo de la búsqueda experta. Ahora se ven los dos.
- En las imágenes ampliadas de una colección, los botones y el número de imagen podían tapar el pie de foto. Ahora se ve
  entero, también en el móvil.
- En la cuadrícula y en el mosaico, con «Mostrar las imágenes» y «Mostrar los títulos» desactivados, los elementos se
  quedaban sin nada. Ahora se ve el título, y los que no lo tienen no aparecen. En el mosaico sin imágenes, además, el
  título lleva a su enlace.
- En el texto enriquecido no se veían la línea de separación, la barra de las citas ni el fondo del código. Ahora
  aparecen.
