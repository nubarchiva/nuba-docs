---
audience: administrator
type: task
tags:
  - Administrar
---

# Guardar los cambios y entender sus avisos

El editor guarda solo cada cambio, también en los elementos de una lista, como las imágenes de un carrusel: no hay
botón de guardar. Junto al estado de la página, un aviso te dice si se ha guardado.

## Guardar un cambio

Un cambio se guarda al salir del campo, con la tecla Tab o pulsando fuera de él. A la izquierda del estado de la
página aparece «Guardando…» y, enseguida, «Guardado».

![El aviso «Guardado» junto al estado de la página.](../../assets/screenshots/es/diffusion-portal/save-changes/saved.png){ width="241" }

Si recargas la página, el cambio sigue ahí. Otros cambios, como añadir un bloque, se guardan igual aunque no muestren
el aviso.

El texto de un **Texto enriquecido** se guarda también mientras escribes, sin salir de él
([Escribir un texto enriquecido](rich-text.md#guardar-mientras-escribes)).

Un dato que el bloque necesita y está vacío no impide guardar: el editor te dice dónde falta
([Completar lo que le falta a un bloque](missing-data.md)).

## Guardar un elemento

En los bloques con una lista de elementos, cada elemento se edita en la pestaña **Elementos**. **Añadir**, con el
nombre de los elementos del bloque, como **Añadir imagen** o **Añadir tarjeta**, crea uno y lo abre; en **Tarjetas**, antes
eliges a qué lleva. Pulsa un elemento de la lista para cambiarlo, y **← Volver** te lleva a la lista sin perder nada.

Cada dato se guarda al salir del campo. Mover un elemento con **Subir** y **Bajar** se guarda al pulsarlo, y quitarlo,
al confirmarlo.

## Cuando un valor no vale

Un valor que el campo no admite, como una dirección de Vimeo en **Dirección en YouTube**, no se guarda:

- Un aviso dice qué bloque no se ha guardado, qué campo tienes que revisar y por qué.

  ![El aviso de un bloque que no se ha guardado, con el campo que hay que revisar.](../../assets/screenshots/es/diffusion-portal/save-changes/not-saved.png){ width="420" }

- Junto al estado de la página aparece «No se ha guardado».
- El campo conserva lo que escribiste y lleva la marca de error con el motivo debajo.

Corrige el valor. Al salir del campo aparece «Guardado» y la marca desaparece.

Si pasas a otro bloque antes de corregirlo, lo escrito no se pierde: al volver, el campo sigue con tu valor y marcado.
Si recargas la página, vuelve al último valor que se guardó. En **Elementos**, la tarjeta de un elemento con un valor
que no vale lo dice con «Valor no válido:» y el nombre del campo. Al pulsarla vuelves a su formulario.

Lo que no se ha guardado no llega a los visitantes al publicar
([Publicar una página](publish.md#publicar)).

## Deshacer lo quitado

Quitar algo con contenido, como un bloque, una sección con sus bloques o una tarjeta con datos, pregunta antes. El
diálogo dice cómo se recupera: con **Deshacer** y, si la página está publicada, también descartando los cambios sin
publicar.

Al confirmar, un aviso dice qué has quitado, por ejemplo «Sección quitada con sus 2 bloques.», con el botón
**Deshacer**. Púlsalo y la página vuelve a estar como antes de quitarlo. El aviso se queda hasta que lo pulses o lo
cierres.

- Solo se deshace lo último que has quitado: si quitas otra cosa, el aviso nuevo sustituye al anterior.
- Si después de quitar cambias la página, en el editor o en otra pestaña, **Deshacer** no cambia nada y lo dice: «No se
  ha deshecho: la página ha cambiado desde que lo quitaste.». Pulsa **Recargar** para ver la página como está.
- Quitar algo vacío no pregunta ni da aviso.

Para volver a una versión anterior de toda la página, usa el historial
([Volver a una versión anterior](versions.md)).
