# Diagrama de paquetes

```mermaid
flowchart TD
    A[app.py] --> B[routes]
    B --> C[services]
    C --> D[repositories]
    D --> E[(SQLite)]
    C --> F[models]
    G[tests] --> A