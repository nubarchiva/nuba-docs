# Regenerar las miniaturas

Con **Regenerar miniaturas** generas de una vez las miniaturas que faltan de las digitalizaciones de una carpeta, de
las que seleccionas o de todo el almacén, también las que no se pudieron generar al subirlas. Sirve, por ejemplo, para
que los PDF subidos antes de que la aplicación generara su miniatura dejen de mostrar el icono de su tipo. Si eliges
**También las que ya existen**, rehaces además las que ya hay, por ejemplo para que tengan el tamaño o la calidad que ha
configurado quien administra la instalación.

Cada tarea tiene su página:

- [Regenerar las miniaturas desde el gestor](regenerate-thumbnails-from-manager.md), de una carpeta, de la selección o
  de todo el almacén.
- [Regenerar las miniaturas desde Administración](regenerate-thumbnails-from-administration.md), en una instalación con
  instituciones.
- [Detener una regeneración y seguirla después](stop-thumbnail-regeneration.md).
- [Ver los ficheros sin miniatura nueva](thumbnail-regeneration-report.md), con el problema y qué hacer.

La miniatura de un solo fichero se rehace desde el gestor de digitalizaciones ([Regenerar la miniatura de un
fichero](regenerate-file-thumbnail.md)).

## Qué ficheros tienen miniatura

La aplicación genera la miniatura de las imágenes que sabe leer, como JPEG y PNG, la de los PDF, a partir de su
primera página, y la de los vídeos MP4, a partir de uno de sus fotogramas. Para los MP4 hace falta que la instalación
tenga el programa `ffmpeg`, del que se encarga quien administra el servidor. Los demás ficheros se muestran con el icono
de su tipo.

Algunos PDF no tienen miniatura, o les falta parte de ella, salvo que la instalación tenga también el programa Poppler. Son,
por ejemplo, los que llevan una imagen muy grande o imágenes JPEG 2000. Los PDF cifrados, por ejemplo los que piden contraseña
o restringen la copia o la impresión, nunca la tienen.

Con miniaturas grandes, un PDF escaneado puede quedarse sin miniatura si a la aplicación no le queda memoria para
generarla y la instalación no tiene Poppler. El [informe de la regeneración](thumbnail-regeneration-report.md) lo dice.
Para que la tenga, pide a quien administra el servidor que instale Poppler o que dé más memoria a la aplicación, y
vuelve a regenerar las miniaturas.

Quien administra la instalación puede elegir otra página de los PDF u otro momento de los vídeos, o que los de un tipo no
tengan miniatura. El cambio vale para las miniaturas que se generen desde entonces.

Los ficheros de la misma carpeta que se llaman igual salvo la extensión comparten miniatura. Si uno es una imagen, se
genera desde ella. Si ninguno lo es, como un PDF y un vídeo, se queda la del que subiste primero, salvo que de ese no se
haya podido generar.

Un fichero del que no se puede generar la miniatura, como un PDF dañado o cifrado o un MP4 sin `ffmpeg`, sigue con el icono
de su tipo, y la regeneración lo vuelve a intentar cada vez que la lanzas.

## Qué miniaturas cambian

Con **Solo las que faltan**, la opción que viene marcada, la regeneración no cambia ninguna miniatura que ya existe.

Con **También las que ya existen**, rehace las que generó la aplicación con la configuración que tiene en ese momento. Si
no puede rehacer una, se queda la que había. Nunca cambia estas dos:

- La que se asignó a mano. Si quieres que siga la configuración actual, asígnala otra vez a mano.
- La que reconoce como hecha con otro programa, por ejemplo una copiada al almacén. No las reconoce todas: la que no
  reconoce se rehace como las demás. Si quieres sustituirla, asígnala a mano.

Si después el catálogo público o el gestor siguen mostrando la miniatura anterior, es que el navegador guarda la que ya
había descargado. Recarga la página sin la caché del navegador, con **Ctrl+F5** o, en un Mac, **Cmd+Mayús+R**.
