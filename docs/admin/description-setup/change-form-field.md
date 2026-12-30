---
audience: administrator
type: task
tags:
  - Administrar
---

# Cambiar los campos de una plantilla

Lo que cambies en una plantilla se aplica a todas las descripciones que la usan, también a las que ya existen, pero no borra
nada de lo que tienen escrito.

En **Administración**, apartado **Configuración de la descripción**, pulsa **Plantillas de descripción** y elige la
plantilla. Los ajustes de cada campo aparecen al lado de la lista.

![Una plantilla con la lista de sus campos y, al lado, los ajustes del campo elegido.](../../assets/screenshots/es/admin/description-setup/field-settings.png){ width="819" }

En **En la ficha** se elige qué se puede hacer con el campo al describir. Con **Solo se lee** se ve su dato, pero no se
puede cambiar. Con **No se muestra**, el campo no aparece, aunque las descripciones que ya tienen ese dato lo siguen mostrando
al consultarlas. Lo mismo pasa si lo quitas, con la diferencia de que, para volver a tenerlo, hay que configurarlo otra vez
desde el principio. Por eso, si es posible que se vuelva a usar, conviene que elijas **No se muestra**.

Los demás ajustes dependen del campo. En los que tienen **Valor por defecto**, como **Nivel de Descripción**, ese valor se
pone solo en las descripciones nuevas, y se guarda aunque el campo no se muestre. Así, una plantilla para series puede dar a
todas el nivel «Serie» sin que nadie tenga que elegirlo.

Los campos más comunes, como **Título** o **Alcance y contenido**, ya tienen una ayuda de nubarchiva. Si escribes otra en
**Ayuda**, la sustituye solo en esa plantilla, y si la borras, vuelve la de nubarchiva.

## Campos con varios datos

Los campos marcados como **Grupo**, como las fechas, reúnen varios datos. Al elegir uno aparece la lista de esos datos, y cada
uno tiene sus propios ajustes. Los que valen para el campo completo, como **Obligatorio**, están en **Todo el grupo**.

## Plantillas de autoridades

Las personas, las instituciones, los congresos, los lugares y las materias tienen cada uno su plantilla, en **Plantillas de
autoridades**, debajo de las de descripción. Sus campos se cambian de la misma forma, pero el del nombre de la autoridad
siempre se muestra y es obligatorio.

## Campos que no se pueden mostrar

Si al describir aparece «Este campo no se puede mostrar.» en el lugar de un campo, es que está mal configurado. En la plantilla
lleva la marca **Revisar**, y al elegirlo se ve qué le pasa. Mientras no se corrija, las descripciones conservan los datos
que ya tenían en él, y se pueden seguir rellenando y guardando los demás campos.
