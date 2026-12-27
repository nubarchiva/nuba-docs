---
audience: administrator
type: task
tags:
  - Administrar
---

# Pedir a un usuario una contraseña nueva

Puedes hacer que un usuario sustituya su contraseña por una nueva la próxima vez que entre. Si la ha olvidado o no ha
entrado nunca, asígnale una temporal. Si la recuerda, exígele el cambio y conservará la actual hasta entonces.

## Asignar una contraseña temporal

La aplicación genera la contraseña y te la enseña una sola vez, para que se la comuniques.

1. En **Administración**, apartado **Usuarios y auditoría**, pulsa **Usuarios** y, en la lista, el usuario.
2. En su ficha, pulsa **Asignar contraseña temporal** y, en la ventana que se abre, **Generar contraseña temporal**. Si
   no ves la primera, está en **Más acciones** (⋮).
3. Pulsa **Copiar** y comunícasela al usuario.

La contraseña no se vuelve a mostrar. Si la pierdes antes de comunicarla, genera otra: la anterior deja de valer.

Si la cuenta estaba bloqueada, asignar la temporal también la desbloquea
([Desbloquear una cuenta](unlock-account.md)).

## Exigir un cambio de contraseña

Tú no ves ni escribes ninguna contraseña.

1. Abre la ficha del usuario desde la lista de usuarios.
2. Pulsa **Exigir cambio de contraseña**, que en una pantalla estrecha está en **Más acciones** (⋮), y confírmalo en la
   ventana con el mismo botón.

La acción queda desactivada hasta que el usuario cambie su contraseña. Si la ha olvidado, exigir el cambio no le
sirve, porque necesita su contraseña para entrar.

## Qué ve el usuario al entrar

Si está dentro cuando asignas la temporal o exiges el cambio, sigue en su sesión. El cambio se le pide la próxima vez
que entre.

Después de escribir su usuario y su contraseña, la aplicación le lleva a **Cambia tu contraseña**. Un aviso dice por
qué:

- Con una temporal, «Has accedido con una contraseña temporal. Para continuar, sustitúyela por una nueva.».
- Si se lo has exigido, «Quien administra los usuarios te pide que cambies tu contraseña. Para continuar, sustitúyela
  por una nueva.».

No le pide la contraseña que acaba de escribir: solo la nueva. Cumple la misma regla que cualquier otra
([Cambiar mi contraseña](../../archivist/profile/change-my-password.md#que-contrasena-vale)) y tiene que ser distinta de
la que ha escrito al entrar. Si la repite, el aviso dice «La contraseña nueva es igual a la temporal. Elige una
distinta.» o «La contraseña nueva es igual a la actual. Elige una distinta.».

Al pulsar **Cambiar contraseña y continuar**, sigue a la página a la que iba. Hasta entonces no puede ir a ninguna
otra; sí puede pulsar **Cerrar sesión**.

## Cómo saber si ya la ha cambiado

En la ficha del usuario, junto a sus datos, **Contraseña** dice si el cambio está pendiente:

- «Temporal. Deberá sustituirla al acceder.», si tiene una temporal.
- «Vigente. Deberá sustituirla al acceder.», si le has exigido el cambio.
- «Vigente», cuando ya la ha cambiado.
