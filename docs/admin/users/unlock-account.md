---
audience: administrator
type: task
tags:
  - Administrar
---

# Desbloquear una cuenta

Una cuenta bloqueada se desbloquea sola al cabo de un tiempo. Si la desbloqueas antes, el usuario puede volver a
entrar en el momento desde cualquier navegador.

La aplicación bloquea una cuenta tras 5 intentos de acceso con una contraseña incorrecta en una hora, y la cuenta
queda bloqueada una hora. Cada instalación se puede configurar para bloquear tras otro número de intentos o durante
otro tiempo, o para no bloquear. Si no bloquea, nada de esta página aparece en la aplicación.

1. En **Administración**, apartado **Usuarios y auditoría**, pulsa **Usuarios**. En **Estado**, elige **Bloqueados** y pulsa el
   usuario.
2. En su ficha, pulsa **Desbloquear cuenta**.

El aviso empieza por «Cuenta desbloqueada.» y dice, con su nombre, que ya puede acceder. Si el usuario está
desactivado, dice que sigue inactivo y te pide que lo actives para que pueda acceder: actívalo con **Activar
usuario**.

## Cómo se ve una cuenta bloqueada

En la lista, la fila lleva junto al nombre la marca **Bloqueado** y hasta cuándo, por ejemplo «Bloqueado hasta
las 17:40». Si acaba dentro de más de un día, dice el día, como «Bloqueado hasta el 06/12». En la ficha, la marca **Bloqueado**, **Estado**
dice «Bloqueado» y un aviso explica por qué y hasta cuándo, por ejemplo: «Ha habido 5 intentos fallidos de acceder
con esta cuenta. Por seguridad, hasta las 17:40 solo podrá entrar desde los navegadores que ya ha usado. Si la
desbloqueas, podrá hacerlo desde cualquiera.».

Pasado ese tiempo, la cuenta ya no sale entre los **Bloqueados** ni lleva la marca.

## Qué ve el usuario

La pantalla de entrada no dice que la cuenta está bloqueada. Da el mismo aviso que cualquier contraseña incorrecta:
«El usuario o la contraseña no son correctos. Revísalos e inténtalo de nuevo.». Así nadie sabe si ha acertado.

El usuario sigue entrando desde un navegador en el que ya entró antes con su cuenta. Por eso, quien prueba
contraseñas desde otro sitio no le deja sin acceso. Los intentos fallidos desde ese navegador no bloquean la cuenta,
pero, tras los mismos intentos, ese navegador deja de valer durante el mismo tiempo que dura un bloqueo. Cuando el
usuario cambia su contraseña, solo vale el navegador desde el que la ha cambiado.

Al entrar así, ve un aviso que se queda hasta cerrarlo y dice hasta cuándo dura el bloqueo, por ejemplo: «Ha habido
varios intentos fallidos de acceder con tu cuenta. Por seguridad, hasta las 10:30 solo podrás entrar desde los
navegadores que ya has usado, como este. Si necesitas hacerlo desde otro navegador antes de esa hora, pide a quien
administra los usuarios que desbloquee tu cuenta.». Sale cada vez que entra, mientras siga bloqueada.

Si el usuario puede desbloquear cuentas en la pantalla de usuarios, el aviso le dice que pulse **Desbloquear mi
cuenta**, que va debajo. Al pulsarlo, el aviso dice «Cuenta desbloqueada. Ya puedes entrar desde cualquier
navegador.».

Mientras la cuenta no está bloqueada, cada vez que el usuario entra bien, la cuenta de intentos vuelve a empezar. Si
ya está bloqueada, entrar desde su navegador no la desbloquea: se desbloquea sola cuando pasa el tiempo, o antes si
la desbloqueas tú.

## Si ha olvidado su contraseña

Asígnale una temporal ([Pedir a un usuario una contraseña nueva](assign-temporary-password.md)). Asignarla también desbloquea
la cuenta.
