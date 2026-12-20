---
audience: administrator
type: task
tags:
  - Administrar
---

# Publicar una página

Los visitantes del portal no ven nada de lo que cambias hasta que publicas. Una vez publicada, el editor te da la
dirección pública de la página, la que puedes compartir o enlazar. Antes de publicar, mira cómo queda en **Vista
previa** ([Ver la página como la verá un visitante](preview.md)).

## Publicar

1. Abre la página en el editor ([Antes de empezar](index.md#antes-de-empezar)).
2. Pulsa **Publicar**, en la barra de arriba del editor.
3. Sale el aviso «¡Publicado! Los visitantes ya ven tus cambios.».

    ![El aviso «¡Publicado!», con el texto «Los visitantes ya ven tus cambios».](../../assets/screenshots/es/diffusion-portal/publish/published.png){ width="415" }

El estado de la página pasa a **Publicada** y el botón **Publicar** desaparece hasta que hagas otro cambio.

Si te has equivocado, pulsa **Deshacer la publicación** en el mismo aviso. Los visitantes vuelven a ver la versión
anterior, y tus cambios siguen como borrador. La primera vez que publicas una página el aviso no trae ese botón,
porque no hay versión anterior que devolver; para retirarla, usa **Dejar de publicar**
([Dejar de publicar una página](#dejar-de-publicar-una-pagina)).

Lo que no se ha guardado, como un valor que no es válido, no se publica. Tras el aviso de éxito sale otro que lo dice,
por ejemplo «Lo que queda sin guardar en «Pieza destacada» no se ha publicado: corrige los valores que no son válidos y
vuelve a publicar.».

## Si hay que revisar la página antes de publicarla

Al pulsar **Publicar** puede salir el diálogo **Revisa la página antes de publicarla**. Sale si a la página le falta
algún dato, si usa algo que los visitantes no pueden ver, si conserva textos o imágenes del ejemplo o si enlaza a una
página que los visitantes no pueden ver. El diálogo nombra cada caso, y cada línea lleva a su campo o a su bloque.

![El diálogo Revisa la página antes de publicarla.](../../assets/screenshots/es/diffusion-portal/publish/missing-content.png){ width="640" }

**Publicar igualmente** publica la página tal como está. **Cancelar** no publica, y lo que habías guardado sigue en el
borrador.

Cuentan como ejemplo una imagen del ejemplo, aunque la hayas copiado a otro bloque, y un texto igual al del ejemplo en
el mismo campo.

## Copiar la dirección pública

1. Pulsa **Más acciones**, el último botón de la barra del editor.

    ![El menú Más acciones desplegado.](../../assets/screenshots/es/diffusion-portal/publish/more-actions.png){ width="349" }

2. Pulsa **Copiar dirección pública**. Sale el aviso «Dirección pública copiada.».

    ![El aviso «Dirección pública copiada.».](../../assets/screenshots/es/diffusion-portal/publish/address-copied.png){ width="276" }

Si la página aún no se ha publicado, el menú dice «Publica la página para tener su dirección pública.».

Para ver la página como un visitante sin cerrar tu sesión, pega la dirección en una ventana privada del navegador.

!!! warning "Si abres la dirección con la sesión abierta"
    En una pestaña del mismo navegador en que tienes la sesión abierta, sale el aviso «Vas a entrar en la vista
    pública». **Continuar a la vista pública** muestra la página, pero cierra tu sesión de gestión. **Volver a la
    gestión** mantiene tu sesión. La dirección que muestra la barra mientras sale este aviso no sirve para compartir
    la página.

## Cambiar una página publicada

Al hacer un cambio en el editor, el estado de la página pasa a **Cambios sin publicar** y vuelve el botón
**Publicar**. Mientras no publiques, los visitantes siguen viendo la versión anterior. Para dejar la página como está
publicada, pulsa **Más acciones** y **Descartar cambios sin publicar** ([Volver a una versión anterior](versions.md)).

## Dejar de publicar una página

Para que los visitantes dejen de verla sin eliminarla, pulsa **Más acciones** y **Dejar de publicar**. La página pasa
a **Sin publicar**: puedes seguir editándola y volver a publicarla. Lo mismo está en **Más acciones** de su fila, en
la lista **Páginas del portal**.

**Comprobar páginas** encuentra los enlaces de otras páginas que llevan a ella
([Comprobar las páginas publicadas](manage-pages.md#comprobar-las-paginas-publicadas)).
