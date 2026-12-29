---
audience: administrator
type: task
tags:
  - Administrar
---

# Poner portada y menú a un portal monográfico

Un portal monográfico se abre con un formulario de búsqueda. Puedes hacer que se abra con una página del portal de difusión, que
será su portada, y ponerle un menú propio. Los que [creas desde una búsqueda](create-monograph-portal.md) ya tienen portada.

## Preparar la portada

[Crea una página](create-page.md) y, en su editor, elige el portal en el campo **Portal monográfico**, que está en **Más acciones**,
**Propiedades de la página**. Cada portal solo puede tener una portada.

La página y las que estén dentro de ella toman la cabecera y los colores del portal. Todo lo que se busca en ellas sale solo de él,
incluido el contenido de los bloques que se llenan con una búsqueda, como las tarjetas, las galerías o los carruseles, así que no hace
falta añadir filtros.

En el campo solo aparecen los portales cuya **Descripción corta** tiene únicamente letras sin tilde, cifras y guiones, sin espacios.
Si ninguno la tiene así, tampoco aparece el campo. La **Descripción corta** es la última parte de la dirección del portal, y está en
**Administración**, **Portales monográficos**.

## Activar la portada

Aunque publiques la portada, quien entra en el portal sigue viendo el formulario hasta que la activas. Mientras tanto, la página se abre
en su dirección pública, y puedes enviársela a otras personas para que la vean antes. La portada con la que se crea un portal desde una
búsqueda es la excepción: lo abre en cuanto la publicas.

Se activa con **Activar portada del portal monográfico…**, en **Más acciones**, desde la lista o desde el editor. El cambio se ve al
momento. A partir de entonces, al formulario se llega con **Nueva búsqueda**, desde los resultados, y con **Búsqueda sencilla**, desde
la búsqueda avanzada.

![El menú de una portada publicada, con la acción que la activa.](../../assets/screenshots/es/diffusion-portal/portals/activate-cover.png){ width="636" }

## Volver al formulario

Con **Desactivar portada del portal monográfico…**, en el mismo menú, el portal vuelve a abrirse con el formulario, y la página sigue
publicada en su dirección.

También vuelve el formulario si dejas de publicar una portada activada, pero entonces deja de verse además el menú del portal, y las
páginas que están dentro de ella ya no pertenecen a él y buscan en todo el catálogo. Al publicarla otra vez, todo queda como estaba y
no hay que volver a activarla.

## Crear el menú del portal

Si un portal monográfico no tiene menú propio, en él se ve el [menú principal](portal-menu.md), si lo has creado. Para crear el suyo,
pulsa **Menús** en la lista **Páginas del portal**, elige el portal en **Menú de** y pulsa **Crear el menú**. Contiene ya la portada, con el texto
**Inicio**, y las páginas publicadas que están directamente dentro de ella.

[Se cambia como el principal](portal-menu.md#cambiar-el-menu), pero solo admite páginas de ese portal, sin **Catálogo** ni
**Autoridades**. En **Más acciones** de cada página, la opción es **Añadir al menú de este portal**.

Puedes crearlo antes de activar la portada. Los visitantes lo ven al momento en las páginas del portal, en lugar del principal, pero
en los resultados, las fichas y los formularios a los que llegan desde ellas ven el principal hasta que la activas.
