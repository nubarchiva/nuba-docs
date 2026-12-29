---
audience: administrator
type: task
tags:
  - Administrar
---

# Poner portada y menú a un portal monográfico

Un portal monográfico puede abrirse con una portada, que es una página del portal de difusión, en lugar del formulario de búsqueda.
Los que [creas desde una búsqueda](create-monograph-portal.md) tienen portada desde el principio, y solo hay que publicarla.

## Preparar la portada

[Crea una página](create-page.md) y, en su editor, elige el portal en el campo **Portal monográfico**, que está en **Más acciones**,
**Propiedades de la página**.

En la portada, y en las páginas que estén dentro de ella, se ven la cabecera y los colores del portal. La caja de búsqueda y los bloques
que se llenan con una búsqueda, como las tarjetas, las galerías o los carruseles, solo dan resultados de él.

El campo **Portal monográfico** no ofrece los portales que son también reglas de acceso. Si falta otro, o si no aparece el campo, hay que
revisar su **Descripción corta**. Está en **Editar portal**, en la lista
[**Portales**](create-monograph-portal.md#revisar-los-portales-que-hay), que solo ven las cuentas de administrador. Admite letras y
cifras, sin tildes, eñes ni espacios, y guiones entre ellas.

## Cambiar la dirección

La dirección de un portal termina con su **Descripción corta**, que es lo que escribes en **Dirección** al crearlo desde una búsqueda. Si
la cambias, el portal se queda sin portada y sin menú, y los enlaces a la dirección anterior dejan de funcionar.

Para que vuelva a tener portada, elige otra vez el portal en las propiedades de la página, publícala y [actívala](#activar-la-portada),
también si habías creado el portal desde una búsqueda. Después, [crea de nuevo su menú](#crear-el-menu-del-portal).

## Activar la portada

Si has creado el portal desde una búsqueda, se abre con su portada en cuanto la publicas.

En los demás, publicarla no cambia lo que ve quien entra, aunque la página ya se abre en su dirección pública. Para que el portal se
abra con ella, publícala y elige **Activar portada del portal monográfico…** en **Más acciones**, en el editor de
la página o en la lista **Páginas del portal**. Los visitantes pueden seguir usando el formulario: lo abren **Nueva búsqueda**, en los
resultados, y **Búsqueda sencilla**, en la búsqueda avanzada.

![El menú de una portada publicada, con la acción que la activa.](../../assets/screenshots/es/diffusion-portal/portals/activate-cover.png){ width="636" }

## Volver al formulario

Para que el portal se abra otra vez con el formulario, elige **Desactivar portada del portal monográfico…** en **Más acciones** de la
página, que sigue publicada.

También se abre con el formulario si dejas de publicar la portada. Además, hasta que la publiques otra vez, las páginas que están
dentro de ella muestran el menú principal, y sus búsquedas dan resultados de todo el catálogo. Cuando la publiques, no hay que
activarla de nuevo.

## Crear el menú del portal

Hasta que tiene el suyo, un portal monográfico muestra el [menú principal](portal-menu.md), que es el de todo el portal de difusión.

El suyo se crea en la lista **Páginas del portal**, en **Menús**, después de elegir el portal en **Menú de**. Al principio tiene, en el
primer nivel, la portada, con el texto **Inicio**, y las páginas publicadas que están directamente dentro de ella.

Se cambia [igual que el principal](portal-menu.md#cambiar-el-menu), pero solo admite páginas de ese portal, sin **Catálogo** ni
**Autoridades**. Desde una página, en **Más acciones**, se usa **Añadir al menú de este portal**. Si quitas todas las opciones, los
visitantes vuelven a ver el menú principal.

Mientras la portada no esté activada, los visitantes ven este menú solo en las páginas del portal. En los resultados, las fichas y los
formularios siguen viendo el principal.
