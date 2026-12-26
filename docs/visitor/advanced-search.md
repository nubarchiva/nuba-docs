---
audience: visitor
type: task
tags:
  - Consultar el catálogo
---

# Hacer una búsqueda avanzada

La búsqueda avanzada encuentra las descripciones que cumplen a la vez todo lo que escribes en sus campos: por ejemplo,
una palabra del título, una persona y un periodo.

1. En el menú de arriba, pulsa **Búsqueda avanzada**.
2. Escribe en cada campo que te interese y pulsa **Buscar**. Los campos vacíos no cuentan.

**Limpiar** vacía los campos para empezar otra búsqueda.

En cada campo vale lo mismo que en la búsqueda sencilla: frases entre comillas, `%`, `or` y `not`
([Cómo se escribe una búsqueda](search-syntax.md)).

## Qué busca cada campo

| Campo | Dónde busca |
|---|---|
| **Cualquier término:** | En todos los datos de la descripción, como la búsqueda sencilla |
| **Título:** | Solo en el título |
| **Persona:**, **Institución:** y **Lugar:** | En las personas, instituciones y lugares relacionados con la descripción, como quien la produjo o de quien trata. Un lugar encuentra también [lo que tiene dentro](search-catalog.md#buscar-una-materia-o-un-lugar) |
| **Materias:** | En los temas con los que el archivo ha clasificado la descripción, también con [los que tiene dentro](search-catalog.md#buscar-una-materia-o-un-lugar) el que buscas |
| **Soporte:**, **Número de caja o libro:** y **Número de expediente:** | En esos datos, tal como los registró el archivo |

**Cuadro de clasificación:** no se escribe: su lupa abre el cuadro del archivo para elegir un fondo o una serie, y la
búsqueda se limita a lo que contiene. El fondo o la serie elegidos no salen en los resultados, y si no contienen nada,
la búsqueda no encuentra ninguna descripción. Junto a **Lugar:**, la lupa abre la lista de lugares, para elegir
uno en lugar de escribirlo.

## Buscar entre dos fechas

Escribe el principio del periodo en **Fecha entre:** y el final en **y**. Encuentra las descripciones cuyas fechas
coinciden con el periodo en algún momento: entre 1850 y 1860 encuentra un expediente de 1857 y también una serie de
1612 a 1985. Si dejas vacía una de las dos, el periodo queda abierto por ese lado.

Una fecha aproximada, como «c. 1928» o «hacia 1928», se encuentra también buscando unos años antes o después. Si la
descripción tiene varios periodos, como «1923-1932, 1936-1945», no sale al buscar solo los años que quedan entre ellos.

Las fechas se pueden escribir así:

| Formato | Ejemplo |
|---|---|
| Año | `1857` |
| Día, mes y año con barras o guiones | `12/03/1857`, `12-03-1857` |
| Día, mes con su nombre y año | `12 de marzo de 1857`, `12 mar 1857`, `12-marzo-1857` |
| Año y mes, o año, mes y día, seguidos | `185703`, `18570312` |

Si escribes la fecha de otra forma, por ejemplo `marzo de 1857`, la búsqueda no tiene en cuenta ese campo.

## Limitar la búsqueda

A los lados de los campos tienes tres recuadros más. En **Nivel de descripción**, quita la marca de los niveles que
no te interesan: por ejemplo, deja solo **Expediente** y **Documento** para no ver fondos ni series. En **Tipo de
contenido**, elige si quieres solo las descripciones con contenido digital o solo las que no lo tienen. Y en
**Archivos**, si el catálogo reúne varios archivos, deja marcados aquellos en los que quieres buscar.

El catálogo de tu archivo puede ofrecer otros campos o no tener alguno de estos: el archivo elige cuáles enseña.
