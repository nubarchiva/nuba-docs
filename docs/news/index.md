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

- En el editor del portal, el campo «Dentro de» muestra las páginas en forma de árbol. Al buscar una, aparecen también
  las que tiene por encima, y se puede buscar por el nombre de cualquiera de ellas.

### Cambiado

#### [Portal de difusión](../admin/diffusion-portal/index.md)

- Las pestañas del editor cambiaban de color de un sitio a otro, y la que recibía el foco parecía pulsada. Ahora son
  iguales en todos, con los colores del tema: la que está abierta tiene una barra del color principal y las demás van en
  gris.

#### [Importación y exportación](../admin/import-export/index.md)

- En Administración, el apartado «Archivo 3000» se llama ahora «Importación desde Archivo 3000», y sus opciones, que
  repetían ese nombre, son «Descripciones», «Autoridades», «Ingresos» y «Valoraciones». En «Buscar opción» se siguen
  encontrando por «importación» y por «a3000».

#### Otros cambios

- Donde la aplicación decía «Borrar» para algo que se quita definitivamente, ahora dice «Eliminar», como en el resto.
  Cambia en el icono «Eliminar la descripción» de los resultados, en la eliminación de varias digitalizaciones a la vez,
  en los avisos de que algo no se puede eliminar y en el historial de cambios.

### Corregido

#### [Búsqueda](../archivist/search/index.md)

- En el móvil, el menú de acciones de los resultados y el de ordenarlos salían cortados. Ya se ven enteros.
- En las instalaciones con un tema propio que trae su versión de Bootstrap, el menú de acciones de los resultados era
  demasiado estrecho y los textos se salían del recuadro. Ahora se adapta al más largo.
- En ese mismo menú, «Realizar modificaciones sobre los resultados obtenidos ...», «Exportar resultados de búsqueda ...»
  y «Solicitar préstamo/consulta» no tenían icono y quedaban desalineadas. Ya están como las demás.

#### [Descripción](../archivist/describe/index.md)

- «Eliminación definitiva de descripciones» se quedaba bloqueada si en el índice de búsqueda seguía habiendo
  descripciones que ya no existían. Ahora las quita del índice y elimina las demás.

#### [Mantener la instalación](../operate/index.md)

- El JavaScript de Bootstrap y sus iconos se cargaban desde un servidor de Internet. Ahora están incluidos en la
  aplicación, en la misma versión. Si la instalación tiene una plantilla propia que todavía los pide a ese servidor, sus
  páginas pueden seguir quedándose en blanco cuando no responda.

#### Otros cambios

- Las páginas se quedaban en blanco cuando no respondía un servidor de Internet del que dependían. Ya no dependen de él,
  salvo si la instalación tiene una plantilla propia que lo siga usando.
- Algunos botones salían en azul, verde o rojo, en lugar de con los colores del tema, cuando estaban desactivados, al
  pulsarlos o al abrir su menú. Pasaba también en la paginación, las listas y las etiquetas. Ahora llevan siempre los
  colores del tema.

## 2.26.19 · 13 de diciembre de 2026 { #2.26.19 }

### Añadido

#### [Digitalizaciones](../archivist/digitizations/index.md)

- Puedes poner una imagen propia como miniatura de un fichero del gestor de digitalizaciones, con «Cambiar miniatura…»,
  que sustituye a «Regenerar miniatura» en el menú «⋮». También sirve para volver a generarla. La imagen se reduce si es
  mayor que las demás miniaturas, y se conserva cuando se regeneran las de una carpeta o las de todo el almacén. Hace
  falta que el almacén admita escritura.
  En la guía: [Cambiar la miniatura de un fichero](../archivist/digitizations/change-file-thumbnail.md).
- Los DjVu que subas al gestor de digitalizaciones tendrán como miniatura su primera página, si el servidor tiene
  instalado DjVuLibre. Los que ya estaban subidos la reciben al regenerar las miniaturas que faltan.

#### [Mi perfil](../archivist/profile/index.md)

- La contraseña se cambia ahora con «Cambiar mi contraseña», en el menú que se abre al pulsar tu nombre en la cabecera.
  El navegador puede proponerte una que cumpla las condiciones de tu instalación y guardarla.
  En la guía: [Cambiar mi contraseña](../archivist/profile/change-my-password.md).

#### [Usuarios y auditoría](../admin/users/index.md)

- Por defecto, una cuenta se bloquea durante una hora tras 5 fallos de contraseña en una hora. Mientras tanto, el
  usuario puede seguir entrando desde los navegadores en los que ya había entrado, y al hacerlo ve un aviso con la hora
  a la que termina el bloqueo. Si cambia su contraseña, el único que sigue valiendo es el navegador con el que la ha
  cambiado. Quien administra los usuarios encuentra las cuentas bloqueadas con el filtro «Bloqueados» y las desbloquea
  en su ficha. Cada instalación puede cambiar el número de fallos y el tiempo, o desactivar el bloqueo.
- Con «Exigir cambio de contraseña», en su ficha, un usuario tiene que cambiar la contraseña la próxima vez que entre.
  Hasta entonces conserva la que tiene.
  En la guía: [Cambiar la contraseña de un usuario](../admin/users/assign-temporary-password.md#exigir-un-cambio-de-contrasena).
- Se puede configurar que algunos roles vayan aparte, juntos en una última columna de la ficha del usuario, «Otros
  roles». También salen aparte al crear un usuario y en el filtro de rol de la lista.
  En la guía: [Dar un rol de la columna «Otros roles»](../admin/users/other-roles.md).

#### [Mantener la instalación](../operate/index.md)

- Para que los DjVu tengan miniatura hay que instalar DjVuLibre en el servidor. Si falta, se indica en «Regenerar
  miniaturas».
- Una instalación puede dar miniatura a un tipo de fichero para el que nubarchiva no la genera, con un componente propio
  que se instala junto a la aplicación web o al importador. Sus variables de configuración las documenta el propio
  componente. En el importador DESAR se aplican sus valores por defecto.
- La ruta de `ddjvu` y la del programa que use un componente propio para las miniaturas se ponen en el fichero de
  configuración de la instalación, como las de `ffmpeg`, `pdftoppm` y `prlimit`. No se pueden añadir, cambiar ni borrar
  en «Variables de configuración».

#### Otros cambios

- En Administración, cuando hay más de ocho opciones, «Buscar opción» deja a la vista solo las que coinciden con lo que
  escribes. Basta con el comienzo de cada palabra, sin tildes, y también las encuentra por palabras que no están en su
  nombre: con «excel» aparece la importación desde hoja de cálculo, y con «borrar», la eliminación definitiva de
  descripciones. La tecla «/» lleva al campo, y con las flechas se recorren las opciones.

### Cambiado

#### [Consultar el catálogo](../visitor/index.md)

- «Ayuda» abre, en una pestaña nueva, la página de esta guía que explica la pantalla en la que estás, en lugar de la
  ayuda antigua, que se ha retirado. Ahora funciona también en la búsqueda experta y en el cuadro de fondos. Los enlaces
  a la ayuda antigua llevan a la guía.
- El vídeo y el audio de una ficha se ven y se escuchan con el reproductor del navegador, y en el vídeo se puede saltar
  a cualquier punto. Si el navegador no puede reproducir un formato, como AVI, el fichero se puede descargar.
- Un PDF preparado para la web muestra su primera página sin esperar a que se descargue entero, y una descarga que se
  corta continúa donde se quedó. En las instalaciones que guardan los ficheros en un almacén remoto, se siguen
  descargando enteros.

#### [Digitalizaciones](../archivist/digitizations/index.md)

- En el gestor de digitalizaciones ya no está el panel «Detalles», y al hacer clic en una fila o en una tarjeta solo se
  selecciona. Para previsualizar un fichero o entrar en una carpeta hay que pulsar su nombre o, en el mosaico, su
  miniatura. El doble clic ya no abre nada.
- La previsualización de un fichero es ahora una ventana grande con sus datos, «Descargar» y «Más acciones». Desde ella
  se pasa al fichero anterior o al siguiente con «‹ ›» o con las flechas del teclado y, al cerrarla, el último que has
  visto queda marcado en la lista.
- Las estadísticas de una carpeta se consultan con «Ver estadísticas», en su menú «⋮». Incluyen lo que hay en sus
  subcarpetas.
  En la guía: [Ver las estadísticas de una carpeta](../archivist/digitizations/folder-statistics.md).
- Cuando el gestor de digitalizaciones o «Gestión de recursos» no pueden mostrar algún fichero, el aviso indica ahora
  cuántos son y cómo se llaman, para que los revise quien administra el servidor.
- En el mosaico, las miniaturas se ven ampliadas y enteras, sin que las tapen la casilla ni el «⋮». En la lista, el «⋮»
  de cada fila está siempre a la vista y no tapa el tamaño.
- Si subes al gestor una imagen con el nombre de la miniatura de un fichero que ya está subido, como `minfoto.jpg` para
  `foto.jpg`, se reduce cuando es mayor que las demás miniaturas. Si no se puede leer como imagen, se guarda tal como
  llega. En los dos casos aparece un aviso al terminar la subida.
- Si en una carpeta hay un DjVu y un PDF con el mismo nombre, como `acta.djvu` y `acta.pdf`, los dos tienen la miniatura
  del DjVu, y no la del PDF como hasta ahora. Hace falta que el servidor tenga instalado DjVuLibre, y el cambio se nota
  al guardar el DjVu o al regenerar su miniatura.

#### [Mi perfil](../archivist/profile/index.md)

- Al pulsar tu nombre en la cabecera se abre un menú con «Mi perfil» y «Cambiar mi contraseña», en lugar de ir
  directamente al perfil. En el perfil ya no se cambia la contraseña, ni hay que escribirla para guardar el nombre.

#### [Usuarios y auditoría](../admin/users/index.md)

- Quien administra los usuarios ya no escribe sus contraseñas. nubarchiva genera una temporal al crear un usuario y
  también desde su ficha, con «Asignar contraseña temporal», que sustituye a «Cambiar contraseña». Se muestra una sola
  vez, para copiarla y comunicársela, y el usuario tiene que cambiarla por una suya al entrar, antes de ir a ninguna
  otra página.
  En la guía: [Cambiar la contraseña de un usuario](../admin/users/assign-temporary-password.md#asignar-una-contrasena-temporal).
- Las contraseñas nuevas tienen que tener al menos 8 caracteres. Cada instalación puede pedir más y exigir mayúsculas,
  minúsculas y números. Las que ya están guardadas siguen valiendo.
- La ficha de un usuario muestra sus archivos y roles en una tabla, en la que se pueden dar o quitar varios roles de una
  vez. En ella también se cambia su nombre, se le asigna contraseña, se activa o desactiva y se elimina. Se abre
  pulsando su fila en la lista, que ya no tiene los iconos de ver, editar y eliminar.
- Al crear un usuario se eligen ya sus archivos y sus roles.
- La pantalla de entrada indica a quién escribir si se olvida la contraseña, con el contacto de la instalación.
- «Ayuda», en la lista de usuarios, en la ficha y al crear un usuario, abre en una pestaña nueva la página de esta guía
  que lo explica, en lugar de la ayuda que traía la aplicación.

#### [Importación y exportación](../admin/import-export/index.md)

- Las importaciones desde Archivo 3000 y las recolecciones de un repositorio OAI que tienen errores o avisos cuentan
  ahora con un informe, como ya lo tenía la hoja de cálculo. Indica el registro de cada problema, y se puede filtrar por
  tipo y descargar. Está debajo del seguimiento y en «Ver informe», en «Tareas de larga duración».
- El seguimiento de esas importaciones solo indica cuántos errores y avisos ha habido. Antes nombraba los primeros
  registros de Archivo 3000 con campos que no se importan y cada descripción que no se había podido pedir al repositorio
  OAI.

#### [Mantener la instalación](../operate/index.md)

- Si un tema propio pone el botón de la acción antes que «Cancelar» en las ventanas, ahora hay que indicarlo con
  `dialogButtons.first=action` en su `DialogButtons_<skin>.properties`. El token de estilo de la 2.26.18 ya no tiene
  efecto.
- El motivo por el que un fichero no se puede mostrar en el gestor de digitalizaciones o en «Gestión de recursos» ya no
  aparece en el aviso, sino en el log.
- Las opciones que un módulo o la instalación añaden a Administración salen por orden alfabético con las demás de su
  bloque. Antes iban al final, en un orden que podía cambiar de un arranque a otro. También se pueden poner delante.

#### Otros cambios

- Las opciones de Administración están repartidas en bloques nuevos: «Importación y exportación», «Archivo 3000»,
  «Imágenes y digitalizaciones», «Difusión», «Configuración de la descripción», «Usuarios y auditoría», «Operaciones
  sobre los datos» y «Sistema». Dentro de cada bloque van por orden alfabético. Cada persona sigue teniendo las mismas
  opciones.
- Los desplegables con buscador, como los filtros de la lista de usuarios o los de las métricas, muestran todas sus
  opciones al abrirlos y todas las que coinciden al escribir. Antes solo mostraban las 50 primeras.
- En el móvil, las páginas sin barra de menú, como la de entrada, tienen ya la cabecera con el logotipo y el nombre de
  la instalación. Antes no aparecía.

### Corregido

#### [Consultar el catálogo](../visitor/index.md)

- El catálogo público podía dejar de funcionar cuando los visitantes volvían a ver adjuntos o miniaturas que su
  navegador ya tenía guardados. Ya no ocurre.
- Las imágenes y los DjVu con un apóstrofo o un «&» en el nombre, como «Carta d'Elena & Juan.jpg», no se veían en la
  ficha: salía un aviso de que no se habían podido cargar, o el visor en blanco. Ahora se ven, y también su miniatura.
- En el móvil, los botones «Filtrar», «Menú contenido» y «Menú archivos» de los resultados y de la búsqueda avanzada
  tenían el texto en blanco sobre blanco. Ya se leen.
- Las facetas, el cuadro de clasificación y lo demás que se carga después de la página podían dar «Error de aplicación»
  si su petición se repetía o llegaba sin la cookie de sesión, como las de los rastreadores. Además, tardaban un segundo
  de más. Ahora aparecen sin ese error y en cuanto la página está lista.
- Las sugerencias de búsqueda y el filtro de las listas de autoridades distinguían la «ñ» de la «n», la «ç» de la «c» y
  letras como la «ã» de «João». Ahora, al escribir «penalba» se encuentra «Peñalba». Las sugerencias tampoco salen ya
  vacías al escribir un texto largo sin tildes.

#### [Descripción](../archivist/describe/index.md)

- El orden que dabas en el formulario a los ficheros recién subidos se perdía al guardar la descripción, y quedaban en
  el orden en que se habían subido. Ahora se conserva.
- Si añadías varios ficheros uno tras otro, no podías bajar ninguno en la lista hasta guardar la descripción. Ahora se
  pueden ordenar antes de guardarla.
- Un fichero recién vinculado o subido no se podía ver ni descargar en el visor hasta guardar la descripción, y en la
  lista salía el icono de su tipo en lugar de su miniatura. Ahora se ve desde que lo añades. La miniatura de uno recién
  subido solo aparece si ya está generada.
- Después de cambiar de sitio un fichero de la lista, las miniaturas no abrían el visor hasta recargar la página. Ya lo
  abren, y puedes seguir moviendo el fichero con el teclado sin volver a buscar el botón.

#### [Autoridades](../archivist/authorities/index.md)

- Los filtros de autoridades, del selector de autoridades, de expurgos, de préstamos y de «Variables de configuración»
  distinguían las tildes, la «ñ» y la «ç». Ahora, al escribir «penalba» se encuentra «Peñalba». Para buscar un texto tal
  como lo escribes, ponlo entre comillas: «"Carinena"» encuentra una autoridad dada de alta sin «ñ», y no «Cariñena».

#### [Valoraciones](../archivist/disposals/index.md)

- Las descripciones cuyo formulario tiene el enlace al expurgo dentro de un bloque repetible daban «Error de aplicación»
  al crearlas y al editarlas, desde la versión 2.25.6.1. Ahora se abren y guardan el enlace de cada bloque.

#### [Digitalizaciones](../archivist/digitizations/index.md)

- Al subir varios ficheros a la vez, los que superaban el tamaño máximo de su tipo se descartaban sin ningún aviso.
  Ahora aparece un aviso con el motivo por cada fichero que no se sube, y los demás se siguen subiendo.
- Dos ficheros de una carpeta que se llaman igual salvo la extensión, como un PDF y su JPEG, comparten miniatura. Al
  eliminar, mover o renombrar uno, el otro podía quedarse sin ella, aunque la hubieras puesto a mano. Ahora la conserva
  o, si no era una imagen tuya, se genera otra vez.
- En «Renombrar digitalización», «Renombrar carpeta» y «Nueva carpeta», la tecla Intro no hacía nada y había que pulsar
  el botón. Ahora hace lo mismo que el botón.
- Los tamaños de los ficheros se escribían con punto decimal y en unidades como «MiB». Ahora se escriben como en un
  explorador de ficheros: «1,9 MB» en lugar de «1.9 MiB».

#### [Usuarios y auditoría](../admin/users/index.md)

- «Mi perfil» daba «Error de aplicación» con un nombre demasiado largo. Ahora no deja escribir más de lo que cabe, y el
  nombre de un usuario puede tener hasta 100 caracteres, en lugar de 60.
- En la lista de usuarios había que escribir cada tilde para encontrar un nombre. Ahora «altorricon» encuentra
  «Altorricón», y «penalba», «Peñalba». Lo mismo pasa al buscar en la tabla de roles de la ficha.

#### [Importación y exportación](../admin/import-export/index.md)

- Al actualizar descripciones con una importación, se perdían las fechas de creación, de expurgo y de borrado que el
  fichero no traía. Pasaba con cualquier fichero XML y, en una hoja de cálculo, un CSV o una remisión, con las filas que
  no tenían `idItem` o tenían vacía la celda de la fecha. Ahora se conservan, pero las que ya se perdieron no se
  recuperan.
- La importación desde Archivo 3000 se detenía al encontrar un campo sin etiqueta. Ahora solo se queda sin importar ese
  campo, y el seguimiento avisa de cada uno, con el número del registro y su contenido.

#### [Mantener la instalación](../operate/index.md)

- El catálogo público dejaba abierto el fichero de un adjunto o de una miniatura cada vez que un navegador que ya lo
  tenía guardado preguntaba si había cambiado. El servidor podía quedarse sin ficheros que abrir y dejar de responder.
  Ahora se cierran.
- Después de un cambio hecho directamente en la base de datos, la búsqueda y las listas de valores podían dar «Error de
  aplicación» aunque se usara «Vaciar caché de segundo nivel», en Administración, «Base de datos». Ahora esa opción
  vacía también la caché de consultas, y el error no aparece.
- Con las miniaturas de calidad alta (`opac.web.thumbnailHigherQuality`), generar varias de PDF a la vez podía agotar la
  memoria si era justa. Ya no ocurre.
- Con `resource.store.attachments.exists.cache.ttl-seconds` mayor que 0, una miniatura recién generada no se veía
  enseguida, y al regenerar otra vez se contaba como nueva. Ahora se ve en cuanto existe y se cuenta una sola vez.
- «Descargar ficheros de Log» ofrecía enlaces rotos y ficheros sin permiso de lectura, que fallaban al descargarlos.
  Ahora los nombra debajo de la lista, y el motivo queda en el log.

#### Otros cambios

- Los desplegables con buscador no encontraban lo que se escribía sin tildes, y distinguían la «ñ» de la «n» y la «ç» de
  la «c». Ahora, en «Rol», «publico» encuentra «Público».
- Al recorrer la aplicación con el teclado apenas se distinguía dónde estabas. Ahora los enlaces, los botones, las
  pestañas y las casillas tienen un contorno bien visible, que cada instalación puede ajustar en su tema. Con el ratón
  no cambia nada.
- En los formularios que se abren en una ventana, el tabulador recorre ya los botones en el orden en que se ven.
- En el aspecto por defecto, según el servidor, podía salir la cabecera anterior, con el logotipo de nubarchiva a la
  izquierda. Ahora sale siempre la que se rehízo en la 2.26.17, con ese hueco libre para el logotipo de tu institución.
- En «Variables de configuración», al restaurar el valor por defecto de una lista vacía se guardaba «[]». Ahora ese
  valor se muestra como «Vacío» y no se puede restaurar, y los de las demás listas se guardan con sus elementos, sin
  corchetes.
- El pie de las páginas mostraba siempre el año 2021. Ahora muestra el actual, salvo en las instalaciones que tienen su
  propio texto, que lo conservan. También se han quitado los sellos WAI-AA y XHTML 1.0, que nadie comprobaba.

## 2.26.18 · 3 de diciembre de 2026 { #2.26.18 }

### Añadido

#### [Ingresos](../archivist/submissions/index.md)

- Al terminar «Crear descripciones» en una remisión, la página de seguimiento muestra el resultado con los avisos de
  cada fila, igual que en «Importación desde hoja de cálculo».

#### [Digitalizaciones](../archivist/digitizations/index.md)

- En el gestor de digitalizaciones, «Regenerar miniaturas» genera las que faltan, también las de los PDF que se subieron
  cuando la aplicación aún no les hacía miniatura. Se puede lanzar para una carpeta, para lo que tengas seleccionado o,
  desde el menú «⋮» de «Inicio», para todo el almacén. Hace falta que el almacén admita escritura.
- Con «También las que ya existen», «Regenerar miniaturas» rehace además las que generó la aplicación, con el tamaño y
  la calidad que estén configurados. Las que se pusieron a mano y las que reconoce como hechas con otra herramienta no
  cambian, y si una no se puede rehacer, se conserva la anterior.
- «Regenerar miniaturas» se puede detener sin perder lo que ya ha hecho. Para seguir después sin repetirlo, basta con
  dejar la fecha que propone la página. También se detiene, y lo indica, si al servidor le queda poco espacio libre.
- Cuando «Regenerar miniaturas» termina, aparece la lista de los ficheros que se han quedado sin miniatura, con su
  carpeta, el motivo y qué hacer. Se puede descargar en CSV.
- Para rehacer la miniatura de un solo fichero, o generarla si le falta, está «Regenerar miniatura» en su menú «⋮».
  Tampoco cambia las que se pusieron a mano ni las hechas con otra herramienta, y también necesita que el almacén admita
  escritura.
- Los vídeos MP4 tienen como miniatura uno de sus fotogramas, si el servidor tiene instalado `ffmpeg`. Para los que ya
  estaban subidos hay que lanzar «Regenerar miniaturas». Los que necesitan más de 2 GB de memoria, que no son los
  corrientes, siguen con el icono de su tipo.
- Si el servidor tiene instalado Poppler, muchos PDF que se quedaban sin miniatura ya la tienen, y en las de los PDF con
  imágenes JPEG 2000 se ven también esas imágenes. Para los PDF ya subidos que no tienen miniatura hay que lanzar
  «Regenerar miniaturas».

#### [Publicación en el OPAC](../archivist/opac/index.md)

- En las instalaciones con catálogo público, la ficha de una descripción indica si está en él, es decir, si la encuentra
  quien lo consulta sin identificarse. Solo lo ve quien puede editar la descripción.

#### [Usuarios y auditoría](../admin/users/index.md)

- La lista de usuarios tiene la fecha del último acceso de cada uno. Se puede ordenar por ella y filtrar por quienes han
  entrado en los últimos 30 días, quienes llevan más de 6 meses o más de un año sin entrar y quienes no han entrado
  nunca. La de los usuarios que ya existían no consta hasta que vuelven a entrar.
- En la ficha de cada usuario aparecen su fecha de alta y el día y la hora de su último acceso.

#### [Importación y exportación](../admin/import-export/index.md)

- Se pueden importar hojas de cálculo guardadas como .xlsx, además de las .xls.
- Al comprobar o importar una hoja creada con «Generarlo desde un formulario», un aviso señala las celdas con varios
  valores donde el formulario solo admite uno, las que los separan con otro carácter y las filas con datos que no pueden
  ir juntos, como una fecha única y un rango. Para que avisen también las hojas de versiones anteriores, hay que volver
  a generarlas desde «Editar».
- En cualquier hoja de cálculo o CSV, otro aviso señala las descripciones que quedarían con más de un autor o productor
  principal.
- En la hoja generada desde un formulario, el título de cada columna que admite varios valores indica con qué carácter
  se separan, por ejemplo «Digitalizaciones (varios, separados por #)».
- El informe de una importación y los de «Comprobar hoja» y «Comprobar fichero» se descargan con el nombre del fichero
  importado delante.
- Si el almacén de las hojas plantilla no está disponible, «Hojas de cálculo plantilla» lo avisa al abrirse y no deja
  añadir ni cambiar ninguna. También avisa la importación desde hoja de cálculo.

#### [Mantener la instalación](../operate/index.md)

- Para que los vídeos MP4 tengan miniatura hay que instalar `ffmpeg` en el servidor. Si falta, el registro lo indica.
  También hace falta `prlimit`, que impide que un vídeo use más de 2 GB de memoria.
- Con Poppler instalado en el servidor, se genera la miniatura de muchos PDF con los que la aplicación no puede por la
  memoria o el trabajo que piden.
- Con las variables `resource.store.thumbnails.*` se configuran el tamaño y la calidad de las miniaturas, con qué se
  generan las de los PDF y los MP4, de qué página o de qué segundo, o que no se generen. También, cuánto las espera la
  subida y los topes de memoria y de tiempo. Si no se tocan, las miniaturas salen igual que antes, y las que ya existen
  solo cambian al rehacerlas.
- Las rutas de `ffmpeg`, `pdftoppm` y `prlimit` solo se pueden cambiar en el fichero de configuración de la instalación,
  no en «Variables de configuración».
- «Regenerar miniaturas» la puede lanzar cualquiera que entre en el gestor de digitalizaciones. Para limitarlo está el
  permiso `thumbnailBatchRegeneration` de `adminAuthorizations`.
- El catálogo público, que se consulta sin identificarse, se abre con la variable `opac.namespace.enabled`, que viene
  desactivada. Hay que indicar también el usuario con el que se consulta, en `opac.namespace.user.login`, y los roles
  que puede tener, en `opac.namespace.user.allowedRoles`. Su dirección es `/app/opac/`, y `opac` se puede cambiar con
  `opac.namespace.prefix`.
- Los caracteres que separan varios valores en una celda, al importar hojas de cálculo y CSV, se pueden cambiar con
  `import.cell.repeatedValueSeparator` e `import.cell.repeatedSubfieldSeparator`. Por defecto son `#` y `|`.
- Con `import.cell.hiddenWarnings` se elige qué avisos no se muestran al importar una hoja de cálculo o un CSV. Los
  errores se muestran siempre.

### Cambiado

#### [Ingresos](../archivist/submissions/index.md)

- Atención si repites «Crear descripciones» en una remisión importada antes de actualizar: si su hoja no traía un origen
  propio y tenía en «Configuración» valores comunes o datos de la descripción, la primera vez se pierde lo que se haya
  editado en sus descripciones, además de la fecha de creación y de las digitalizaciones y la sede que venían de
  «Configuración». Se conservan el estado, la visibilidad, el formulario, el nivel y el superior.
- Si la hoja de una remisión ya importada traía un origen propio, al repetir «Crear descripciones» se crean otra vez
  todas sus descripciones. Las que ya había no cambian.
- «Crear descripciones» importa ahora la hoja igual que «Importación desde hoja de cálculo». Aplica los valores comunes
  de «Configuración» y, si se repite, las descripciones que ya existen conservan su formulario, nivel, archivo,
  superior, estado y visibilidad.

#### [Digitalizaciones](../archivist/digitizations/index.md)

- La subida de un PDF o de un vídeo MP4 ya no espera a que termine su miniatura si tarda más de tres segundos. El
  fichero se ve mientras tanto con el icono de su tipo, y la miniatura aparece sola en el gestor de digitalizaciones. Si
  tarda más de diez minutos, hay que volver a abrir la carpeta para verla.
- Después de subir ficheros, el gestor de digitalizaciones volvía al principio de la lista. Ahora se queda donde estaba,
  con la misma vista y el detalle abierto, y los nuevos aparecen en su sitio.

#### [Usuarios y auditoría](../admin/users/index.md)

- La lista de usuarios se filtra según escribes o eliges, por nombre o usuario, archivo, rol y estado, e indica cuántos
  cumplen los filtros. Al abrirla solo aparecen los activos.

#### [Importación y exportación](../admin/import-export/index.md)

- La hoja generada desde un formulario y la exportación de una búsqueda se descargan como .xlsx, y no como .xls. Las
  hojas que ya estaban generadas siguen en .xls hasta que se vuelven a generar desde «Editar».
- Si un valor contiene uno de los caracteres que separan valores, se escribe una barra invertida delante para que no se
  parta. Antes solo servía con «#», y ahora sirve también con «|» y en las columnas que declaran su propio separador.
- El resumen de una importación dice «con problemas» en vez de «con avisos» e indica cuántas filas no se han importado,
  si se ha rechazado alguna.

#### [Mantener la instalación](../operate/index.md)

- Regenerar las miniaturas de PDF escaneados necesita más memoria libre cuanto más grandes sean: por cada PDF, unos 125
  MB si son de 2000 píxeles, unos 35 si son de 1200 y unos 10 si son de 800. Con 2000 píxeles, la aplicación necesita 1
  GB para generarlas todas sin ayuda de Poppler.
- Las fotos que se suben a la vez comparten ahora la memoria con los PDF, por lo que pueden tener que esperar turno,
  sobre todo si las miniaturas son grandes.
- Si la instalación tiene su propia regla de miniaturas, hay que ponerla en el bean `attachmentsThumbnailConvention`. Si
  se deja en `resourceThumbnailGenerator`, solo la usan la ficha y el visor; el gestor de digitalizaciones, la
  generación y «Regenerar miniaturas» siguen la del producto.
- Para seguir descargando en .xls las hojas generadas y las exportaciones hay que cambiar su variable de configuración.
- Un tema propio puede invertir el orden de los botones de las ventanas con `--nb-modal-actions-direction`.

#### Otros cambios

- En las ventanas que piden confirmación, «Cancelar» está a la izquierda y la acción a la derecha, con su nombre en
  lugar de «Aceptar», como «Eliminar campo». El orden es el mismo al elegir contenido, subir ficheros, exportar a PDF,
  ordenar los resultados y en los formularios que se abren en una ventana.

### Corregido

#### [Búsqueda](../archivist/search/index.md)

- En las instalaciones con un módulo que añade acciones a los resultados y al cuadro de clasificación, como el portal de
  difusión, las filas se alargaban y su texto se movía al pasar el ratón o llegar a ellas con el teclado. Ya no se
  mueven.

#### [Ingresos](../archivist/submissions/index.md)

- Si dos remisiones se importaban con la misma hoja, la segunda podía cambiar las descripciones de la primera. Ahora
  cada una cambia solo las suyas.
- Las descripciones de una remisión llevan siempre su número de ingreso. Si una fila de la hoja trae otro, el resultado
  lo avisa.
- Al adjuntar la hoja de una remisión no aparecían las .xlsx. Ahora se pueden elegir.

#### [Digitalizaciones](../archivist/digitizations/index.md)

- Una carpeta con cientos de fotos podía tardar minutos en abrirse en el gestor de digitalizaciones. Ahora se abre en
  segundos, y el árbol también despliega antes las carpetas cuyas subcarpetas tienen miles de ficheros.
- Si la miniatura de un PDF tardaba, podía sustituir a la de una imagen del mismo nombre subida mientras tanto o a una
  puesta a mano. Ya no las sustituye.
- Al subir un fichero con el mismo nombre que otro y distinta extensión, o al poner una miniatura a mano, había que
  recargar la página para ver la miniatura nueva. Ahora se ve enseguida.
- Los PDF y las fotos JPEG incompletos, como los que se cortan al copiarlos, podían quedarse con una miniatura gris o en
  blanco. Ahora se ven con el icono de su tipo y, si ya tenían miniatura, la conservan al regenerarlas.

#### [Usuarios y auditoría](../admin/users/index.md)

- En la ficha de un usuario ya no aparecen «Cuenta no expirada», «Cuenta no bloqueada» y «Credenciales no expirados»,
  que salían sin casilla y no correspondían a ningún dato.

#### [Importación y exportación](../admin/import-export/index.md)

- Al volver a importar sin cambios una hoja con valores comunes o datos de la descripción en «Configuración», como las
  digitalizaciones, se perdía lo que se hubiera editado en sus descripciones. Pasaba también con cualquier hoja, CSV o
  XML si se había cambiado a mano el estado. Ya no se pierde, salvo la primera vez que se importen después de
  actualizar.
- Si una hoja o una remisión cambia una descripción a la que no tienes acceso, ahora se rechaza solo esa fila, con un
  error que «Comprobar hoja» muestra antes de importar. El resto se importa, pero las descripciones que faltan en la
  hoja no se marcan como eliminadas, y el informe lo avisa. Una fila nueva rechazada gasta su número del contador de
  «Configuración». A los administradores no les afecta.
- En la hoja generada desde un formulario, las opciones de un desplegable que contienen «#», «|» o «\» no se guardaban
  enteras. Ya se guardan completas.
- Los errores de la cabecera de una hoja remitían a la plantilla original. Ahora indican qué columna hay que corregir y
  cómo.
- Al elegir una hoja vacía o que no es de importación salía un error por cada columna. Ahora sale uno solo.
- Si un valor de «Configuración» no es uno de los previstos, un aviso lo indica al elegir, comprobar o importar la hoja.
- Daba un error de la aplicación elegir una hoja con una columna que declara un separador y además continúa el campo
  anterior o junta varios subcampos. Ahora un aviso indica qué columna es, también al importar un CSV.

#### [Mantener la instalación](../operate/index.md)

- Subir o regenerar PDF escaneados podía agotar la memoria si había menos de la que piden las miniaturas configuradas.
  Ahora, los que no caben en la memoria libre los genera Poppler, más despacio. Si no está instalado, se quedan con el
  icono de su tipo y «Regenerar miniaturas» indica qué hacer.
- Una carpeta de digitalizaciones con un enlace roto, o con uno que lleva a una carpeta que la contiene, no se podía
  abrir o repetía su contenido. Ahora se abre, con un aviso que indica qué enlace es, y «Regenerar miniaturas» revisa el
  resto.
- Sin Poppler, un PDF con imágenes JPEG 2000 dejaba un error en el log. Ahora deja un aviso de que su miniatura está
  incompleta y de que con Poppler saldría entera.
