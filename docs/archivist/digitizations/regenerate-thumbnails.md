---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Regenerar las miniaturas

Con **Regenerar miniaturas** generas de una vez las miniaturas que faltan de una carpeta, de lo que seleccionas o de
todo el almacén, también las que no se pudieron generar al subir. Vale en el gestor de digitalizaciones y en «Imágenes
y vídeos del portal» y «Imágenes y vídeos de las plantillas». Sirve, por ejemplo, para que lo subido antes deje de
mostrar el icono de su tipo. Si eliges
**También las que ya existen**, rehaces además las que ya hay, por ejemplo para que tengan el tamaño o la calidad que ha
configurado quien administra la instalación.

Cada tarea tiene su página:

- [Regenerar las miniaturas desde el gestor](regenerate-thumbnails-from-manager.md), de una carpeta, de la selección o
  de todo el almacén.
- [Detener una regeneración y seguirla después](stop-thumbnail-regeneration.md).
- [Ver los ficheros sin miniatura nueva](thumbnail-regeneration-report.md), con el problema y qué hacer.

La miniatura de un solo fichero se rehace desde su gestor ([Regenerar la miniatura de un
fichero](regenerate-file-thumbnail.md)).

## Qué ficheros tienen miniatura

La aplicación genera la miniatura de las imágenes que sabe leer, como JPEG y PNG, la de los PDF y los DjVu, a partir de
su primera página, y la de los vídeos MP4, a partir de uno de sus fotogramas. Para los MP4 hace falta que la instalación
tenga el programa `ffmpeg`, y para los DjVu, el programa DjVuLibre, de los que se encarga quien administra el servidor.
Los demás ficheros se muestran con el icono de su tipo.

Un DjVu con sus páginas en ficheros aparte tiene un fichero índice, como `_index.djvu`, que recibe la miniatura de la
primera página si esa página está en su misma carpeta. Da igual el orden en que subas los ficheros: si el índice llega
antes que su primera página, recibe la miniatura cuando llega la página. Un índice que subiste antes de esta versión y
sigue con el icono la recibe al regenerar las miniaturas de su carpeta.

Algunos PDF no tienen miniatura, o les falta parte de ella, salvo que la instalación tenga también el programa Poppler. Son,
por ejemplo, los que llevan una imagen muy grande o imágenes JPEG 2000. Los PDF cifrados, por ejemplo los que piden contraseña
o restringen la copia o la impresión, nunca la tienen.

Con miniaturas grandes, un PDF escaneado puede quedarse sin miniatura por falta de memoria si la instalación no tiene
Poppler. El [informe de la regeneración](thumbnail-regeneration-report.md) lo dice.

Quien administra la instalación puede elegir otra página de los PDF u otro momento de los vídeos, o que los de un tipo no
tengan miniatura. El cambio vale para las miniaturas que se generen desde entonces.

En las digitalizaciones, los ficheros de la misma carpeta que se llaman igual salvo la extensión comparten miniatura;
en el portal, cada uno tiene la suya. Si la comparten y uno es una imagen, se genera desde ella. Si ninguno lo es, como un PDF y un vídeo, se queda la del que subiste primero, salvo que de ese no se
haya podido generar.

Un fichero del que no se puede generar la miniatura, como un PDF dañado, un MP4 sin `ffmpeg` o un DjVu sin DjVuLibre,
sigue con el icono de su tipo, y cada regeneración lo vuelve a intentar.

## Qué miniaturas cambian

Con **Solo las que faltan**, la opción que viene marcada, la regeneración no cambia ninguna miniatura que ya existe.

Con **También las que ya existen**, rehace las que generó la aplicación con la configuración que tiene en ese momento. Si
no puede rehacer una, se queda la que había. Nunca cambia estas dos:

- La que se asignó a mano. Si quieres que siga la configuración actual, [asígnala otra vez a
  mano](change-file-thumbnail.md).
- La que reconoce como hecha con otro programa, por ejemplo una copiada al almacén. No las reconoce todas: la que no
  reconoce se rehace como las demás. Si quieres sustituirla, [asígnala a mano](change-file-thumbnail.md).

Si sigues viendo la miniatura anterior, el navegador guarda la que ya había descargado: recarga la página sin su caché,
con **Ctrl+F5** o, en un Mac, **Cmd+Mayús+R**.
