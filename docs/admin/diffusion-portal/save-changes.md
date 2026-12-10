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

Un cambio se guarda al salir del campo, con la tecla Tab o pulsando fuera de él. A la
izquierda del estado de la página aparece «Guardando…» y, enseguida, «Guardado».

![El aviso «Guardado» junto al estado de la página.](../../assets/screenshots/es/diffusion-portal/save-changes/saved.png){ width="241" }

Si recargas la página, el cambio sigue ahí.

Otros cambios, como añadir un bloque, se guardan igual aunque no muestren el aviso.

## Guardar un elemento

En los bloques con una lista de elementos, cada elemento se edita en la pestaña **Elementos**. **Añadir**, con el
nombre de los elementos del bloque (**Añadir imagen**, **Añadir colección**), crea uno y lo abre; pulsa un elemento de la lista para cambiarlo. Cada dato se guarda al salir del campo, quitar un
elemento, al pulsarlo o, si tiene datos, al confirmar el diálogo que pregunta antes, y mover, al pulsarlo. **← Volver** te lleva a la lista sin perder nada.

## Cuando falta un dato

Un dato que el bloque necesita y está vacío no impide guardar: el cambio se guarda y el editor te dice dónde
falta, sin mensajes que se cierren solos. Por ejemplo, si dejas sin **Portada** una colección de **Fondos y
colecciones**:

- El campo lleva la marca de aviso y, debajo, lo que pasa si no lo completas: «Es un dato obligatorio: sin él, la
  colección no se ve en la página.».
- En la lista de **Elementos**, la colección dice «Falta: Portada. Sin este dato, la colección no se ve en la página.».
  Si le faltan varios, los nombra y dice qué pasa sin cada uno que lo tenga: «Falta: Título, Portada. Sin «Portada»,
  la colección no se ve en la página.».
- La pestaña y el grupo plegado que contienen el campo llevan el icono de aviso con el número de datos que faltan.
- En la página, la tarjeta del bloque lleva ese mismo número. Al pulsarlo, se abre el bloque en el primer dato que
  falta.
- En **Visual**, el sitio de la colección en la página lleva una marca con lo que le falta. Si no tiene portada, se ve
  un hueco con borde discontinuo donde iría. Al pulsar la marca, el editor abre la colección y te lleva al campo.
  Los visitantes no ven esta marca.

Encima de las pestañas, un resumen dice cuántos datos faltan, por ejemplo «Faltan 2 datos en este bloque:», y los
nombra en el orden del formulario, con su elemento delante: «Planos y mapas»: **Portada**. Si faltan más de tres,
**Ver todos** enseña el resto. Al pulsar un nombre, el editor cambia de pestaña si hace falta, abre el elemento y el
grupo y deja el cursor en el campo. El editor no abre nada mientras no lo pulses.

Al completar el último dato, el resumen dice «No falta ningún dato en este bloque.» y desaparece la próxima vez que
abras el bloque.

## Cuando un valor no vale

Un valor que el campo no admite, como un número mayor que el máximo, no se guarda:

- Un aviso dice qué bloque no se ha guardado y qué campo tienes que revisar, por ejemplo «El bloque «Explora el
  archivo» no se ha guardado: revisa «Imágenes por fila en el ordenador». El valor debe ser menor o igual que 12.».

  ![El aviso de un bloque que no se ha guardado, con el campo que hay que revisar.](../../assets/screenshots/es/diffusion-portal/save-changes/not-saved.png){ width="420" }

- Junto al estado de la página aparece «No se ha guardado».
- El campo conserva lo que escribiste y lleva la marca de error con el motivo debajo, por ejemplo «El valor debe ser
  menor o igual que 12.».
- Si el campo está en un grupo plegado, el grupo no se abre solo: su cabecera nombra el campo.

Corrige el valor. Al salir del campo aparece «Guardado» y la marca desaparece.

Si pulsas otro bloque o pasas a otra pestaña antes de corregirlo, lo escrito no se pierde: al volver, el campo sigue
con tu valor y marcado. Si recargas la página, vuelve al último valor que se guardó.

En **Elementos** pasa lo mismo con el formulario de un elemento. Si pulsas **← Volver** antes de corregirlo, la
tarjeta del elemento lo dice, por ejemplo «Valor no válido: Ancho original (píxeles)», y al pulsarla vuelves al
formulario con lo que escribiste, marcado.

Si al guardar otra cosa el aviso dice que un elemento tiene un valor que no es válido, el elemento no se abre solo: su
tarjeta lo dice. Púlsala para ver el campo marcado con su motivo y corregirlo.

## Deshacer lo quitado

Quitar algo con contenido, como un bloque, una sección con sus bloques o una colección con datos, pregunta antes. El
diálogo dice cómo se recupera: con **Deshacer** y, si la página está publicada, también descartando los cambios sin
publicar.

Al confirmar, un aviso dice qué has quitado, por ejemplo «Sección quitada con sus 2 bloques.», con el botón
**Deshacer**. Púlsalo y la página vuelve a estar como antes de quitarlo, con todo lo que se llevó. El aviso se queda
hasta que lo pulses o lo cierres.

- Solo se deshace lo último que has quitado: si quitas otra cosa, el aviso nuevo sustituye al anterior.
- Si después de quitar cambias la página, en el editor o en otra pestaña, **Deshacer** no cambia nada y lo dice: «No se
  ha deshecho: la página ha cambiado desde que lo quitaste.». Pulsa **Recargar** para ver la página como está.
- Quitar algo vacío no pregunta ni da aviso.

## Antes de publicar

Si a la página le falta algún dato o un contenido que ya no está, como una imagen borrada, **Publicar** lo lista antes
de publicar, una línea por cada uno, con lo que pasa si no lo completas cuando el bloque lo dice. Pulsa una línea para
ir a su campo, o publica igualmente ([Publicar](publish.md#publicar)). Lo que no se ha podido guardar por un valor que
no vale no llega a los visitantes.
