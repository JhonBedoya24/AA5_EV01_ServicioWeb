# Requerimientos del sistema

## 1. Descripción del sistema

El proyecto consiste en un servicio web desarrollado en Python
utilizando el framework Flask.

El sistema permite registrar usuarios y realizar la autenticación
mediante usuario y contraseña. La información de los usuarios se
almacena en una base de datos SQLite.

La aplicación utiliza solicitudes y respuestas en formato JSON.

## 2. Requerimientos funcionales

| Código | Requerimiento |
|---|---|
| RF-01 | El sistema debe permitir verificar que el servicio web se encuentra funcionando. |
| RF-02 | El sistema debe permitir registrar nuevos usuarios. |
| RF-03 | El sistema debe validar que el usuario y la contraseña sean obligatorios. |
| RF-04 | El sistema debe impedir el registro de usuarios duplicados. |
| RF-05 | El sistema debe almacenar las contraseñas utilizando un mecanismo de hash. |
| RF-06 | El sistema debe permitir iniciar sesión con credenciales válidas. |
| RF-07 | El sistema debe rechazar el inicio de sesión cuando las credenciales sean incorrectas. |
| RF-08 | El sistema debe almacenar los usuarios registrados en una base de datos SQLite. |

## 3. Requerimientos no funcionales

| Código | Requerimiento |
|---|---|
| RNF-01 | El sistema debe desarrollarse utilizando Python y Flask. |
| RNF-02 | La aplicación debe organizarse en módulos con responsabilidades definidas. |
| RNF-03 | La comunicación con el servicio web debe utilizar formato JSON. |
| RNF-04 | Las contraseñas no deben almacenarse en texto plano. |
| RNF-05 | El código debe ser comprensible y facilitar su mantenimiento. |
| RNF-06 | El sistema debe contar con pruebas unitarias para verificar sus funcionalidades. |

## 4. Historias de usuario

### HU-01: Verificar el servicio

Como usuario del servicio web,
quiero consultar la ruta principal,
para comprobar que la aplicación está funcionando.

### HU-02: Registrar un usuario

Como nuevo usuario,
quiero registrarme utilizando un nombre de usuario y una contraseña,
para crear una cuenta en el sistema.

### HU-03: Evitar usuarios duplicados

Como usuario del sistema,
quiero que se valide si mi nombre de usuario ya existe,
para evitar registros duplicados.

### HU-04: Iniciar sesión

Como usuario registrado,
quiero iniciar sesión con mis credenciales,
para verificar mi identidad.

### HU-05: Rechazar credenciales incorrectas

Como usuario del sistema,
quiero que se rechacen las credenciales incorrectas,
para evitar accesos no autorizados.

## 5. Tecnologías utilizadas

- Lenguaje de programación: Python.
- Framework: Flask.
- Base de datos: SQLite.
- Entorno de desarrollo: PyCharm.
- Pruebas unitarias: pytest.
- Control de versiones: Git y GitHub.