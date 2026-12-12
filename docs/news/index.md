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

- **2026**: [2.26.18](#2.26.18)

<!-- versions:end -->

## 2.26.18 · 3 de diciembre de 2026 { #2.26.18 }

### Añadido

#### Ingresos

- Al terminar «Crear descripciones» en una remisión, la página de seguimiento muestra el resultado de la importación con
  los avisos de cada fila, como Importación desde hoja de cálculo.

#### Digitalizaciones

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

#### Publicación en el OPAC

- En la ficha de una descripción, quien puede editarla ve si la encuentra quien visita el catálogo público sin
  identificarse. Se nota en las instalaciones con catálogo público.
- Una instalación sin instituciones puede abrir su catálogo público, el que se consulta sin identificarse. Se enciende
  con la variable de configuración `opac.namespace.enabled`, que viene apagada, y necesita el usuario con el que se
  consulta, `opac.namespace.user.login`, y los roles que puede tener, `opac.namespace.user.allowedRoles`. El catálogo se
  ve en `/app/opac/`, y el prefijo `opac` se cambia con `opac.namespace.prefix`.

#### Usuarios y auditoría

- La lista de usuarios de Administración dice cuándo entró cada usuario por última vez y se ordena por ello. Se filtra
  por quien ha entrado en los últimos 30 días, quien lleva más de 6 meses o un año sin entrar y quien nunca ha entrado.
  De los usuarios anteriores no consta hasta que vuelven a entrar.
- La ficha de un usuario de Administración dice su fecha de alta y el día y la hora de su último acceso.

#### Importación y exportación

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

#### Ingresos

- «Crear descripciones» en una remisión importa la hoja como Importación desde hoja de cálculo: aplica los valores
  comunes de «Configuración» y, al repetirla, las descripciones que ya existen conservan su formulario, nivel, archivo,
  superior, estado y visibilidad.
- Una remisión ya importada con una hoja que traía su propio origen crea otra vez sus descripciones al repetirla. Las
  creadas antes no cambian.
- Tras actualizar, al repetir «Crear descripciones» en una remisión importada antes con una hoja sin origen propio y
  valores comunes o datos de la descripción en «Configuración», sus descripciones pierden la fecha de creación, las
  digitalizaciones y la sede de «Configuración» y lo editado, salvo estado, visibilidad, formulario, nivel y superior.
  Solo pasa la primera vez.

#### Digitalizaciones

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

#### Usuarios y auditoría

- La lista de usuarios de Administración se filtra al escribir o al elegir: nombre o usuario, institución o archivo, rol
  y estado, con los activos de entrada. Dice cuántos usuarios cumplen los filtros, resume las instituciones o archivos
  y los roles de cada uno y lleva un paginador nuevo. Cada página sale enseguida.

#### Importación y exportación

- Al importar una hoja de cálculo o un CSV, una barra invertida delante de un separador hace que forme parte del valor,
  también en los atributos y en las columnas que declaran su propio separador.
- La hoja generada desde un formulario y la exportación de una búsqueda se descargan como .xlsx; cada instalación puede
  seguir con .xls si cambia su variable de configuración. Las hojas generadas antes siguen en .xls hasta que se vuelven
  a generar desde «Editar».
- El resumen del informe de una importación dice «con problemas» en vez de «con avisos» y, si se ha rechazado alguna
  fila, cuántas no se han importado.

#### En toda la aplicación

- En los diálogos que piden confirmar, «Cancelar» va a la izquierda y la acción a la derecha, con su nombre en lugar
  de «Aceptar», como «Eliminar campo». Tienen el mismo orden los selectores de contenido, la subida de ficheros,
  exportar a PDF, ordenar los resultados y los formularios abiertos en un diálogo. Una skin lo invierte con
  `--nb-modal-actions-direction`.

### Corregido

#### Búsqueda

- Con un módulo que aporta acciones a la lista de resultados y al cuadro de clasificación, como el portal de difusión,
  pasar el ratón por una fila o un nivel, o llegar a ellos con el teclado, ya no los alarga ni mueve su texto.

#### Ingresos

- Una remisión importa sus descripciones siempre con su propio origen, así que ya no cambia las de otra remisión
  importada con la misma hoja.
- Una remisión guarda siempre su número de ingreso en sus descripciones, y el resultado avisa en la fila que traía
  otro.
- Al adjuntar la hoja de una remisión, el selector muestra también las hojas .xlsx, como la generada desde un
  formulario, y su texto ya no dice «(XLS)».
- Sin ser administrador, la fila de una hoja o remisión que cambia una descripción a la que no tienes acceso se
  rechaza con un error, que «Comprobar hoja» muestra antes; el resto se importa, sin marcar como eliminadas las que
  faltan, y el informe lo avisa. La fila nueva rechazada gasta su número del contador de «Configuración».

#### Digitalizaciones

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

#### Usuarios y auditoría

- La ficha de un usuario ya no enseña los rótulos «Cuenta no expirada», «Cuenta no bloqueada» y «Credenciales no
  expirados», que salían sin casilla y no correspondían a ningún dato.

#### Importación y exportación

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
