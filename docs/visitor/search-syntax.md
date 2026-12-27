---
audience: visitor
type: reference
tags:
  - Consultar el catálogo
---

# Cómo se escribe una búsqueda

Estas formas de escribir valen en la [búsqueda sencilla](search-catalog.md) y en los campos de la [búsqueda
avanzada](advanced-search.md).

| Escribes | Encuentra |
|---|---|
| `padrón habitantes` | Las que tienen las dos palabras, en cualquier orden |
| `"libro de cuentas"` | Las que tienen esa frase, con las palabras en ese orden |
| `cuent%` | Las que tienen una palabra que empieza por «cuent»: «cuenta», «cuentas» |
| `%grafo` | Las que tienen una palabra que acaba en «grafo»: «fotógrafo», «cartógrafo» |
| `padrón and habitantes` | Lo mismo que sin `and`: las que tienen las dos palabras |
| `padrón or censo` | Las que tienen una de las dos palabras, o las dos |
| `pósito not grano` | Las que tienen «pósito» pero no «grano» |
| `(padrón or censo) not 1970` | Las que tienen «padrón» o «censo», pero no «1970» |

## Frases exactas

Las comillas sirven para buscar un nombre que conoces con exactitud, como el de una persona: `"Matías Corbalán Ortega"`. La frase
se busca solo en el título, las personas, las instituciones y los lugares de cada descripción, salvo que el archivo lo haya
configurado de otro modo.

La frase va siempre al principio: `"libro de cuentas" padrón`. Si se escribe detrás de otra palabra, como en `padrón "libro de
cuentas"`, el catálogo responde que no puede hacer la búsqueda.

## Palabras a medias

`%` ocupa el lugar de las letras que faltan, al principio o al final de una palabra. Sirve cuando no sabes cómo está escrita,
y también para buscar a la vez todas las que empiezan o acaban igual. Las letras que lo acompañan se escriben en minúsculas y
sin tildes: `fotograf%` encuentra «fotografía», y `Fotograf%` o `fotográf%`, no.

Cuando hay demasiadas descripciones con esas letras, el catálogo pide que afines la búsqueda.

## Una palabra u otra, y excluir

`and`, `or` y `not` se pueden escribir en minúsculas o en mayúsculas. `not` excluye las descripciones que tienen la palabra
siguiente, y necesita otra delante: `not grano` no encuentra nada.

El signo menos no sirve para excluir: se busca como parte del texto.

## Fechas

Un año escrito en la búsqueda sencilla se busca como una palabra más. Para encontrar lo que es de un periodo está **Fecha
entre:**, en la [búsqueda avanzada](advanced-search.md#buscar-entre-dos-fechas).
