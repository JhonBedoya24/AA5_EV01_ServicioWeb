# Mapa de navegación

```mermaid
flowchart TD
    A[Inicio del servicio] --> B[Verificar API]
    A --> C[Registro de usuario]
    A --> D[Inicio de sesión]
    C --> E[Validar datos]
    E --> F[Guardar usuario en SQLite]
    D --> G[Validar credenciales]
    G --> H{¿Credenciales correctas?}
    H -->|Sí| I[Autenticación satisfactoria]
    H -->|No| J[Error de autenticación]