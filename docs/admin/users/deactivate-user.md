---
audience: administrator
type: task
tags:
  - Administrar
---

# Desactivar o eliminar un usuario

Un usuario desactivado deja de poder entrar, pero conserva sus archivos y sus roles. Si lo vuelves a activar, entra con
los mismos permisos que tenía. Un usuario eliminado se borra de la aplicación, y eso no se puede deshacer. Para quien
deja de trabajar con la aplicación, aunque sea por un tiempo, basta con desactivarlo.

## Desactivarlo

1. En **Administración**, apartado **Usuarios y auditoría**, pulsa **Usuarios** y, en la lista, el usuario
   ([Encontrar un usuario](find-user.md)).
2. En su ficha, abre el menú **Más acciones**, a la derecha de su nombre, y pulsa **Desactivar usuario**.

No se pide confirmación, porque se deshace en el mismo sitio. El aviso empieza por su nombre y sigue con «ya no
puede acceder. Conserva sus archivos y roles.».

Junto a su nombre aparece la marca **Inactivo**, en la ficha y en la lista de usuarios. **Estado** dice «Inactivo», o
«Bloqueado» si además la cuenta está bloqueada. En el menú, la opción pasa a ser **Activar usuario**. De entrada, la lista muestra
solo los usuarios activos: para verlo, elige **Inactivos** o **Todos** en **Estado**.

La pantalla de entrada no dice que el usuario está desactivado. Da el mismo aviso que una contraseña incorrecta: «El
usuario o la contraseña no son correctos. Revísalos e inténtalo de nuevo.». Lo da aunque escriba bien su contraseña.

## Activarlo de nuevo

1. En la lista de usuarios, elige **Inactivos** en **Estado** y pulsa el usuario.
2. En su ficha, abre el menú **Más acciones** y pulsa **Activar usuario**.

El aviso empieza por su nombre y sigue con «puede acceder de nuevo.». La marca **Inactivo** desaparece.

Si además la cuenta está bloqueada, activarla no basta: desbloquéala también
([Desbloquear una cuenta](unlock-account.md)).

## Eliminarlo

1. Abre su ficha desde la lista de usuarios. Si está desactivado, elige antes **Inactivos** o **Todos** en
   **Estado**.
2. Al final de su ficha, pulsa **Eliminar usuario** y confírmalo en la ventana con el mismo botón.

La ventana dice, con su nombre y su usuario, que se borrará el usuario y dejará de acceder a sus archivos. Termina con
«Esta acción no se puede deshacer. Si solo quieres impedir que acceda, desactívalo.». **Cancelar** la cierra sin
cambiar nada.

Al confirmar, vuelves a la lista de usuarios, en la que ya no aparece.

**Eliminar usuario** solo aparece si tu rol tiene permiso para borrar usuarios. Sin él, puedes desactivarlo si tienes
permiso para modificar usuarios.

## Si otra persona lo ha eliminado

Si otro administrador elimina al usuario mientras tienes su ficha abierta, lo que intentes no cambia nada. Un aviso
dice «El usuario», con su usuario, y sigue con «ya no existe. Vuelve a la lista para ver los usuarios actuales.». La
ficha pasa a decir «Este usuario ya no existe. Vuelve a la lista para ver los usuarios actuales.» y se queda
sin datos ni botones. Para volver a la lista, pulsa **Usuarios**, encima del título.
