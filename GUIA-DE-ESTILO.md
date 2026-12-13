# Guía de estilo de la documentación de usuario

Cómo se escribe una página de este sitio. Antes de proponer un cambio se repasa la lista de comprobación.

## El principio

Una página sirve si responde pronto a la duda con la que se llega a ella. Quien la abre usa aplicaciones web a diario:
sabe rellenar un formulario, moverse por un menú y pulsar un botón. La página explica lo propio de nubarchiva, lo que no
se ve en la pantalla y lo que tiene consecuencias. Ante un caso que las reglas no cubran, se elige lo que deja la
respuesta antes y con menos texto.

- Correcto: «**Continuar a la vista pública** muestra la página, pero cierra tu sesión de gestión.» (`publish.md`).
- Incorrecto: una tabla de lo que abre cada entrada del menú.

## Lo que la página promete

La guía es una promesa pública a quien la lee. Una página dice solo lo que se ha visto funcionar en la aplicación, o
cómo debe ir lo que al escribirla se encuentra roto o sin configurar, si está claro y su arreglo está pedido. Enseña la
forma recomendada de hacer la tarea, no todo lo que la aplicación admite.

- Correcto: explicar la forma de escribir una fecha que la búsqueda entiende.
- Incorrecto: enumerar también las formas que hoy acepta sin que nadie lo haya decidido.

Lo que una página dice de cómo se comporta la aplicación lo comprueba un caso de las pruebas de extremo a extremo,
en `plans/` de `nuba-qa`. El caso nombra la página por su ruta dentro de `docs/`, como
`archivist/search/simple-search.md`, para que quien lo vea fallar sepa qué página ha dejado de ser cierta. Entonces
se corrige la aplicación o la página, nunca se quita el caso para que pase. La página nueva de una tarea, un concepto o
una consulta llega con su caso.

Al escribir una página puede aparecer algo que la aplicación no hace como debe. La página nunca enseña un rodeo:

- Si falla y está claro cómo debe ir, la página cuenta cómo debe ir, y se pide el arreglo en una incidencia.
- Si falta una configuración de serie, la página da por hecha la más razonable para su lector, y se pide en una
  incidencia que venga así de serie.
- Si no está claro cómo debe ir, la página dice solo lo que se ha visto funcionar sin rodeos, aunque la tarea se quede
  sin página.

Con incidencia, lo que hoy no se cumple se comprueba aparte, con la etiqueta `known-bug` y la referencia de la
incidencia. Lo demás que dice la página sigue en sus pruebas de siempre. Quien arregla la incidencia quita la
etiqueta. La página no nombra la incidencia ni dice que algo falla. Esto vale solo para lo que se encuentra al
escribir: si deja de cumplirse algo que la página ya contaba, se corrige como dice el párrafo anterior.

Por ejemplo, si el icono **Eliminar** de la **Relación de Autoridades** abriera la ficha de consulta en lugar de pedir
confirmación para borrar:

- Correcto: la página de eliminar una autoridad empieza por pulsar ese icono.
- Incorrecto: enseñar a llegar a la confirmación por otro camino, o dejar la tarea sin página aunque esté claro cómo
  debe ir.

## Para quién es cada página

La guía tiene cuatro lectores, y cada página es de uno solo. Solo «Novedades» es para todos.

- El visitante del catálogo público. Suele llegar desde el catálogo de un archivo, sin haber visto la aplicación de
  gestión. Su página se entiende sola y no usa el vocabulario de la gestión del archivo.
- El archivero, que viene por su trabajo diario: buscar, describir, las digitalizaciones, publicar en el catálogo,
  las solicitudes, los ingresos y las valoraciones.
- Quien administra la aplicación en su archivo: usuarios, formularios, listas de valores, importación y el portal de
  difusión.
- Quien mantiene el servidor donde funciona nubarchiva: la medición de la actividad de cada nodo.

Si una tarea sirve a dos lectores, la página es del que la hace más a menudo. Las páginas de los otros la enlazan.

## Qué entra en la guía

Una página entra si contesta que sí a tres preguntas:

1. ¿Lo necesita uno de los cuatro lectores para su trabajo normal, y se puede decir con sus palabras?
2. ¿La pantalla no la resuelve ya? Si la pantalla puede contestar la duda, se cambia la pantalla y no se escribe la
   página.
3. ¿Hay algo propio de nubarchiva que entender, o una consecuencia que no se ve?

La guía cuenta qué hace cada herramienta y qué consecuencias tiene. No impone una forma de trabajar.

Lo que no entra tiene otro sitio:

| Qué | Dónde va |
|---|---|
| Lo que cambia en una versión | Las notas de la versión, de las que sale la página «Novedades» |
| Un caso límite o un error poco frecuente | El aviso de la pantalla, que dice qué hacer |
| Los pasos para actualizar una instalación | La nota de actualización de la versión |
| Cómo funciona la aplicación por dentro | La documentación técnica del producto |
| Lo que configura o desarrolla un cliente, y el trabajo con varias instituciones | La documentación de ese cliente |

## Tipos de página

La tarea es el tipo corriente: explica una sola tarea, de principio a fin. Si necesita dos, son dos páginas
enlazadas. Ejemplo: `archivist/digitizations/regenerate-file-thumbnail.md`.

El concepto explica algo que hay que entender antes de hacer varias tareas, como qué ve cada rol. Va aparte para no
repetirlo en cada tarea. Se titula con lo que explica: «Qué ve cada rol».

La consulta reúne datos que se miran mientras se trabaja, en una tabla o una lista: las columnas de una hoja de
importación o cómo se escribe una búsqueda. Se titula con lo que reúne: «Columnas de la hoja de importación».

Un área tiene pocos conceptos y consultas. La mayoría de sus páginas son tareas.

La portada de un área se titula con el nombre del área, dice para qué sirve, lista sus tareas y explica lo que
necesitan todas antes de empezar. Es el `index.md` de la carpeta del área. Ejemplo de cómo se escribe:
`operate/metrics/index.md`, aunque sus nueve tareas pasan del tope. Una portada lista ocho tareas como mucho.
Para añadir otra, se funde con una que ya está o se explica en el pull request por qué hace falta.

La portada de un lector lista sus áreas, o sus tareas si no tiene áreas, y es el `index.md` de su carpeta. «Novedades»
tiene una entrada por versión, con lo que cambia para quien usa nubarchiva, y el portal de difusión tiene la suya en
`news/diffusion-portal.md`. El título de cada entrada acaba en su dirección fija, la versión: `{ #2.26.18 }`. El
changelog de cada instalación remite a ella, así que no se cambia. Dentro de Añadido, Cambiado y Corregido, lo de cada
versión va agrupado por el área de la guía de la que trata, en su orden, y lo que no es de ninguna, al final, en
«Otros cambios». El título de cada área lleva a su portada en la guía, y el de un área sin portada, como las del
portal, y «Otros cambios» van sin enlace. Debajo de la introducción, un índice lleva a cada versión. Todo ello lo
escribe `tools/write_news.py`; si la herramienta deja una línea en un área que no es la suya, se mueve a mano.

## Dónde va cada página

Cada lector tiene su carpeta en `docs/` y su pestaña en el sitio: `visitor/` («Consultar el catálogo»), `archivist/`
(«Trabajar en el archivo»), `admin/` («Administrar») y `operate/` («Mantener la instalación»). Dentro, cada área
tiene su carpeta, con el nombre que lleva en la aplicación, en el menú o en los apartados de **Administración**.

- Correcto: `admin/users/create-user.md`, en el área «Usuarios y auditoría» de «Administrar».
- Incorrecto: una carpeta por cambio del producto, o una página suelta en la raíz de un lector.

Un lector o un área entran en el sitio con su primera página, nunca vacíos.

Una dirección publicada no se rompe nunca. La página que se mueve, se funde o se retira deja su línea en
`redirects.yml`: la página antigua y la que la sustituye, o la portada que la recoge. La construcción escribe un salto
por cada línea y comprueba que cada dirección de `tools/published.txt` responde.

El botón «Ayuda» de la aplicación pide la ayuda de su pantalla por un identificador, y `help.yml` dice qué página
la atiende. Si esa página se mueve, se funde o se retira, su línea de `help.yml` pasa a la que la sustituye; el
identificador no se quita nunca.

## Extensión máxima: 600 palabras

Una página tiene como mucho 600 palabras, sin contar la cabecera. Si no cabe, es que explica más de una tarea o lo que
la aplicación ya dice en pantalla. «Novedades» no tiene tope.

## El título es la tarea

El título de una tarea dice lo que el lector quiere hacer, en infinitivo y con sus palabras, no con las del código ni
con el nombre técnico de la pantalla.

- Correcto: «Seleccionar un bloque», «Montar un carrusel de imágenes» (`select-block.md`, `carousel.md`).
- Incorrecto: «Panel de propiedades», «Gestión de la publicación».

«Montar» vale: el diccionario de la RAE no lo marca y la aplicación no rotula la tarea entera, solo sus pasos
(**Añadir bloque**).

La entrada de la página en `nav` de `mkdocs.yml` es su título o una forma más corta.

- Correcto: «Montar un carrusel» en `nav` para la página «Montar un carrusel de imágenes» (`carousel.md`).

## El resultado, en la primera frase

La primera frase dice qué consigue el lector o qué hace la aplicación. Después, los pasos. El contexto y los matices
van al final, y solo si cambian lo que el lector va a hacer.

- Correcto: «El editor guarda cada cambio solo: no hay botón de guardar.» (`save-changes.md`).
- Incorrecto: empezar explicando cómo funciona el guardado por dentro.

## Pasos numerados

Las acciones propias de la tarea van en una lista numerada, en su orden. Rellenar un formulario o aceptar una
ventana no es un paso. Tras la acción se dice solo lo que la pantalla no muestra o lo que tiene consecuencias.

- Correcto: «Arriba, pulsa **Móvil**, **Tableta** o **Escritorio**. La página se dibuja con el ancho de ese
  dispositivo: 375, 768 o 1280 píxeles.» (`publish.md`).
- Incorrecto: tres pasos para escribir el usuario, escribir la contraseña y pulsar **Entrar**.

Si la tarea se hace de varias formas, cada una va en su sección, con su lista. Una alternativa corta, como el
teclado, va en una frase tras la lista.

## Tuteo, con la voz del producto

Se habla al lector de tú, con la voz formal de los textos de la aplicación.
El registro es el cuidado que espera quien trabaja en un archivo o una biblioteca, sin coloquialismos, y la cercanía
la da el tú; para matizar se usan el condicional con «si» y las construcciones con «se». La fuente de esta voz es
la guía de microcopy del producto (`microcopy-guidelines.md` del workspace, §1).

- Correcto: «Los visitantes del portal no ven nada de lo que cambias hasta que publicas.» (`publish.md`).
- Correcto: «Si recargas la página, el cambio sigue ahí.» (`save-changes.md`).
- Incorrecto: «El usuario deberá pulsar…», «Pulse…».

## Castellano de España

Si el diccionario de la RAE marca un uso como de América, se escribe el de España.

- Correcto: «un móvil» (`publish.md`). Incorrecto: «un celular».
- Correcto: «En cuanto sales…». Incorrecto: «Recién sales…».
- Correcto: «Si no encuentras **Publicar**…». Incorrecto: «Si no ubicas **Publicar**…».

## Castellano fácil de traducir

Habrá versión en inglés, así que se escribe para que se traduzca frase a frase:

- Una idea por frase. Dos verbos principales unidos por «y» suelen ser dos frases.
- Sin incisos entre rayas ni paréntesis largos.
- Sin modismos ni juegos de palabras.
- Una palabra, un sentido en toda la página. Si el lector «pulsa» un botón, no lo «presiona» ni lo «clica» después.

Ejemplo correcto: «Para cambiar un bloque, primero lo seleccionas. Sus opciones se abren en el panel de la derecha.»
(`select-block.md`).

Las reglas generales de redacción están en la guía de idioma del workspace (`language-guidelines.md`, §2 y §5).

## Botones, menús y campos, como los rotula la aplicación

Lo que se ve escrito en pantalla se nombra con el texto exacto de la aplicación, con sus mayúsculas:

- Botones, menús, pestañas y campos, en negrita: **Publicar**, **Vista previa**, **Más acciones**.
- Los avisos y mensajes, entre comillas angulares y completos: «¡Publicado! Los visitantes ya ven tus cambios.»
  (`publish.md`).
- Para llegar a una pantalla, su ruta en un solo paso: «En **Administración**, apartado **Difusión**, pulsa **Páginas
  del portal**.». Incorrecto: dos pasos, uno por menú.

El texto se comprueba en el código o en la pantalla, nunca de memoria. Si la aplicación cambia un rótulo, la página
cambia con ella.

Las teclas van en texto normal: Tab, Intro.

## Página de producto, sin cliente

La página de producto describe la tarea tal como la ofrece nubarchiva:

- No nombra clientes, instituciones reales ni su configuración.
- Nombra como posibilidades las capacidades de personalización de la tarea: «se puede configurar para…».
- Habla de una sola institución: «la web pública de tu archivo» (`admin/diffusion-portal/index.md`). No menciona el
  trabajo con varias instituciones, ni como capacidad: va en la documentación del cliente que lo usa. Incorrecto:
  «nubarchiva se puede configurar en modo multi-institución».

La página de un cliente explica cómo tiene configuradas esas personalizaciones y sus desarrollos propios, y remite a
la página de producto para lo común.

## Capturas e imágenes de la aplicación

- Toda captura de la aplicación la genera la orden de capturas (`nuba-capture` del módulo `docs-capture` de `nuba-qa`)
  y está en su manifiesto. Una captura hecha a mano no se sube.
- Su letra se lee sin esfuerzo a la anchura con que el sitio la muestra, con la escala de la orden. La imagen no se
  recorta ni se escala a mano: se cambia el paso de la orden y se vuelve a ejecutar.
  - Correcto: cambiar el paso `portal.save-changes` si no se lee el aviso «Guardado».
  - Incorrecto: el menú superior entero en una franja de 1038 × 89 píxeles, de letra diminuta en el sitio.
- Una captura va solo donde ayuda a localizar algo en la pantalla o a reconocer el resultado.
- La captura acompaña al paso que muestra, nunca lo sustituye: la página se entiende sin ver las imágenes.
- Cada imagen lleva un texto alternativo que dice lo que muestra.

## Oscaria, el mundo de los ejemplos

Ejemplos y capturas usan un mismo mundo inventado: Oscaria, un municipio que no existe, y su Archivo
Municipal, la única institución que aparece.

- Oscaria está en los datos: nombres de fondos, series, fechas, personas. La página nunca cuenta historias de Oscaria
  ni la presenta.
- Sus datos están solo en `docs-capture` de `nuba-qa`, y la página los usa tal cual.
- Ningún ejemplo usa una institución, un municipio o una persona reales.

## Imágenes del contenido de ejemplo

Las imágenes de los documentos de ejemplo:

- muestran objetos de archivo, como documentos, mapas o fotografías antiguas, y no lugares reconocibles;
- son de dominio público o CC0;
- llevan su procedencia (origen, autor y licencia) registrada junto al fichero, en `docs-capture`.

## La cabecera de la página

Cada página empieza por una cabecera que dice para quién es y de qué tipo. La portada del sitio, `docs/index.md`, no
la lleva.

```yaml
---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
since: 2.26.18
---
```

| Campo | Valores |
|---|---|
| `type` | `task`, `concept`, `reference`, `area`, `audience` o `news`, en el orden de «Tipos de página» |
| `audience` | Uno solo: `visitor`, `archivist`, `administrator` u `operator`. «Novedades» no lo lleva |
| `tags` | El nombre de la pestaña de ese lector, el único de la lista. «Novedades» no lo lleva |
| `since` | Opcional. La versión de nubarchiva desde la que vale lo que dice la página, como `2.26.18` |
| `hide` | Opcional. Lo que el sitio no enseña junto a la página: `navigation`, `toc` o los dos |

`since` se escribe cuando ya existe la versión etiquetada que trae lo que la página explica. Mientras la página está
solo en `develop`, no lo lleva. Tampoco se pone de memoria en una página que ya estaba publicada.

`hide` es para las páginas que no necesitan la barra lateral o el índice, como «Novedades». Ningún otro campo vale.
Tampoco `status`: lo que está publicado lo decide la rama, porque `main` contiene lo que ya está en una versión
etiquetada ([README](README.md#cuándo-se-publica-una-página)).

`tags` es la etiqueta que el sitio enseña junto al título de la página y en cada resultado de la búsqueda, para que
el lector sepa de quién es. Repite `audience` con el nombre que ve el lector.

`python3 tools/check_pages.py` comprueba la cabecera de todas las páginas. Comprueba también que una portada se
llame `index.md`, que el título de una tarea empiece por una palabra terminada como un infinitivo y los dos topes: 600
palabras por página y ocho tareas por portada. Las páginas que hoy pasan de un tope están en `tools/limits.yml`, a la
espera de fundirse; la lista solo mengua. La construcción del sitio falla si encuentra algo, salvo una página de esa
lista que ya cumple su tope o que ya no existe: de esa solo avisa, para quitarla de la lista, y el sitio se publica.

## Lista de comprobación

1. La página es de un solo lector y contesta que sí a las tres preguntas de «Qué entra en la guía».
2. Una tarea, un concepto o una consulta por página; una portada lista ocho tareas como mucho.
3. 600 palabras o menos, sin la cabecera.
4. El título de una tarea dice la tarea, en infinitivo y con las palabras del lector.
5. La primera frase dice el resultado.
6. Ningún paso enseña a rellenar un formulario, aceptar una ventana ni moverse por un menú.
7. Tuteo, con la voz de la aplicación, en castellano de España.
8. Una idea por frase, sin incisos entre rayas ni modismos.
9. Cada rótulo y aviso coincide letra a letra con la aplicación.
10. No nombra clientes, instituciones reales ni el trabajo con varias instituciones; las personalizaciones, como
    capacidades.
11. Cada captura sale de la orden sin retoques, se lee en el sitio y ayuda a localizar algo o a ver el resultado.
12. Ejemplos con los datos de Oscaria, sin relato, e imágenes de dominio público o CC0 con su procedencia registrada.
13. La cabecera dice el público, su etiqueta y el tipo, `python3 tools/check_pages.py` no encuentra nada y la página
    está en la carpeta de su área y en `nav` de `mkdocs.yml`.
14. Si la página se mueve, se funde o se retira, deja su línea en `redirects.yml` y pone al día las suyas de
    `help.yml`.
15. Lo que dice se ha visto funcionar o, si falla o falta configuración y está claro cómo debe ir, lo cuenta así, con
    su incidencia y su caso `known-bug`. Es la forma recomendada y, si dice cómo se comporta la aplicación, un caso de
    `nuba-qa` lo comprueba y nombra la página.
