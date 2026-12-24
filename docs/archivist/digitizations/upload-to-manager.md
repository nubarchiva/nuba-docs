---
audience: archivist
type: task
tags:
  - Trabajar en el archivo
---

# Subir digitalizaciones al gestor

En el gestor de digitalizaciones subes de una vez muchos ficheros o carpetas enteras. Después los asocias a sus
descripciones con **Seleccionar del archivo**, en el formulario de cada una
([Añadir digitalizaciones a una descripción](add-to-description.md#elegir-ficheros-que-ya-estan-subidos)).

De serie, el gestor solo lo tiene el rol **Administrador**. Si no lo ves en **Administración**, pide a quien administra
nubarchiva que suba los ficheros o que te dé acceso.

1. En **Administración**, apartado **Imágenes y digitalizaciones**, pulsa **Gestión de digitalizaciones**.
2. Entra en la carpeta donde quieres los ficheros. **Nueva carpeta** crea una dentro de la que tienes abierta.
3. Pulsa **Subir**. Se abre la ventana **Subir ficheros**.
4. Arrastra a la ventana los ficheros o las carpetas de tu equipo. También puedes pulsar **Subir ficheros** o **Subir
   carpeta** y elegirlos.

![La ventana «Subir ficheros», con la zona para arrastrar los ficheros o las carpetas y los botones «Subir ficheros» y «Subir carpeta».](../../assets/screenshots/es/archivist/digitizations/upload-window.png){ width="739" }

La subida empieza en cuanto eliges los ficheros, y la ventana dice por cuál va. Al terminar, un aviso dice cuántas
digitalizaciones se han subido y aparecen en la carpeta con su miniatura. La de un PDF o un vídeo puede tardar: mientras
tanto, la fila dice «Generando miniatura…».

Para cancelar una subida en marcha, pulsa **Cancelar la subida**, debajo del progreso. Los ficheros que ya habían
llegado enteros se quedan; el que iba a medias y los que faltaban no se guardan. La ventana dice cuántos se han subido
y puedes volver a subir en ella.

Si cierras la ventana durante la subida, nubarchiva te pregunta antes. **Mantener la subida** la deja seguir;
**Cancelar la subida** la detiene y cierra la ventana.

## Si ya hay un fichero con ese nombre

Si en la carpeta ya hay un fichero con el mismo nombre, la ventana **Conflicto de nombre** pregunta qué hacer:

- **Sobrescribir** pone el fichero nuevo en lugar del que había.
- **Cambiar el nombre** sube el nuevo con un número detrás del nombre, como «acta (2).pdf».
- **Omitir** no sube ese fichero y sigue con los demás.
- **Cancelar** detiene la subida.

Si subes muchos, marca **Aplicar la misma decisión al resto** para no contestar en cada uno.

## Si un fichero no se puede subir

Si un fichero pasa del tamaño máximo, su formato no está admitido o su nombre no vale, un aviso dice cuál y por qué, y
los demás se suben. Si el almacén se queda sin espacio, el aviso lo dice y te pide que liberes espacio.

## Borrar un fichero que usa una descripción

En el gestor, **Eliminar** en el menú **Más acciones** (⋮) de la fila borra el fichero. Si alguna descripción lo
tiene entre sus digitalizaciones, sale después la ventana **Recurso vinculado**, una por fichero, con su número entre
los que borras, como «1 de 3». **Continuar** lo borra igualmente, y la descripción sigue apuntando a un fichero que ya
no está. **Omitir** lo deja donde estaba y sigue con el siguiente, y **Cancelar** deja de borrar.

Si el fichero se subió desde un formulario que no se guardó o que sigue abierto, y ninguna descripción lo usa, la ventana
se titula **Fichero sin descripción** y lo explica. Puedes borrarlo con **Continuar**. Si el formulario sigue abierto, su
descripción apuntará a un fichero que ya no está.

Cambiar el nombre de un fichero o moverlo a otra carpeta no lo separa de sus descripciones.
