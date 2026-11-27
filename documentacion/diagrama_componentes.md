# Diagrama de componentes

```mermaid
flowchart LR
    Cliente[Cliente HTTP] --> API[API Flask]
    API --> Rutas[Rutas de autenticación]
    Rutas --> Servicio[Servicio de autenticación]
    Servicio --> Repo[Repositorio de usuarios]
    Repo --> DB[(Base de datos SQLite)]
    Servicio --> Seguridad[Werkzeug: hash de contraseñas]