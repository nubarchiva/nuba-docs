---
audience: administrator
type: task
tags:
  - Administrar
---

# Desbloquear una cuenta

Por defecto, una cuenta se bloquea tras 5 intentos de entrar con una contraseña incorrecta en una hora, y se desbloquea sola
una hora después. Cada instalación puede configurar otros límites o no bloquear nunca las cuentas, y entonces nada de esta
página aparece en la aplicación. Para desbloquear una antes de tiempo, pulsa **Desbloquear cuenta** en la [ficha del
usuario](find-user.md). Si además está desactivado, no podrá entrar hasta que [lo actives](deactivate-user.md).

Si el usuario ha olvidado su contraseña, no basta con desbloquear la cuenta. Al [asignarle una
temporal](assign-temporary-password.md#asignar-una-contrasena-temporal) se hacen las dos cosas a la vez.

## Desde dónde se puede entrar con la cuenta bloqueada

El usuario puede seguir entrando desde los navegadores en los que ya había entrado con su cuenta, para que nadie lo deje sin
acceso probando contraseñas desde otro sitio. Al entrar verá un aviso con la hora a la que termina el bloqueo, que hasta
entonces se mantiene para los demás navegadores.

Los intentos fallidos desde uno de esos navegadores no bloquean la cuenta, pero si llegan al límite, ese navegador pasa a
tratarse como uno desconocido durante el tiempo que dura un bloqueo. Cuando el usuario cambia su contraseña, solo sigue
siendo conocido el navegador con el que la ha cambiado. Los demás vuelven a serlo cuando entra desde ellos.
