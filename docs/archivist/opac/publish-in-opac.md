---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Publicar una descripción en el OPAC

Una descripción se publica eligiendo **Acceso Libre** en el campo **Visibilidad** de su formulario. Aparece en el OPAC en cuanto
la guardas, salvo que esté en estado **Eliminada**. Las que se crean a partir de ella con **Guardar y nuevo** son también de
**Acceso Libre**. Para que una descripción deje de estar en el OPAC, se cambia su visibilidad a **Archivo** o a **Privado**. Con
cualquiera de las dos, por defecto solo la ve el personal del archivo.

Para publicar muchas descripciones sin abrirlas una a una, nubarchiva se puede configurar para [cambiar la visibilidad de todos
los resultados de una búsqueda](../describe/edit-description.md#cambiar-muchas-descripciones-a-la-vez).

## Comprobar si una descripción es pública

La ficha indica, debajo de la cabecera, si la descripción está en el catálogo público. Solo lo ve quien puede editarla, y no
aparece si el OPAC no está abierto a quien no tiene cuenta. Si la instalación ofrece sus descripciones por OAI-PMH, la ficha
indica también si están en ese servidor.

![La cabecera de la ficha de una descripción, con la marca «En el catálogo público» bajo «Editar descripción».](../../assets/screenshots/es/publicar-en-el-opac/marcas-de-la-ficha.png){ width="636" }

## Mostrar el campo Visibilidad en el formulario

Por defecto, los formularios no muestran el campo **Visibilidad**. Para activarlo, un administrador tiene que entrar en
**Administración**, apartado **Sistema**, **Variables de configuración**, y crear con **Añadir ...** la variable
`desar.web.forms.hidevisibility`, con el valor `false`. El campo aparece desde ese momento en todos los formularios de
descripción, y para volver a ocultarlo hay que eliminar la variable.

El campo **Estado de la descripción** se activa de la misma forma, con la variable `desar.web.forms.hidedescriptionstate`.

## Cambiar lo que ve el público

Que el público solo vea las descripciones de **Acceso Libre** depende de una búsqueda fija, «Mostrar a usuario PUBLIC solo
visibilidad FREE», que está en **Administración**, apartado **Difusión**, **Búsquedas fijas**. Si un administrador la elimina o le
quita la marca de **Activa**, el público ve todas las descripciones, también las de **Privado**.

Con otras búsquedas fijas, nubarchiva se puede configurar para publicar las descripciones según un campo del formulario, como una
casilla, o para que las que se ofrecen por OAI-PMH no sean las mismas que las del OPAC.
