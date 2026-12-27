---
audience: administrator
type: task
tags:
  - Administrar
---

# Desbloquear una cuenta

Una cuenta se bloquea tras 5 intentos de entrar con una contraseña incorrecta en una hora, y se desbloquea sola una hora después.
Para desbloquearla antes, pulsa **Desbloquear cuenta** en la ficha del usuario. En la [lista de usuarios](find-user.md), las
cuentas bloqueadas se ven al elegir **Bloqueados** en **Estado**. Si el usuario está además desactivado, no podrá entrar hasta que
[lo actives](deactivate-user.md).

El número de intentos y la duración del bloqueo se pueden configurar. También se puede configurar que las cuentas no se
bloqueen, y entonces ni el botón ni **Bloqueados** aparecen.

Si el usuario ha olvidado su contraseña, no basta con desbloquear la cuenta. Al [asignarle una
temporal](assign-temporary-password.md#asignar-una-contrasena-temporal) se hacen las dos cosas a la vez.

## Desde dónde puede entrar mientras está bloqueada

El usuario puede seguir entrando desde los navegadores en los que ya había entrado con su cuenta. Así, quien prueba
contraseñas desde otro sitio no lo deja sin acceso. Al entrar verá un aviso con la hora a la que termina el bloqueo, que dura
hasta entonces aunque él haya entrado. Si tiene permiso para desbloquear cuentas, en el aviso está también **Desbloquear mi
cuenta**.

Desde cualquier otro navegador no podrá entrar aunque escriba bien su contraseña.

Los intentos fallidos desde un navegador en el que ya había entrado no bloquean la cuenta. Sin embargo, tras el mismo número de
intentos, ese navegador pasa a ser como cualquier otro durante el tiempo que dura un bloqueo. Y cuando el usuario cambia su
contraseña, solo se tiene en cuenta el navegador desde el que la ha cambiado.
