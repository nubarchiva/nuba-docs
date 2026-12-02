# Regenerar las miniaturas desde Administración

En una instalación con instituciones, **Administración** tiene además la página **Regenerar miniaturas**, que regenera
todo el almacén y sirve para lanzarla en varias instituciones a la vez. En una instalación sin instituciones, esa página
no está y la regeneración se lanza desde el gestor ([Regenerar las miniaturas desde el
gestor](regenerate-thumbnails-from-manager.md)).

1. Abre **Administración** y, en el apartado **Descripciones de Archivo**, **Regenerar miniaturas**.

    ![La página Regenerar miniaturas, con lo que hace la acción, la elección de qué miniaturas se generan y el botón Regenerar ahora.](../assets/screenshots/es/regenerar-miniaturas/pagina.png){ width="638" }

2. En **Qué miniaturas se generan**, deja **Solo las que faltan** o elige **También las que ya existen**.
3. Pulsa **Regenerar ahora** y, en **Se iniciará el proceso**, pulsa **Iniciar el proceso**.

La página muestra el avance y, al terminar, el resultado, por ejemplo «Miniaturas generadas: 2. No se han podido
generar: 0. Ya existían: 15.». Con **También las que ya existen**, dice además cuántas ha rehecho, cuántas no ha podido
rehacer y cuántas no ha tocado. Debajo están los ficheros sin miniatura nueva ([Ver los ficheros sin miniatura
nueva](thumbnail-regeneration-report.md)). El trabajo queda también en **Tareas de larga duración**, como **Regenerar
miniaturas**.

Mientras está en marcha, la página ofrece **Detener** ([Detener una regeneración y seguirla
después](stop-thumbnail-regeneration.md)).

Si el almacén de digitalizaciones de la instalación es de solo lectura, la página lo avisa y no ofrece el botón.

## Lanzarla en varias instituciones

La regeneración se ejecuta en la institución en la que estás, también la de la página de **Administración**. Si tienes
el rol de administrador en varias, puedes lanzarla en todas a la vez desde esa página. Añade `?tenant=*` a su dirección,
comprueba la lista de instituciones que muestra y lánzala como arriba.

La página solo muestra las cifras y los ficheros de la institución en la que estás, aunque la hayas lanzado en todas. Para
ver los de cada una, entra en ella y abre la misma página.

**Detener** detiene solo la regeneración de la institución en la que estás; las de las demás siguen.
