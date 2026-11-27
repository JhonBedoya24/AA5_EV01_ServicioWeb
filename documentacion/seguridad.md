# Seguridad y buenas prácticas

## Mecanismos de seguridad implementados

### Protección de contraseñas
Las contraseñas se almacenan utilizando hash mediante las funciones `generate_password_hash` y `check_password_hash` de Werkzeug. Esto evita guardar las contraseñas en texto plano.

### Consultas parametrizadas
El repositorio utiliza consultas SQL parametrizadas para consultar y guardar usuarios, reduciendo el riesgo de inyección SQL.

### Validación de datos
La API verifica que el usuario y la contraseña sean enviados antes de procesar el registro o el inicio de sesión.

### Control de usuarios duplicados
El sistema verifica si el nombre de usuario ya existe antes de registrar una nueva cuenta.

### Respuestas de autenticación
La aplicación rechaza las credenciales incorrectas y devuelve un código HTTP 401.

## Buenas prácticas de programación

- Separación del código en módulos.
- Uso de nombres descriptivos para clases y funciones.
- Manejo de respuestas en formato JSON.
- Reutilización de servicios y repositorios.
- Pruebas unitarias para verificar el funcionamiento.
- Uso de control de versiones para registrar cambios.