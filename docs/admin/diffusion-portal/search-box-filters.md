---
audience: administrator
type: task
tags:
  - Administrar
---

# Añadir filtros a la caja de búsqueda

Los filtros de una **Caja de búsqueda** dejan al visitante buscar solo en una parte del catálogo, como las series o
un lugar. Una caja nueva no tiene ninguno.

Selecciona la caja en el editor ([Configurar la caja de búsqueda](search-box.md)). Pulsa el grupo **Filtros** y, en
**Cómo elige el visitante**, elige cómo los ofrece:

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
4. En el campo de debajo, da lo que tiene que cumplir la ficha. Su nombre y su forma dependen de **Buscar por**:
    - **Con o sin digitalizaciones** y **Mapas o fotos**: elige una de las dos.
    - **Archivo** y **Nivel de descripción**: marca uno o varios.
    - **Lugar**, **Materia**, **Persona**, **Institución** y **Congreso**: escribe y elige entre los que tiene el
      catálogo.
    - **Cuadro de clasificación**: escribe parte del título de un nivel y elígelo. Debajo, elige **Lo que depende de
      este nivel** o **Este nivel y lo que depende de él**.
    - **Fecha desde**, **Fecha hasta** y **Fecha exacta**: un año o un día. Una fecha que no existe se marca y no se
      guarda.
    - Lo demás se escribe, con la ayuda que sale debajo.
5. Pulsa **← Volver a «Filtros»**.

![Buscar por en Nivel de descripción y, debajo, los niveles de descripción del catálogo con Serie marcada.](../../assets/screenshots/es/diffusion-portal/search-box/filters.png){ width="394" }

Cada filtro es una tarjeta con su texto y lo que limita, como «Lugar». Salen en la caja en el orden de sus tarjetas,
que cambias con **Subir** y **Bajar**. Estos botones y **Quitar** salen al pasar el ratón por la tarjeta.

Un valor guardado que ya no está en el catálogo se conserva. Un filtro sin **Texto que ve el visitante** se guarda,
pero no se muestra en la caja. Uno que busca por algo y no tiene valor no limita la búsqueda. Su tarjeta dice qué le
falta y qué pasa sin ello, por ejemplo «Falta: Valor. Sin este dato, el filtro no limita la búsqueda.», y
**Publicar** te lo recuerda ([Cuando falta un dato](save-changes.md#cuando-falta-un-dato)). Con **Sin filtros**, los
filtros se conservan y vuelven si eliges otra forma.

Para comprobarlo, pulsa **Vista previa**, elige un filtro y busca. Después, vuelve al editor y pulsa **Publicar**.
