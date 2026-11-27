# Arquitectura del sistema

El sistema utiliza una arquitectura por capas para separar las responsabilidades y facilitar el mantenimiento.

## Capas

### 1. Capa de presentación
Archivo: `routes/auth_routes.py`

Recibe las solicitudes HTTP, valida los datos de entrada y devuelve respuestas JSON.

### 2. Capa de lógica de negocio
Archivo: `services/auth_service.py`

Gestiona el registro de usuarios, verifica si existen usuarios duplicados y valida las credenciales de inicio de sesión.

### 3. Capa de acceso a datos
Archivo: `repositories/usuario_repository.py`

Realiza las operaciones de consulta y almacenamiento de usuarios en la base de datos SQLite.

### 4. Capa de modelo
Archivo: `models/usuario.py`

Representa la entidad Usuario y sus atributos.

### 5. Capa de persistencia
Base de datos: `usuarios.db`

Almacena los usuarios registrados y sus contraseñas protegidas mediante hash.

## Flujo de autenticación

El cliente envía una solicitud a la API Flask. La ruta correspondiente llama al servicio de autenticación, que utiliza el repositorio para consultar o guardar información en SQLite. Finalmente, la aplicación devuelve una respuesta JSON al cliente.