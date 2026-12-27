---
audience: administrator
type: task
tags:
  - Administrar
---

# Importar un tesauro

Con una hoja de cálculo cargas de una vez las materias o los lugares de tu archivo, cada término dentro del que lo
contiene. Desde entonces, quien busca un término encuentra también lo descrito con los que tiene dentro.

1. En **Administración**, apartado **Importación y exportación**, pulsa **Importación de un tesauro**.
2. En **Tesauro**, elige **Materias** o **Lugares**. Cada hoja contiene solo uno de los dos.
3. Prepara la hoja, con un término en cada fila. En **Descargar una hoja de ejemplo:** tienes una de cada tipo, con
   todas las columnas.
4. Pulsa **Elegir hoja** y elige la tuya. **Qué va a cambiar** cuenta los términos nuevos y los que cambian. Para verlos
   en su lugar, despliega **Cómo quedará el tesauro**. Todavía no se ha importado nada.

    ![«Qué va a cambiar», con el número de términos nuevos, y «Cómo quedará el tesauro», con las materias de la hoja en árbol. Debajo, «Importar hoja».](../../assets/screenshots/es/admin/import-export/import-thesaurus/preview.png){ width="652.5" }

5. Lee **Qué conviene revisar**, si aparece, y pulsa **Importar hoja**.

La importación continúa aunque salgas de la página. Cuando termina, las descripciones afectadas se vuelven a indexar
solas. Hasta entonces, las búsquedas pueden no encontrar lo nuevo.

## Las columnas de la hoja

Los títulos van en la primera fila de la primera pestaña. Si una celda contiene varios valores, sepáralos con una barra
vertical, `|`.

| Columna | Qué contiene |
|---|---|
| **Término** | El nombre con el que se describe. Es la única obligatoria |
| **Término general** | El término que lo contiene, como «Agricultura» para «Préstamos de grano». Tiene que estar en la hoja o en el tesauro. Vacía, un término que aún no está en el tesauro queda en el primer nivel |
| **Formas no preferentes** | Otros nombres de lo mismo, que también sirven para buscarlo |
| **Términos relacionados** | Otros términos con los que tiene relación, sin que uno contenga al otro |
| **Nota de alcance** | Qué abarca el término y qué no |

## Si la hoja contiene errores

La hoja no se importa hasta que está bien entera. La pantalla indica la fila de cada error y cómo se corrige.

![La lista de errores de una hoja, con su fila, su término, «Qué ocurre» y «Cómo se corrige».](../../assets/screenshots/es/admin/import-export/import-thesaurus/problems.png){ width="636" }

Corrige la hoja y elígela de nuevo con **Elegir otra hoja**.

## Los términos que ya existen

La importación los reconoce por su nombre y conservan sus descripciones. Puedes completar la hoja e importarla otra vez:

- Lo que contiene una celda sustituye a lo que hay en el tesauro.
- Una celda vacía no elimina nada. Un término que ya está dentro de otro sigue ahí.
- Un término que no está en la hoja se queda en su lugar.

Para corregir un nombre, [cambia primero el de la autoridad](../../archivist/authorities/rename-authority.md) y después
el de la hoja, en todas las celdas donde aparece. Si solo cambias uno de los dos, la importación crea otro término.

## Lo que no se puede deshacer

Ninguna importación se puede deshacer. Antes de importar, busca estos dos avisos en **Qué conviene revisar**:

- Una forma no preferente que era una materia o un lugar aparte se une al término de su fila, que recibe sus
  descripciones.
- Si la celda **Formas no preferentes** contiene unas y le falta otra que el término ya tenía, esa vuelve a ser un
  término aparte, sin descripciones y fuera del tesauro.

La pantalla avisa también de los términos que solo se distinguen en las tildes o las mayúsculas.
