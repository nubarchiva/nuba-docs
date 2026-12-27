---
type: news
hide:
  - navigation
  - toc
---

# Novedades

Lo que cambia en cada versión de nubarchiva para quien la usa, de la más reciente a la más antigua.

Lo que cambia en el portal de difusión, con el que un archivo publica sus propias páginas, está en
[Novedades del portal de difusión](diffusion-portal.md).

<!-- versions:begin -->

Ir a una versión:

- **2026**: [2.26.20](#2.26.20) · [2.26.19](#2.26.19) · [2.26.18](#2.26.18)

<!-- versions:end -->

## 2.26.20 · 17 de diciembre de 2026 { #2.26.20 }

### Añadido

#### [Portal de difusión](../admin/diffusion-portal/index.md)

- El desplegable con buscador de la gestión sabe enseñar una lista en árbol: cada opción, sangrada según lo hondo que
  está y, al buscar, con el camino de las de encima en gris, que también se busca. Hoy solo lo usa «Dentro de», en el
  editor del portal de difusión.

### Cambiado

#### [Digitalizaciones](../archivist/digitizations/index.md)

- Lo que quita algo para siempre dice «Eliminar», como el resto de la aplicación, y no «Borrar»: el enlace
  «Eliminar la descripción» de los resultados, la eliminación en bloque de digitalizaciones, los avisos que impiden
  eliminar algo y el historial de cambios.

#### [Portal de difusión](../admin/diffusion-portal/index.md)

- Las pestañas de la gestión toman los colores del tema: las no elegidas, en gris, y la elegida, en su caja con una
  barra arriba en el color principal. Ya no cambian de color según dónde estén ni parecen pulsadas al recibir el foco.
  Hoy solo las usa el editor del portal de difusión.

#### [Importación y exportación](../admin/import-export/index.md)

- En Administración, el bloque de Archivo 3000 se llama «Importación desde Archivo 3000» y sus opciones dicen solo qué
  importan: «Descripciones», la primera, «Autoridades», «Ingresos» y «Valoraciones». El buscador del menú las sigue
  encontrando por «importación» y por «a3000».

### Corregido

#### [Búsqueda](../archivist/search/index.md)

- En el menú de acciones de la lista de resultados, «Realizar modificaciones sobre los resultados obtenidos ...»,
  «Exportar resultados de búsqueda ...» y «Solicitar préstamo/consulta» llevan su icono y quedan alineadas con las
  demás entradas.
- En el móvil, el menú de acciones y el de ordenar de la lista de resultados se ven enteros, dentro de la pantalla, y
  una entrada larga sigue en otra línea.
- Con un aspecto personalizado que trae su propia versión de Bootstrap, el menú de acciones de la lista de resultados
  ya no se queda estrecho: se ensancha hasta su entrada más larga y ningún texto se sale del recuadro.

#### [Descripción](../archivist/describe/index.md)

- «Eliminación definitiva de descripciones» ya no deja la pantalla bloqueada cuando el índice de búsqueda guarda
  descripciones que ya no existen: las retira del índice y elimina las demás.

#### Otros cambios

- Un botón desactivado, pulsado o con su menú abierto toma los colores del tema, y no el azul, el verde o el rojo de
  serie: en un tema rojo, el botón del menú de al lado de «Nueva página» del portal salía azul al abrirlo. También la
  paginación, las listas y las etiquetas.
- Las páginas ya no se quedan en blanco cuando no contesta el servidor de Internet del que se cargaban el JavaScript de
  Bootstrap y sus iconos: los sirve la propia aplicación, en la misma versión. No
  alcanza a la plantilla propia de una instalación que todavía los pide a ese servidor.

## 2.26.19 · 13 de diciembre de 2026 { #2.26.19 }

### Añadido

#### [Digitalizaciones](../archivist/digitizations/index.md)

- En el gestor de digitalizaciones, «Cambiar miniatura…» sustituye a «Regenerar miniatura» en el «⋮» de un fichero y
  deja generarla de nuevo o usar una imagen propia, que se reduce si es mayor que las demás miniaturas y avisa de lo
  que no encaja con ellas. Ninguna regeneración la cambia. Hace falta que el almacén admita escritura.
  En la guía: [Cambiar la miniatura de un fichero](../archivist/digitizations/change-file-thumbnail.md).
- Con un componente propio, que se instala junto a la aplicación web o al importador sin cambiar el producto ni su
  configuración, una instalación puede dar miniatura a un tipo de fichero que el producto no genera. Las variables de
  configuración de ese tipo las documenta el componente; en el importador DESAR valen sus valores por defecto.
- Con DjVuLibre instalado en el servidor, un DjVu subido al gestor de digitalizaciones recibe la miniatura de su primera
  página, también el índice de un documento con sus páginas en ficheros aparte, aunque llegue antes que ellas. Los subidos
  antes de esta versión la reciben al regenerar
  las que faltan. Sin DjVuLibre, «Regenerar miniaturas» dice que falta.
- La ruta de `ddjvu`, y la del programa con que un componente propio da miniatura a su tipo de fichero, se ponen en el
  fichero de configuración de la instalación, como las de `ffmpeg`, `pdftoppm` y `prlimit`: en Administración,
  «Variables de configuración» no deja darlas de alta, cambiarlas ni borrarlas.

#### [Mi perfil](../archivist/profile/index.md)

- «Cambiar mi contraseña», en el menú que abre el nombre de la cabecera: pide la contraseña actual y la nueva una
  sola vez, con un botón para ver lo escrito, y dice la regla antes de escribir. El navegador reconoce el formulario,
  propone una contraseña que cumple la regla y ofrece guardarla con el usuario.
  En la guía: [Cambiar mi contraseña](../archivist/profile/change-my-password.md).

#### [Usuarios y auditoría](../admin/users/index.md)

- Una instalación puede poner aparte algunos roles: en las fichas de usuario y de institución van juntos en una última
  columna, «Otros roles», donde se dan y se quitan; en el alta, en su propio grupo, y en el filtro de rol, al final, bajo ese rótulo.
  Sin roles declarados, todo sigue como estaba.
  En la guía: [Dar un rol de «Otros roles»](../admin/users/other-roles.md).
- Contraseña temporal: quien administra la genera en la ficha del usuario con «Asignar contraseña temporal» y la ve
  una sola vez, con un botón para copiarla, para comunicársela. Quien entra con ella tiene que sustituirla por una suya
  en «Cambia tu contraseña» antes de ir a ninguna otra página. La ficha dice si la contraseña es temporal.
  En la guía: [Pedir a un usuario una contraseña nueva: asignar una contraseña temporal](../admin/users/assign-temporary-password.md#asignar-una-contrasena-temporal).
- Bloqueo de la cuenta, encendido de serie: 5 fallos de contraseña en una hora la bloquean una hora. Sigue entrando
  desde un navegador donde ya entró. Quien administra la ve con el filtro «Bloqueados» y la desbloquea en su ficha.
  Cada instalación puede cambiar el tope y el tiempo, o apagarlo.
- Un fallo al entrar tarda siempre un cuarto de segundo, para que el tiempo de respuesta no diga si una cuenta existe ni
  si está bloqueada o desactivada.
- «Exigir cambio de contraseña», en la ficha del usuario, junto a «Asignar contraseña temporal»: la próxima vez que
  entre, el usuario tendrá que sustituir su contraseña en «Cambia tu contraseña», que le dice que se lo pide quien
  administra los usuarios. Hasta entonces conserva la actual.
  En la guía: [Pedir a un usuario una contraseña nueva: exigir un cambio de contraseña](../admin/users/assign-temporary-password.md#exigir-un-cambio-de-contrasena).
- Quien entra con su cuenta bloqueada desde un navegador donde ya entró ve un aviso que se queda hasta cerrarlo: le
  dice hasta cuándo no podrá entrar desde otros navegadores y que, si lo necesita antes, lo pida a quien administra
  los usuarios. Si puede desbloquear cuentas en la ficha de usuario, el aviso lleva «Desbloquear mi cuenta».

#### Otros cambios

- En Administración, «Buscar opción» deja a la vista las opciones cuyo nombre coincide con lo escrito, sin
  distinguir mayúsculas, tildes, «ñ» ni «ç», y con lo que coincide marcado. Basta con el comienzo de cada palabra. Sale
  con más de ocho opciones; «/» lleva a ella, y las flechas recorren las opciones y las columnas.
- En Administración, «Buscar opción» encuentra también las opciones por palabras que no están en su nombre, como un
  formato o la palabra corriente de lo que hacen: «xls» o «excel» encuentran la importación desde hoja de cálculo, y
  «borrar», la eliminación definitiva de descripciones y la depuración de autoridades.

### Cambiado

#### [Consultar el catálogo](../visitor/index.md)

- En el catálogo público, los adjuntos de una ficha se entregan por partes: un PDF preparado para la web enseña su
  primera página sin descargarse entero, y una descarga cortada continúa donde se quedó. Se nota con el almacén de
  ficheros de la instalación; con un almacén remoto, los adjuntos se siguen entregando enteros.
- En el catálogo público, el vídeo y el audio se reproducen con el reproductor del navegador, bajo el nombre del
  archivo. El vídeo enseña su miniatura antes de empezar y salta a cualquier punto. Lo que no reproduce, como un AVI,
  ofrece descargarlo. El aviso de un adjunto que no se puede cargar dice qué hacer.
- «Ayuda», en el catálogo público, abre en una pestaña nueva la página de la guía de usuario que explica cada
  pantalla, en lugar de la ayuda antigua de la aplicación, que se retira. Ahora también funciona en la búsqueda
  experta y el cuadro de fondos. Los enlaces a la ayuda antigua llevan a la guía.

#### [Búsqueda](../archivist/search/index.md)

- Siete avisos y descripciones dicen lo mismo sin repetir tres veces una palabra: en la modificación masiva, la
  búsqueda experta, la importación desde XML y la configurable, la subida con la cuota agotada y la pestaña
  «Configuración» de la hoja de importación.

#### [Digitalizaciones](../archivist/digitizations/index.md)

- En el gestor de digitalizaciones y en «Gestión de recursos», el aviso de lo que no se puede abrir dice cuántos
  ficheros no se pueden mostrar y cómo se llaman, y pide que los revise quien administra el servidor. El motivo ya no
  sale en el aviso: va al log. El texto, más oscuro, se lee mejor.
- En el mosaico del gestor de ficheros, como el de digitalizaciones, la miniatura llena una zona de imagen cuadrada en
  la tarjeta, ampliada entera, sin recortarse, y la casilla de marcar y el «⋮» van en una franja encima, sin taparla.
- Tras «Generarla de nuevo», el gestor lleva el fichero a la vista y su tarjeta o su fila quedan realzadas, con un
  indicador de carga junto a «Generando miniatura…», hasta que llega la nueva. El lector de pantalla anuncia cuándo
  empieza y cuándo está lista.
- Con DjVuLibre instalado, un DjVu y un PDF con el mismo nombre en una carpeta, como `acta.djvu` y `acta.pdf`, comparten
  la miniatura del DjVu, en lugar de la del PDF, al guardar el DjVu o al rehacerla.
- Una imagen subida al gestor de digitalizaciones con el nombre de la miniatura de un fichero que ya está, como
  `minfoto.jpg` junto a `foto.jpg`, se reduce si es mayor que las demás miniaturas, y un aviso lo dice al terminar
  la subida. La que no se puede leer como imagen se guarda como llega, también con su aviso.
- En el gestor de digitalizaciones, la previsualización de un fichero es una ventana grande con sus datos,
  «Descargar» y «Más acciones». «‹ ›» o las flechas del teclado pasan al fichero anterior o siguiente de la lista.
  Al cerrarla, la lista enseña marcado el último visto. Un fichero sin vista previa enseña su icono o su extensión.
- En el gestor de digitalizaciones ya no está el panel «Detalles». Un clic en la fila o en la tarjeta solo la marca; el
  nombre, o la miniatura en el mosaico, abre: un fichero se previsualiza y en una carpeta se entra. El doble clic ya no
  abre nada.
- En el gestor de digitalizaciones, las estadísticas de una carpeta se ven con «Ver estadísticas» de su menú «⋮», en
  una capa sobre la lista: ficheros, subcarpetas, tamaño total y recuento por tipo, también de sus subcarpetas.
  En la guía: [Ver las estadísticas de una carpeta](../archivist/digitizations/folder-statistics.md).
- En el gestor de digitalizaciones, el «⋮» de cada fila se ve siempre, sin tapar el tamaño, y en el mosaico su menú
  abierto no se esconde al sacar el ratón. A 1366 px se ve «Tamaño» con el árbol abierto, y «Seleccionar todo» se
  alinea con las filas.

#### [Mi perfil](../archivist/profile/index.md)

- El nombre de la cabecera abre un menú con «Mi perfil» y «Cambiar mi contraseña», en lugar de llevar al perfil. El
  perfil ya no cambia la contraseña ni la pide para guardar el nombre.

#### [Usuarios y auditoría](../admin/users/index.md)

- Con el bloqueo encendido, cambiar la propia contraseña deja como navegador de confianza el navegador desde el que se
  cambia: con la cuenta bloqueada, el usuario sigue entrando desde él. Los demás navegadores dejan de valer, como
  antes.
- Quien administra ya no escribe la contraseña de otro usuario: al crearlo, la aplicación genera una temporal, y en
  su ficha «Cambiar contraseña» pasa a ser «Asignar contraseña temporal».
- La entrada dice a quién escribir si se olvida la contraseña, con el contacto de la instalación, y tutea como el
  resto de la aplicación. Donde ningún rol puede abrir la pantalla de usuarios, y por tanto nadie puede asignar una
  contraseña temporal, la entrada da solo la dirección, sin prometer una temporal.
- Toda contraseña nueva, la que pone el propio usuario o quien administra, tiene que tener al menos 8 caracteres.
  Cada instalación puede pedir más y exigir mayúsculas, minúsculas y números. Las que ya están guardadas siguen
  valiendo.
- «Ayuda», en la lista y en la ficha de usuarios, abre en una pestaña nueva su página de la guía de usuario pública
  (`docs.nubarchiva.es`), en lugar de la ayuda que traía la aplicación. La lista lleva a «Encontrar un usuario», la
  ficha a «Cambiar los roles de un usuario» y el alta a «Crear un usuario».
- La ficha de un usuario de Administración enseña sus archivos o instituciones y roles en una tabla, un rol por
  columna, donde se asignan o quitan varios de una vez. El nombre, la contraseña, la activación y la eliminación están
  en la ficha, y al crear un usuario se eligen ya sus archivos o instituciones y roles.
- La lista de usuarios deja de enseñar los iconos de ver, editar y eliminar de cada fila: la ficha se abre pulsando
  la fila.

#### [Importación y exportación](../admin/import-export/index.md)

- Los programas de importación ya no cargan las definiciones con que la ficha dice si una descripción sale en el
  catálogo público y por OAI: pasan a la aplicación web, la única que las usa.
- Administración reparte sus opciones en bloques nuevos: «Importación y exportación», «Archivo 3000», «Imágenes y
  digitalizaciones», «Difusión», «Configuración de la descripción», «Usuarios y auditoría», «Operaciones sobre los
  datos» y «Sistema». Cada persona ve las mismas opciones, en columnas según el ancho de la pantalla. Seis rótulos
  pierden las mayúsculas en mitad.
- Al importar desde Archivo 3000 o al recoger de un repositorio OAI, el seguimiento cuenta en una sola línea los errores
  y los avisos del proceso. Antes, al importar desde Archivo 3000, nombraba los primeros registros con campos que no se
  importan, y al recoger de OAI, cada descripción que no se ha podido pedir.
- Las importaciones desde Archivo 3000 y las recolecciones OAI con errores o avisos enseñan su informe bajo el
  seguimiento y en «Ver informe» de Tareas de larga duración: cada problema con su registro, el filtro por tipo y la
  descarga. Antes solo lo tenía la hoja de cálculo.

#### Otros cambios

- Los desplegables con buscador, como los de las pantallas de métricas, los filtros de institución y de rol de los
  usuarios o las instituciones del alta de un usuario, enseñan todas sus opciones al abrirse, y al escribir, todas las
  que coinciden. Antes enseñaban las 50 primeras y pedían
  escribir para acotar.
- En el móvil, las páginas sin barra de menú, como la entrada, enseñan la cabecera con el logotipo y el nombre de la
  instalación, ajustada al ancho de la pantalla; antes no salía.
- Una skin que pone la acción antes que «Cancelar» en sus diálogos lo elige ahora con
  `dialogButtons.first=action` en su `DialogButtons_<skin>.properties`; el token de estilo de la 2.26.18 ya no tiene
  efecto.
- En Administración, las opciones de cada bloque van por orden alfabético, también las que añaden los módulos y la
  instalación, que antes iban al final en un orden que podía cambiar de un arranque a otro. Un módulo o una
  instalación puede poner las suyas delante.

### Corregido

#### [Consultar el catálogo](../visitor/index.md)

- En el catálogo público, las sugerencias de búsqueda y el filtro de las listas de autoridades no distinguen ya la «ñ»
  de la «n», la «ç» de la «c» ni letras como la «ã» de «João»: «penalba» encuentra «Peñalba». Una sugerencia larga
  escrita sin tildes ya no sale vacía.
- Las facetas, el cuadro de clasificación y lo demás que se carga después de la página ya no dan «Error de aplicación»
  cuando su petición llega sin la cookie de sesión, como la hacen los rastreadores, o se repite. Además, aparecen en
  cuanto la página está lista, sin el segundo de espera de antes.
- En la ficha del catálogo público, «Más información» abierto sin JavaScript, como lo hacen los rastreadores,
  muestra la ficha con la información abierta en lugar de «Error de aplicación».
- El catálogo público ya no deja abierto el fichero de un adjunto o de una miniatura cada vez que un navegador que lo
  tiene guardado pregunta si ha cambiado. Con visitas que repiten, el servidor podía quedarse sin ficheros que abrir y
  dejar de servir.
- En la ficha del catálogo público se ven la imagen, su miniatura y el documento DjVu con apóstrofo o «&» en el
  nombre, como «Carta d'Elena & Juan.jpg». Hasta ahora el visor de imágenes decía que no se había podido cargar, y
  con OpenSeadragon o en un DjVu el visor se quedaba en blanco.
- En los resultados y en la búsqueda avanzada, en el móvil, los botones «Filtrar», «Menú contenido» y «Menú archivos» se
  leen: su texto salía en blanco sobre blanco.

#### [Descripción](../archivist/describe/index.md)

- En el formulario de una descripción, el visor enseña y descarga una imagen recién vinculada o subida sin esperar a
  guardar la descripción. Hasta ahora decía que no se había podido cargar.
- En el formulario de una descripción, el orden elegido para los ficheros recién subidos se conserva al guardar.
  Hasta ahora, al volver a abrir la descripción, salían en el orden en que se subieron.

#### [Autoridades](../archivist/authorities/index.md)

- En la gestión, los filtros de autoridades, del selector de autoridades, de «Variables de configuración», de
  expurgos y de préstamos no distinguen ya tildes, «ñ» ni «ç»: «penalba» encuentra «Peñalba». Los «%» y
  «_» escritos se buscan tal cual.
- En esos mismos filtros, un texto entre comillas se busca tal como se escribe, con sus tildes, «ñ» y «ç», aunque
  sin distinguir mayúsculas. Así «"Carinena"» encuentra una autoridad dada de alta sin «ñ», y no «Cariñena», para
  corregirla.

#### [Valoraciones](../archivist/disposals/index.md)

- Una ficha cuyo bloque repetible lleva el enlace al expurgo vuelve a abrirse, en alta y en edición, y guarda el enlace
  de cada bloque. Desde 2.25.6.1 daba «Error de aplicación».

#### [Digitalizaciones](../archivist/digitizations/index.md)

- Al vincular digitalizaciones o subir ficheros en el formulario de una descripción, sus miniaturas se ven en cuanto
  se añaden a la lista, sin guardar ni volver a entrar. Hasta ahora salía el icono del tipo de fichero. La de un
  fichero recién subido sale si ya está generada al pintarse la lista.
- Dos digitalizaciones de una carpeta con el mismo nombre y distinta extensión, como un PDF y su JPEG, comparten
  miniatura. Al borrar una, la otra ya no pierde la miniatura puesta a mano: se borra con la última.
- Con la memoria de existencia del almacén de digitalizaciones encendida
  (`resource.store.attachments.exists.cache.ttl-seconds` mayor que 0), una miniatura recién generada se ve en cuanto
  existe, y otra regeneración ya no la cuenta como generada de nuevo.
- Un PDF del gestor de digitalizaciones tiene miniatura aunque a su lado haya una imagen con el mismo nombre que la
  aplicación no puede leer, como `plano.jpg` sin permiso de lectura junto a `plano.pdf`: sale del PDF. Antes se
  quedaba sin ella, y al regenerarla decía que la tapaba la imagen. El log nombra la imagen.
- En el formulario de una descripción, los adjuntos añadidos uno tras otro se pueden ordenar antes de guardar. Hasta
  ahora «Bajar» salía desactivado en todos ellos.
- Al mover o renombrar una de dos digitalizaciones que comparten miniatura, como un PDF y su JPEG, la que se queda ya
  no pasa a verse con el icono: conserva la miniatura puesta a mano o el gestor le genera la suya, y la que se va
  tiene la propia.
- Si la miniatura puesta a mano desaparece del disco, la que el gestor genera en su lugar ya no se trata como puesta a
  mano: «Cambiar miniatura» deja de avisar de que no se podrá recuperar.
  En la guía: [Cambiar la miniatura de un fichero](../archivist/digitizations/change-file-thumbnail.md).
- Con las miniaturas de calidad alta (`opac.web.thumbnailHigherQuality`), la aplicación cuenta la memoria de la
  miniatura de un PDF hasta que termina de escribirla, como la de una foto. Con la memoria justa, generar varias a la
  vez ya no puede agotarla.
- En el gestor de digitalizaciones, Intro en el campo del nombre de «Renombrar digitalización», «Renombrar carpeta» y
  «Nueva carpeta» hace lo mismo que el botón del diálogo, con sus mismos avisos. Hasta ahora no hacía nada y había que
  pulsar el botón.
- En el formulario de una descripción, tras «Subir» o «Bajar» un adjunto, sus miniaturas siguen abriendo el visor y el
  foco se queda en el botón pulsado, para seguir moviéndolo con el teclado. Hasta ahora las miniaturas no abrían el
  visor hasta recargar la página y había que volver a buscar el botón.
- Al subir varios ficheros a la vez, cada uno que no se sube tiene su aviso con el motivo, aunque los demás sigan
  subiéndose. Hasta ahora, el que superaba el tamaño máximo de su tipo se descartaba sin aviso. El aviso del tamaño
  dice el máximo con su unidad; antes, solo un número.
- En el gestor de digitalizaciones, los tamaños llevan la coma decimal y las unidades de un explorador de ficheros:
  «1,9 MB» en lugar de «1.9 MiB». Así salen en la lista, el mosaico, la previsualización, las estadísticas de una
  carpeta, el uso del almacén y los avisos de la subida.
- En la lista del gestor de digitalizaciones, un fichero sin miniatura, como un DOCX o un CSV, enseña el icono de su
  tipo o un hueco en su sitio. Los nombres de ficheros y carpetas quedan alineados y todas las filas miden lo mismo.
  Marcar una fila ya no baja 2 px lo que hay bajo la barra.
- En las estadísticas de una carpeta, los ficheros sin extensión y los ocultos cuentan juntos como «Sin extensión», en
  lugar de «?» o de su nombre en mayúsculas. Un fichero oculto tampoco tiene tipo en la columna «Tipo» ni al ordenar por
  tipo.

#### [Usuarios y auditoría](../admin/users/index.md)

- Las listas de usuarios y de instituciones de Administración encuentran lo escrito sin tildes en los nombres que las
  llevan: «altorricon» encuentra «Altorricón». Antes había que escribir cada tilde. Vale también para el usuario y el código.
- El nombre de un usuario admite hasta 100 caracteres, en lugar de 60, para que quepa un nombre completo con dos
  apellidos compuestos. «Mi perfil» ya no da «Error de aplicación» con un nombre largo: como la ficha y el alta de
  usuarios, no deja escribir más y, si llega uno más largo, lo dice sin guardarlo.

#### [Configuración de la descripción](../admin/description-setup/index.md)

- «Vaciar caché de segundo nivel», en Administración → Base de datos, vacía también la caché de consultas. Tras un
  cambio directo en la base de datos, la búsqueda y las listas de valores ya no contestan «Error de aplicación».

#### [Importación y exportación](../admin/import-export/index.md)

- La importación que actualiza una descripción le conserva las fechas de creación, de expurgo y de borrado que el
  fichero no trae. Las perdían el XML y, en la hoja de cálculo, el CSV y las remisiones, las filas sin `idItem` o
  con la celda de la fecha vacía. Las fechas ya perdidas no se recuperan.
- Al importar desde Archivo 3000, un campo sin etiqueta ya no detiene la importación: ese campo no se importa, y el
  resto del registro y los demás registros, sí. El seguimiento de la importación avisa de cada campo así, con el
  número del registro y el contenido del campo.

#### Otros cambios

- En Administración, «Descargar ficheros de Log» ya no lista como registros los enlaces rotos o en bucle ni los
  ficheros sin permiso de lectura, que fallaban al descargarlos: los nombra debajo de la lista y pide que los revise
  quien administra el servidor. El motivo va al log.
- La cabecera del aspecto por defecto sale siempre como se rehízo en 2.26.17, con la barra de menú en una fila desde
  1024 píxeles y plegada por debajo, y el hueco de la izquierda libre para el logotipo de la institución. Según el
  servidor, podía salir la anterior, con el logotipo de nubarchiva a la izquierda.
- Los desplegables con buscador de toda la aplicación encuentran lo escrito sin tildes: en «Rol», «publico» encuentra
  «Público». Ellos, las listas de usuarios y de instituciones y las tablas de roles de las fichas tampoco distinguen
  la «ñ» de la «n» ni la «ç» de la «c»: «penalba» encuentra «Peñalba».
- En Administración, un bloque del que no puedes abrir ninguna opción ya no sale con solo su título.
- El pie de cada página dice «© nubarchiva» con el año en curso en lugar de 2021, y cambia solo al empezar el año. Las
  instalaciones que ponen su propio texto en `opac.web.applicationCopyright` lo conservan.
- El pie ya no lleva los sellos de conformidad WAI-AA y XHTML 1.0, que nadie comprobaba. Tampoco en las plantillas
  propias de una instalación que les reservan sitio.
- En los formularios que se abren en un diálogo, el tabulador recorre los botones en el orden en que se ven, de
  izquierda a derecha.
- En Variables de configuración, «Restaurar valor por defecto» y el alta de una variable de lista escriben su valor por
  defecto sin corchetes y se guarda con sus elementos. Un valor por defecto vacío, como el de una lista vacía, se lee
  «Vacío» y no se ofrece restaurarlo; antes, en una lista, se guardaba «[]».
- Quien recorre la aplicación con el teclado ve dónde está: enlaces, botones, pestañas, casillas e imágenes enlazadas
  llevan un contorno bien visible en lugar del halo claro que apenas se distinguía.
  Los campos de texto siguen igual. Con el ratón no cambia nada. Cada instalación puede ajustar el contorno en su
  tema.

## 2.26.18 · 3 de diciembre de 2026 { #2.26.18 }

### Añadido

#### [Ingresos](../archivist/submissions/index.md)

- Al terminar «Crear descripciones» en una remisión, la página de seguimiento muestra el resultado de la importación con
  los avisos de cada fila, como Importación desde hoja de cálculo.

#### [Digitalizaciones](../archivist/digitizations/index.md)

- «Regenerar miniaturas» genera las miniaturas que faltan de las digitalizaciones, también las de los PDF subidos antes
  de que tuvieran miniatura, sin cambiar las que existen ni las puestas a mano. Se lanza desde el gestor de
  digitalizaciones. Hace falta que el almacén admita escritura.
- Al terminar, «Regenerar miniaturas» muestra los ficheros de los que no ha podido generar la miniatura, con su carpeta,
  el problema y qué hacer, y deja descargar la lista en un CSV. En él, una celda que empieza por «=», «+», «-» o «@»
  lleva un apóstrofo delante para que no se tome por una fórmula.
- Al subir un vídeo MP4, la ficha, el mosaico y el gestor de digitalizaciones muestran la miniatura de uno de sus
  fotogramas. Hace falta tener `ffmpeg` en el servidor; sin él, el vídeo sigue con el icono de su tipo y el registro
  dice por qué. Para los MP4 ya subidos, se lanza «Regenerar miniaturas».
- Un vídeo MP4 que necesita más de 2 GB de memoria para leerse, que no es el caso de los corrientes, sigue con el icono
  de su tipo, para no dejar sin memoria al servidor. Hace falta tener `prlimit` en él.
- Con Poppler instalado en el servidor, tienen miniatura también muchos de los PDF con los que la aplicación no podía, por
  la memoria o el trabajo que piden, y las imágenes JPEG 2000 de un PDF se ven en la suya. Para los ya subidos sin
  miniatura, se lanza «Regenerar miniaturas».
- Cada instalación puede elegir con qué se genera la miniatura de los PDF y de los MP4, de qué página y de qué segundo,
  o no generarla, con las variables de configuración `resource.store.thumbnails.*`.
- Cada instalación puede elegir el tamaño y la calidad de las miniaturas, cuánto espera la subida a la de un PDF o un
  vídeo y los topes de memoria y de tiempo con que se generan, con las variables de configuración
  `resource.store.thumbnails.*`. Sin tocarlas, salen igual que antes, y las que ya existen cambian solo al
  rehacerlas.
- «Regenerar miniaturas» puede rehacer también las que ya existen, con el tamaño y la calidad configurados, sin tocar
  las puestas a mano ni las que reconoce como hechas con otra herramienta, que la página y el CSV nombran con su motivo.
  La que falla conserva la anterior. Una carpeta que no se puede abrir no detiene la regeneración.
- «Regenerar miniaturas» se puede detener: se para antes de la siguiente digitalización y conserva lo hecho. Para
  seguirla, la página propone una fecha, y con ella solo se rehacen las miniaturas generadas antes. Se detiene sola si
  el servidor llega a su espacio libre mínimo, y el resumen dice por qué y cuántas digitalizaciones ha revisado.
- En el gestor de digitalizaciones, «Regenerar miniatura» del «⋮» de un fichero rehace su miniatura con el tamaño y la
  calidad configurados, o la genera si falta, y se ve sin recargar la página. No toca la puesta a mano ni la hecha con
  otra herramienta, y lo avisa. Solo está si el almacén de digitalizaciones admite escritura.
- En el gestor de digitalizaciones, «Regenerar miniaturas» regenera las de una carpeta, de la selección o, desde el «⋮»
  de «Inicio» del árbol, de todo el almacén. Una franja da el avance, «Detener» y el resultado, o avisa si no ha
  terminado. La lanza quien entra en el gestor, salvo que se limite el permiso `thumbnailBatchRegeneration` de
  `adminAuthorizations`.
- Las fotos que se suben a la vez comparten ahora con los PDF la memoria con que se leen, y pueden esperar turno, sobre
  todo con miniaturas grandes.

#### [Publicación en el OPAC](../archivist/opac/index.md)

- En la ficha de una descripción, quien puede editarla ve si la encuentra quien visita el catálogo público sin
  identificarse. Se nota en las instalaciones con catálogo público.
- Una instalación sin instituciones puede abrir su catálogo público, el que se consulta sin identificarse. Se enciende
  con la variable de configuración `opac.namespace.enabled`, que viene apagada, y necesita el usuario con el que se
  consulta, `opac.namespace.user.login`, y los roles que puede tener, `opac.namespace.user.allowedRoles`. El catálogo se
  ve en `/app/opac/`, y el prefijo `opac` se cambia con `opac.namespace.prefix`.

#### [Usuarios y auditoría](../admin/users/index.md)

- La lista de usuarios de Administración dice cuándo entró cada usuario por última vez y se ordena por ello. Se filtra
  por quien ha entrado en los últimos 30 días, quien lleva más de 6 meses o un año sin entrar y quien nunca ha entrado.
  De los usuarios anteriores no consta hasta que vuelven a entrar.
- La ficha de un usuario de Administración dice su fecha de alta y el día y la hora de su último acceso.

#### [Importación y exportación](../admin/import-export/index.md)

- Cada instalación puede elegir los caracteres que separan varios valores en una celda de las hojas de cálculo y los
  CSV, con las variables de configuración `import.cell.repeatedValueSeparator` e
  `import.cell.repeatedSubfieldSeparator`. Por defecto son `#` y `|`.
- La hoja generada desde un formulario indica en el título de cada columna si admite varios valores y con qué carácter
  se separan, por ejemplo «Digitalizaciones (varios, separados por #)».
- La importación por hoja de cálculo admite hojas guardadas como .xlsx, además de las .xls, y el aviso de un fichero que
  no es una hoja de cálculo nombra los dos formatos.
- El informe de resultados de una importación y los de «Comprobar hoja» y «Comprobar fichero» se descargan con el nombre
  del fichero delante, para que queden junto a él.
- Administración → «Hojas de cálculo plantilla» avisa al abrirse si el almacén de las hojas no está disponible, y
  entonces no deja añadir ni cambiar ninguna. La importación por hoja de cálculo también avisa.
- Cada instalación puede elegir qué tipos de aviso no quiere ver al importar una hoja de cálculo o un CSV, con la
  variable de configuración `import.cell.hiddenWarnings`. Los errores salen siempre.
- Al comprobar o importar una hoja creada con «Generarlo desde un formulario», un aviso indica la celda con varios valores
  que el formulario no admite, o con otro separador. Las hojas anteriores avisan cuando se vuelven a generar desde
  «Editar».
- Al comprobar o importar una hoja generada desde un formulario, un aviso indica la fila con datos que el formulario no
  admite a la vez, como una fecha única y un rango.
- Al comprobar o importar una hoja de cálculo o un CSV, un aviso indica la descripción que tendría más de un autor o
  productor principal.

### Cambiado

#### [Ingresos](../archivist/submissions/index.md)

- «Crear descripciones» en una remisión importa la hoja como Importación desde hoja de cálculo: aplica los valores
  comunes de «Configuración» y, al repetirla, las descripciones que ya existen conservan su formulario, nivel, archivo,
  superior, estado y visibilidad.
- Una remisión ya importada con una hoja que traía su propio origen crea otra vez sus descripciones al repetirla. Las
  creadas antes no cambian.
- Tras actualizar, al repetir «Crear descripciones» en una remisión importada antes con una hoja sin origen propio y
  valores comunes o datos de la descripción en «Configuración», sus descripciones pierden la fecha de creación, las
  digitalizaciones y la sede de «Configuración» y lo editado, salvo estado, visibilidad, formulario, nivel y superior.
  Solo pasa la primera vez.

#### [Digitalizaciones](../archivist/digitizations/index.md)

- En el gestor de digitalizaciones, tras subir ficheros la lista sigue donde estaba, con la vista y el detalle abierto.
  Los nuevos aparecen en su sitio, y la miniatura nueva de un homónimo o la puesta a mano se ve sin recargar, también
  al renombrar un fichero con el nombre de la miniatura de otro.
- En una instalación sin instituciones, Administración ya no tiene «Regenerar miniaturas». Las miniaturas se regeneran
  desde el gestor de digitalizaciones, también las de todo el almacén.
- La subida de un PDF o un vídeo MP4 espera su miniatura tres segundos como mucho, salvo que haya cien pendientes. Si
  tarda más, el fichero se ve con el icono de su tipo, y el gestor de digitalizaciones avisa y muestra la miniatura en
  cuanto está. Pasados diez minutos, hay que volver a abrir la carpeta.
- Una instalación con su propia regla de miniaturas la da ahora sustituyendo el bean `attachmentsThumbnailConvention`.
  Si sustituía `resourceThumbnailGenerator`, el gestor de digitalizaciones, la generación y «Regenerar miniaturas»
  siguen la regla del producto, y solo la ficha y el visor usan la suya.
- Regenerar PDF escaneados pide libres unos 125 MB por PDF con miniaturas de 2000 píxeles, unos 35 con 1200, unos 10
  con 800 y menos con miniaturas más pequeñas: con 2000, la aplicación necesita 1 GB para generarlas todas ella misma.

#### [Usuarios y auditoría](../admin/users/index.md)

- La lista de usuarios de Administración se filtra al escribir o al elegir: nombre o usuario, institución o archivo, rol
  y estado, con los activos de entrada. Dice cuántos usuarios cumplen los filtros, resume las instituciones o archivos
  y los roles de cada uno y lleva un paginador nuevo. Cada página sale enseguida.

#### [Importación y exportación](../admin/import-export/index.md)

- Al importar una hoja de cálculo o un CSV, una barra invertida delante de un separador hace que forme parte del valor,
  también en los atributos y en las columnas que declaran su propio separador.
- La hoja generada desde un formulario y la exportación de una búsqueda se descargan como .xlsx; cada instalación puede
  seguir con .xls si cambia su variable de configuración. Las hojas generadas antes siguen en .xls hasta que se vuelven
  a generar desde «Editar».
- El resumen del informe de una importación dice «con problemas» en vez de «con avisos» y, si se ha rechazado alguna
  fila, cuántas no se han importado.

#### Otros cambios

- En los diálogos que piden confirmar, «Cancelar» va a la izquierda y la acción a la derecha, con su nombre en lugar
  de «Aceptar», como «Eliminar campo». Tienen el mismo orden los selectores de contenido, la subida de ficheros,
  exportar a PDF, ordenar los resultados y los formularios abiertos en un diálogo. Una skin lo invierte con
  `--nb-modal-actions-direction`.

### Corregido

#### [Búsqueda](../archivist/search/index.md)

- Con un módulo que aporta acciones a la lista de resultados y al cuadro de clasificación, como el portal de difusión,
  pasar el ratón por una fila o un nivel, o llegar a ellos con el teclado, ya no los alarga ni mueve su texto.

#### [Ingresos](../archivist/submissions/index.md)

- Una remisión importa sus descripciones siempre con su propio origen, así que ya no cambia las de otra remisión
  importada con la misma hoja.
- Una remisión guarda siempre su número de ingreso en sus descripciones, y el resultado avisa en la fila que traía
  otro.
- Al adjuntar la hoja de una remisión, el selector muestra también las hojas .xlsx, como la generada desde un
  formulario, y su texto ya no dice «(XLS)».
- Sin ser administrador, la fila de una hoja o remisión que cambia una descripción a la que no tienes acceso se
  rechaza con un error, que «Comprobar hoja» muestra antes; el resto se importa, sin marcar como eliminadas las que
  faltan, y el informe lo avisa. La fila nueva rechazada gasta su número del contador de «Configuración».

#### [Digitalizaciones](../archivist/digitizations/index.md)

- Con menos memoria de la que piden las miniaturas configuradas, subir o regenerar PDF escaneados ya no agota la
  memoria. Lo que la aplicación no puede generar con la memoria libre lo genera Poppler, más despacio; sin Poppler, el
  fichero queda con el icono de su tipo y «Regenerar miniaturas» dice qué hacer.
- El gestor de digitalizaciones abre en segundos una carpeta con cientos de fotos, y «Regenerar miniaturas» empieza
  enseguida y se detiene al momento. Antes podía tardar minutos en las dos cosas.
- El árbol del gestor de digitalizaciones despliega antes una carpeta cuyas subcarpetas tienen miles de ficheros.
- Al subir un fichero con el mismo nombre que otro y otra extensión, o al poner una miniatura a mano, el gestor de
  digitalizaciones muestra la miniatura nueva sin recargar la página.
- Una carpeta con un enlace roto, en bucle o a una carpeta que la contiene ya se ve en el gestor de digitalizaciones,
  con un aviso que nombra el enlace. Antes no se podía cargar o repetía su contenido. «Regenerar miniaturas» revisa el
  resto de la carpeta y nombra el enlace en su lista y en el CSV.
- Mientras se generaba la miniatura de un PDF lento, el gestor de digitalizaciones mostraba un fichero temporal como
  uno más.
- La miniatura de un PDF o un vídeo que tarda ya no sustituye a la de la imagen del mismo nombre que se sube mientras
  tanto ni a la que se pone a mano, ni queda suelta si entonces se borra, se renombra o se mueve el fichero.
- Con una imagen y un PDF del mismo nombre y sin miniatura, la que muestra el gestor sale de la imagen aunque el PDF se
  vea antes.
- Parar la aplicación mientras se genera la miniatura de un PDF ya no la deja en blanco: la miniatura se genera después,
  al mostrar el PDF en el gestor de digitalizaciones o con «Regenerar miniaturas».
- Un PDF al que le falta el final, como el que se corta al copiarlo, ya no recibe una miniatura en blanco cuando de su
  primera página no queda nada que dibujar: al subirlo se muestra con el icono de su tipo y, al rehacer las miniaturas
  que existen, conserva la que tenía.
- Una foto JPEG o una imagen JBIG2 cortadas antes de su imagen ya no reciben una miniatura gris o en blanco: al subirlas
  se muestran con el icono de su tipo y, al rehacer las miniaturas que existen, conservan la que tenían.
- Sin Poppler en el servidor, un PDF con imágenes JPEG 2000 ya no deja un error en el log de la aplicación. En su
  lugar, un aviso dice que su miniatura está incompleta y que con Poppler saldría entera.
- En Administración, «Variables de configuración» ya no deja dar de alta, cambiar ni borrar la ruta de `ffmpeg`,
  `pdftoppm` ni `prlimit`, los programas que el servidor ejecuta para generar las miniaturas de los vídeos y los PDF. Se
  configuran en el fichero de configuración de la instalación.

#### [Usuarios y auditoría](../admin/users/index.md)

- La ficha de un usuario ya no enseña los rótulos «Cuenta no expirada», «Cuenta no bloqueada» y «Credenciales no
  expirados», que salían sin casilla y no correspondían a ningún dato.

#### [Importación y exportación](../admin/import-export/index.md)

- Al elegir en la hoja generada una opción del desplegable que contiene «#», «|» o «\», se guarda entera.
- Al importar una hoja de cálculo o un CSV, un aviso indica qué columna declara un separador y además continúa el
  campo anterior o junta varios subcampos. Al elegir la hoja ya no sale un error de la aplicación.
- Los errores de la cabecera de una hoja de cálculo indican qué columna hay que corregir y cómo, sin mandar a la
  plantilla original.
- Al elegir una hoja de cálculo que no es de importación, o vacía, un solo error lo indica, en lugar de uno por
  columna.
- Al elegir, comprobar o importar una hoja de cálculo, un aviso indica el valor de «Configuración» que no es uno de los
  previstos.
- Volver a importar sin cambios una hoja con datos de la descripción, como las digitalizaciones, o valores comunes en
  «Configuración», o una hoja, un CSV o un XML tras cambiar a mano el estado, ya no reescribe las descripciones ni borra
  lo editado. Tras actualizar, las creadas así y no vueltas a importar se reescriben otra vez.
