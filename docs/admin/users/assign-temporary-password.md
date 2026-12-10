---
audience: administrator
type: task
tags:
  - Administrar
---

# Asignar una contraseña temporal

La aplicación genera una contraseña temporal para un usuario y te la enseña una sola vez, para que se la comuniques.
Cuando entre con ella, tendrá que sustituirla por una suya antes de seguir. Sirve para quien ha olvidado su
contraseña o no ha entrado nunca.

1. En **Administración**, apartado **General**, pulsa **Usuarios** y, en la lista, el usuario.
2. En su ficha, pulsa **Asignar contraseña temporal** y, en la ventana que se abre, **Generar contraseña temporal**.
3. Pulsa **Copiar** y comunícasela al usuario.

La contraseña no se vuelve a mostrar. Si la pierdes antes de comunicarla, genera otra: la anterior deja de valer.

Si la cuenta estaba bloqueada, asignar la temporal también la desbloquea
([Desbloquear una cuenta](unlock-account.md)).

## Qué ve el usuario al entrar

Después de escribir su usuario y la contraseña temporal, la aplicación le lleva a **Cambia tu contraseña**, con el
aviso «Has accedido con una contraseña temporal. Para continuar, sustitúyela por una nueva.». No pide la temporal,
que acaba de escribir: solo la nueva, que cumple la misma regla que cualquier otra
([Cambiar mi contraseña](../../archivist/profile/change-my-password.md#que-contrasena-vale)) y tiene que ser distinta de la temporal.

Al pulsar **Cambiar contraseña y continuar**, sigue a la página a la que iba. Hasta entonces no puede ir a ninguna
otra; sí puede pulsar **Cerrar sesión**.

## Cómo saber si ya la ha cambiado

En la ficha del usuario, junto a sus datos, **Contraseña** dice «Temporal. Deberá sustituirla al acceder.» mientras
no la cambie, y «Vigente» después.

Si el usuario está dentro cuando le asignas la temporal, sigue en su sesión. El cambio se le pide la próxima vez que
entre.
