# Ver una carpeta con algo que no se puede abrir

A veces una carpeta del gestor de digitalizaciones tiene dentro algo que la aplicación no puede abrir. Suele ser un enlace
que alguien ha puesto en el disco del servidor y que ya no lleva a ningún sitio, o que lleva a sí mismo, a la carpeta
donde está o a una que la contiene, de modo que abrirlo daría vueltas sobre lo mismo. La carpeta se abre igual y ves
todo lo demás que contiene. Encima de la lista hay un aviso que dice cuántas cosas no se pueden mostrar y cómo se llaman,
sin su extensión. Por ejemplo, si `plano-1890.tif` es un enlace a un fichero que se borró, el aviso dice «Hay 1 fichero
que no se puede mostrar: «plano-1890». Pide a quien administra el servidor que lo revise.»

El aviso no dice por qué no se puede abrir. El motivo y la ruta completa quedan en el log de la aplicación, donde los
encuentra quien administra el servidor.

Lo que nombra el aviso no está en el disco como un fichero normal, así que no lo puedes arreglar desde el gestor.
Mientras tanto puedes seguir trabajando con el resto de la carpeta, y sus subcarpetas siguen en el árbol de la
izquierda.

Con **Todo el contenido**, el aviso nombra lo que no se puede mostrar en la carpeta y en todas las que cuelgan de ella.
Si son más de diez, nombra los diez primeros y dice cuántos más hay.

Si lo que no se puede abrir es la carpeta entera, el gestor dice «No se ha podido cargar el contenido de la
carpeta». Eso también lo resuelve quien administra el servidor.

En el portal de difusión pasa lo mismo con las carpetas de sus páginas, de sus plantillas y de sus versiones. La lista
de páginas, el catálogo de plantillas y el historial de versiones enseñan todo lo demás y, encima, el aviso, que habla
de páginas, de plantillas o de versiones. Cada versión se nombra por su fecha. Una página o una plantilla que
no se puede abrir no sale en la lista hasta que quien administra el servidor la arregla. Si lo que no se puede abrir
son los cambios sin publicar de una página, la página sale en la lista y el aviso la nombra, por ejemplo, «Inicio
(cambios sin publicar)».

En Administración, **Descargar ficheros de Log** hace lo mismo con la carpeta de logs que elijas. La lista solo tiene
los ficheros que se pueden abrir, y el aviso nombra los demás debajo.

En **Administración**, **Ficheros de log** hace lo mismo con la carpeta de registros: la lista de **Descargar ficheros
de Log** enseña solo los ficheros que se pueden descargar y, debajo, el mismo aviso nombra los demás.

Al regenerar las miniaturas, lo que no se puede abrir sale en el resultado con su motivo ([Ver los ficheros sin
miniatura nueva](thumbnail-regeneration-report.md)).
