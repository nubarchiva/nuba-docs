---
audience: visitor
type: task
tags:
  - Consultar el catálogo
---

# Hacer una búsqueda avanzada

La búsqueda avanzada encuentra las descripciones que cumplen a la vez todo lo que escribes en sus campos: por ejemplo, una palabra
del título, una persona y un periodo. Se abre con **Búsqueda avanzada**, debajo del título **Búsqueda**, y en sus campos [se escribe
igual](search-syntax.md) que en la búsqueda sencilla.

## Qué busca cada campo

| Campo | Dónde busca |
|---|---|
| **Cualquier término:** | En todos los datos de la descripción, como la búsqueda sencilla |
| **Título:** | Solo en el título |
| **Persona:**, **Institución:** y **Lugar:** | En las personas, instituciones y lugares relacionados con la descripción, como quien produjo los documentos o de quien tratan. Un lugar encuentra también [lo que tiene dentro](search-catalog.md#buscar-una-materia-o-un-lugar) |
| **Materia:** | En los temas con los que el archivo ha clasificado la descripción, también con [los que tiene dentro](search-catalog.md#buscar-una-materia-o-un-lugar) el que buscas |
| **Soporte:**, **Número de caja o libro:** y **Número de expediente:** | En esos datos, tal como los registró el archivo |

En **Persona:** e **Institución:**, si eliges una de las [propuestas](search-catalog.md#elegir-una-propuesta) que aparecen al
escribir, se busca ese nombre exacto. En **Persona:** se proponen también las familias. Si no eliges ninguna, se encuentran todos los nombres que tienen las palabras que has escrito.

Mientras escribes en **Lugar:** o en **Materia:**, pueden aparecer debajo los que tiene el catálogo. Si eliges uno, se buscan solo sus
descripciones y las de los que tiene dentro; si no, se busca el texto que has escrito.

El archivo elige qué campos tiene su catálogo, así que puede haber otros o faltar alguno de estos.

En **Cuadro de clasificación:** no se escribe: con su lupa se elige un fondo o una serie, y la búsqueda se limita a las
descripciones que hay dentro. El fondo o la serie que has elegido no aparece en los resultados, y si no tiene nada dentro, no se
encuentra ninguna descripción. La lupa de **Lugar:** abre la lista de lugares, para elegir uno en vez de escribirlo.

## Buscar entre dos fechas

El periodo se escribe en **Fecha entre:** y en **y**. Si dejas vacía una de las dos fechas, queda abierto por ese lado. La
búsqueda encuentra las descripciones cuyas fechas coinciden en algún momento con el periodo: entre 1850 y 1860 están un expediente
de 1857 y también una serie de 1612 a 1985.

Una fecha aproximada, como «c. 1928» o «hacia 1928», se encuentra también al buscar unos años antes o después. Una descripción con
varios periodos, como «1923-1932, 1936-1945», no aparece si buscas solo los años que quedan entre ellos.

Las fechas se pueden escribir así:

| Formato | Ejemplo |
|---|---|
| Año | `1857` |
| Día, mes y año con barras o guiones | `12/03/1857`, `12-03-1857` |
| Día, mes con su nombre y año | `12 de marzo de 1857`, `12 mar 1857`, `12-marzo-1857` |
| Año y mes, o año, mes y día, seguidos | `185703`, `18570312` |

Una fecha escrita de otra forma, como `marzo de 1857`, no se tiene en cuenta, y la búsqueda se hace sin ella. Para buscar un mes
entero se escribe el mismo mes en los dos campos: `185703` en **Fecha entre:** y `185703` en **y**.

## Limitar la búsqueda

Las descripciones pueden ser de un fondo entero, de una serie, de un expediente o de un solo documento. En **Nivel de
descripción** se eligen las que se buscan: con solo **Expediente** y **Documento** marcados, no aparecen fondos ni series.
