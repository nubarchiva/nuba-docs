---
audience: administrator
type: task
tags:
  - Administrar
---

# Desbloquear una cuenta

Por defecto, una cuenta se bloquea tras 5 intentos de entrar con una contraseña incorrecta en una hora, y se desbloquea sola
una hora después. Cada instalación puede cambiar esos límites o no bloquear nunca las cuentas. Para desbloquear una antes de
tiempo, pulsa **Desbloquear cuenta** en la [ficha del usuario](find-user.md). Si además está desactivado, no podrá entrar
hasta que [lo actives](deactivate-user.md).

Si el usuario ha olvidado su contraseña, no basta con desbloquear la cuenta. Al [asignarle una
temporal](assign-temporary-password.md#asignar-una-contrasena-temporal) se hacen las dos cosas a la vez.

## Desde dónde puede entrar mientras está bloqueada

El usuario puede seguir entrando desde los navegadores en los que ya había entrado con su cuenta, para que nadie lo deje sin
acceso probando contraseñas desde otro sitio. La cuenta sigue bloqueada para los demás navegadores hasta la hora que indica
el aviso que verá al entrar.

Los intentos fallidos desde un navegador en el que ya había entrado no bloquean la cuenta. Si llegan al límite, ese navegador
deja de tener esa ventaja durante el tiempo que dura un bloqueo. Al cambiar la contraseña la pierden todos, salvo el que se
ha usado para cambiarla, hasta que el usuario vuelva a entrar desde ellos.
