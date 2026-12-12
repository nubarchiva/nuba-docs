---
audience: administrator
type: task
tags:
  - Administrar
---

# Crear un usuario

Das de alta a una persona con su usuario y los archivos y roles con que accede. Al crearla se abre su ficha, con una
contraseña temporal que ves una sola vez para comunicársela.

1. En **Administración**, apartado **Usuarios y auditoría**, pulsa **Usuarios**.
2. Debajo de la tabla, pulsa **Añadir usuario**.
3. Rellena el formulario y pulsa **Crear usuario**.

## Qué pide el formulario

- **Usuario** es el nombre con el que accederá. Solo puede contener letras sin tilde y números. Después no se puede
  cambiar.
- **Nombre** es el que aparece en la lista de usuarios y en su ficha. Admite hasta 100 caracteres, también al
  cambiarlo en la ficha o en **Mi perfil**.
- En **Archivos** eliges uno o varios. Si el desplegable tiene muchos, escribe una parte del nombre para encontrarlo.
- En **Con los roles** marcas los que tendrá en cada archivo que elijas. Con algún archivo elegido, marca al menos
  uno, o sale el aviso «Marca al menos un rol.». Sin ningún archivo, los roles no se ciñen a ninguno, y si no marcas
  ninguno, el usuario se crea sin roles.

Si algo falta o no es válido, el aviso aparece junto a su campo. Si el usuario ya existe, el aviso dice, por ejemplo,
«Ya hay un usuario «mgarcia». Elige otro nombre de usuario.».

## La contraseña temporal

No escribes la contraseña: la aplicación genera una temporal y la enseña en la ficha del usuario una sola vez. Pulsa
**Copiar** y comunícasela. Al entrar con ella, tendrá que sustituirla por una suya. Si la pierdes antes de
comunicarla, genera otra con **Asignar contraseña temporal**
([Pedir a un usuario una contraseña nueva](assign-temporary-password.md)).

## Después de crearlo

La ficha del usuario reúne lo que puedes cambiar más tarde:

- **Cambiar nombre**, que se guarda en cuanto lo confirmas, **Asignar contraseña temporal** y **Exigir cambio de
  contraseña** ([Pedir a un usuario una contraseña nueva](assign-temporary-password.md)).
- **Desactivar usuario** le impide entrar, pero conserva sus archivos y roles. **Activar usuario** se lo devuelve.
- En **Archivos y roles** le das o le quitas archivos y roles, con un rol distinto en cada archivo si hace falta
  ([Dar acceso a un usuario a varios archivos](give-user-access.md)).
- **Eliminar usuario** borra el usuario, que deja de acceder a sus archivos, después de pedirte confirmación. No se
  puede deshacer. Si solo quieres impedir que entre, desactívalo.
