# Configurar la caja de búsqueda

El bloque **Caja de búsqueda** pone en la página un buscador del catálogo del archivo. Puede llevar un enlace a la
búsqueda avanzada y unos filtros para buscar solo en una parte del catálogo, como las series.

## Añadir la caja de búsqueda

1. Abre la página en el editor ([Antes de empezar](index.md#antes-de-empezar)).
2. Pulsa **Añadir bloque** y elige **Caja de búsqueda**. Sus opciones se abren a la derecha.
3. Arriba están **Título**, **Subtítulo** e **Imagen de fondo**, con un ejemplo. Cámbialos por los tuyos o déjalos
   vacíos ([Cambiar o quitar la imagen](choose-images.md#cambiar-o-quitar-la-imagen)). Las demás opciones están en
   grupos plegados ([Ver y cambiar las demás opciones de un bloque](block-options.md)).

En el grupo **Fondo**, **Altura** da el alto de la caja en la página: **Baja**, **Media**, la que tiene una caja nueva,
o **Alta**.

## El enlace a la búsqueda avanzada

Una caja nueva no tiene enlace. Para ponerlo, pulsa el grupo **Búsqueda avanzada** y, en **Al pulsar el enlace**,
elige qué pasa:

- **Ir a otra página**: el enlace lleva a la página cuya dirección escribes en **Página de búsqueda avanzada**. Si
  está vacía, el enlace no aparece.
- **Abrir la búsqueda avanzada en la caja** o **Abrir la búsqueda experta en la caja**: ese formulario se abre en la
  misma caja, sin salir de la página.

Con un enlace aparecen sus opciones: **Texto del enlace**, **Icono**, **Dónde va el enlace** y **Alineación del
enlace**. Para quitarlo, elige **No hay enlace**.

## Los filtros

Los filtros limitan la búsqueda a una parte del catálogo. Una caja nueva no tiene ninguno. Pulsa el grupo **Filtros**
y, en **Cómo elige el visitante**, elige cómo los ofrece:

| Opción | Qué ve el visitante |
|---|---|
| **Una lista junto al campo de búsqueda** | Una lista desplegable junto al campo, que empieza por el primer filtro. |
| **Botones debajo de la caja** | Un botón por filtro. **Alineación de los filtros** los coloca. |
| **Una lista debajo de la caja** | Una lista desplegable debajo de la caja. **Alineación de los filtros** la coloca. |
| **Sin filtros** | Nada: busca en todo el catálogo. |

Para añadir un filtro:

1. Pulsa **Añadir filtro**. Se abren sus campos, vacíos, con «Editando: Filtro sin título». Si vuelves a la lista sin
   escribir nada, el filtro no se queda.
2. En **Texto que ve el visitante**, escribe su nombre, por ejemplo `Series`.
3. En **Buscar por**, elige qué limita la búsqueda. Para encontrarlo, abre el desplegable y escribe parte del nombre. Para un filtro como «Todo», déjalo en **No limita la búsqueda**.
4. En **Valor**, escribe lo que tiene que cumplir la ficha. Su ayuda te dice qué escribir para lo elegido en
   **Buscar por**.
5. Pulsa **← Volver a «Filtros»**.

![El formulario de un filtro nuevo de una Caja de búsqueda ya relleno: el texto que ve el visitante, Buscar por Lugar y el valor.](../../assets/screenshots/es/diffusion-portal/search-box/filters.png){ width="394" }

Cada filtro es una tarjeta con su texto y lo que limita, como «Lugar». Salen en la caja en el orden de sus tarjetas,
que cambias con **Subir** y **Bajar**. Estos botones y **Quitar** salen al pasar el ratón por la tarjeta.

Un filtro sin **Texto que ve el visitante** se guarda, pero no se muestra en la caja. Uno que busca por algo y no
tiene **Valor** no limita la búsqueda. Su tarjeta dice qué le falta y qué pasa sin ello, por ejemplo «Falta: Valor.
Sin este dato, el filtro no limita la búsqueda.», y **Publicar** te lo recuerda
([Cuando falta un dato](save-changes.md#cuando-falta-un-dato)). Con **Sin filtros**, los filtros se conservan y
vuelven si eliges otra forma.

Para comprobarlo, pulsa **Vista previa**, elige un filtro y busca. Después, vuelve al editor y pulsa **Publicar**.
