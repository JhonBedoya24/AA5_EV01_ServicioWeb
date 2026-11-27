# Diagrama de clases

```mermaid
classDiagram
    class Usuario {
        +nombre_usuario
        +password_hash
    }

    class UsuarioRepository {
        +conectar()
        +crear_tabla()
        +buscar_por_nombre(nombre_usuario)
        +guardar(nombre_usuario, password_hash)
    }

    class AuthService {
        +registrar(nombre_usuario, password)
        +iniciar_sesion(nombre_usuario, password)
    }

    UsuarioRepository --> Usuario : consulta y almacena
    AuthService --> UsuarioRepository : utiliza