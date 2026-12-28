---
audience: administrator
type: task
tags:
  - Administrar
---

# Publicar una página

Lo que cambias en una página se guarda como borrador, y los visitantes no lo ven hasta que pulsas **Publicar**, arriba en el
editor. El botón solo aparece cuando hay cambios sin publicar. Antes puedes comprobar cómo queda la página con [**Vista
previa**](preview.md).

## Publicar

Si publicas por error una página que los visitantes ya veían, pulsa **Deshacer la publicación** en el aviso que aparece al
publicarla. Los visitantes vuelven a ver la versión anterior y tus cambios se conservan como borrador. Deja de ser posible en
cuanto la página vuelve a cambiar, y entonces hay que recurrir al [historial de versiones](versions.md).

![El aviso «¡Publicado!», con el texto «Los visitantes ya ven tus cambios».](../../assets/screenshots/es/diffusion-portal/publish/published.png){ width="415" }

Los valores que el editor no ha podido guardar, porque no son válidos, tampoco se publican. El resto de la página sí, así que
después de corregirlos hay que volver a publicarla.

## Si hay que revisar la página antes de publicarla

Al pulsar **Publicar**, la aplicación comprueba si a la página le falta algún dato, si conserva textos o imágenes del ejemplo y si
usa contenidos o enlaza a páginas que los visitantes no pueden ver. Si encuentra algo, lo muestra en una lista, y al pulsar cada
línea se abre el campo o el bloque que hay que corregir.

![El diálogo Revisa la página antes de publicarla.](../../assets/screenshots/es/diffusion-portal/publish/missing-content.png){ width="640" }

Un texto se considera del ejemplo mientras siga igual en el mismo campo, y una imagen, aunque la hayas copiado a otro bloque. Nada
de esto impide publicar: con **Publicar igualmente**, la página se publica como está.

## Copiar la dirección pública

Para compartir la página o enlazarla desde otra web, pulsa **Más acciones** en el editor y después **Copiar dirección pública**.
La página tiene que estar publicada.

![El menú Más acciones desplegado.](../../assets/screenshots/es/diffusion-portal/publish/more-actions.png){ width="349" }

Si quieres verla como un visitante, abre esa dirección en una ventana privada del navegador. En una ventana normal, como tienes la
sesión iniciada, aparece el aviso «Vas a entrar en la vista pública»: **Continuar a la vista pública** muestra la página, pero
cierra tu sesión, y **Volver a la gestión** la mantiene. Mientras se muestra ese aviso, la dirección que hay en el navegador no
sirve para compartir la página.

## Cambiar una página publicada

Cuando cambias una página publicada, su estado pasa a **Cambios sin publicar** y los visitantes siguen viendo la versión anterior
hasta que vuelves a publicarla. Si al final no quieres esos cambios, [puedes
descartarlos](versions.md#descartar-los-cambios-sin-publicar).

## Dejar de publicar una página

Con **Dejar de publicar**, en **Más acciones** del editor o de la lista **Páginas del portal**, los visitantes dejan de ver la
página, pero tú puedes seguir editándola y volver a publicarla.

Los enlaces que llevan a ella desde otras páginas no se quitan. Para encontrarlos, [comprueba las páginas
publicadas](manage-pages.md#comprobar-las-paginas-publicadas).
