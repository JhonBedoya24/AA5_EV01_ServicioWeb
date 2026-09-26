# Servicio Web de Registro e Inicio de Sesión

## Descripción

Este proyecto corresponde a un servicio web desarrollado en Python utilizando Flask. Permite registrar usuarios y realizar el proceso de inicio de sesión mediante usuario y contraseña.

## Tecnologías utilizadas

- Python
- Flask
- PyCharm
- Git

## Servicios disponibles

### Registro

Método: `POST`

Ruta:

`/registro`

Ejemplo:

```json
{
    "usuario": "jhon",
    "password": "123456"
}

## Pruebas realizadas

- Registro de usuario correctamente.
- Validación de campos obligatorios.
- Validación de usuarios duplicados.
- Inicio de sesión con credenciales correctas.
- Rechazo de credenciales incorrectas.