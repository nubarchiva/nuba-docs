---
audience: visitor
type: reference
tags:
  - Consultar el catálogo
---

# Cómo se escribe una búsqueda

Lo que escribes en la búsqueda sencilla y en cada campo de la búsqueda avanzada se lee igual. Sin nada más, el
catálogo encuentra las descripciones que tienen todas las palabras, sin distinguir mayúsculas ni tildes y con otras
formas de la misma palabra: «padrones» encuentra «padrón».

| Escribes | Encuentra |
|---|---|
| `padrón habitantes` | Las que tienen las dos palabras, en cualquier orden |
| `"libro de cuentas"` | Las que tienen esa frase, con las palabras en ese orden |
| `cuent%` | Las que tienen una palabra que empieza por «cuent»: «cuenta», «cuentas» |
| `%grafo` | Las que tienen una palabra que acaba en «grafo»: «fotógrafo», «cartógrafo» |
| `padrón and habitantes` | Lo mismo que sin `and`: las que tienen las dos palabras |
| `padrón or censo` | Las que tienen una de las dos palabras, o las dos |
| `pósito not grano` | Las que tienen «pósito» pero no «grano» |
| `(padrón or censo) not 1970` | Los paréntesis agrupan: «padrón» o «censo», pero no «1970» |

## Frases exactas

Entre comillas, el catálogo busca la frase tal cual. Normalmente la busca solo en el título, las personas, las
instituciones y los lugares de cada descripción, aunque el archivo puede configurarlo de otro modo. Úsalas cuando sabes el nombre exacto de lo que buscas, como el de
una persona: `"Matías Corbalán Ortega"`.

Pon la frase al principio. Detrás de otra palabra, como en `padrón "libro de cuentas"`, el catálogo responde que no
puede hacer la búsqueda; escribe `"libro de cuentas" padrón`.

## Palabras a medias

`%` sustituye a cualquier número de letras, al principio o al final de una palabra. Sirve cuando no sabes cómo se
escribió una palabra o quieres varias de una vez. Lo que escribes junto a `%` va sin tildes: `fotograf%` encuentra
«fotografía», pero `fotográf%` no la encuentra.

Si `%` encuentra demasiadas descripciones, el catálogo te pide que afines la búsqueda.

## Una palabra u otra, y excluir

`or` encuentra cualquiera de las palabras. `not` deja fuera las descripciones que tienen la palabra que le sigue.
Valen en minúsculas o en mayúsculas. `not` necesita algo delante: `not grano` solo no encuentra nada.

El signo menos y el guion bajo no son operadores: se buscan como parte del texto.

## Fechas

Un año escrito en la caja se busca como una palabra más. Para encontrar lo que es de un periodo, usa **Fecha entre:**
de la [búsqueda avanzada](advanced-search.md#buscar-entre-dos-fechas).
