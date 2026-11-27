# Metodología y tecnologías utilizadas

## Metodología de desarrollo

Para el desarrollo del proyecto se utilizó una metodología incremental, construyendo y verificando las funcionalidades por etapas.

### Etapas realizadas

1. Identificación de requerimientos e historias de usuario.
2. Diseño de la arquitectura y los diagramas del sistema.
3. Desarrollo del modelo de usuario.
4. Implementación del repositorio de datos.
5. Desarrollo del servicio de autenticación.
6. Implementación de las rutas de registro e inicio de sesión.
7. Ejecución de pruebas unitarias.
8. Documentación del sistema.

## Entorno de desarrollo

- Lenguaje: Python.
- Framework web: Flask.
- Base de datos: SQLite.
- Entorno de desarrollo integrado: PyCharm.
- Biblioteca de seguridad: Werkzeug.
- Herramienta de pruebas: pytest.
- Sistema operativo: Windows.

## Módulos y bibliotecas

| Tecnología | Uso |
|---|---|
| Flask | Desarrollo de la API web |
| SQLite | Almacenamiento de usuarios |
| Werkzeug | Hash y validación de contraseñas |
| pytest | Ejecución de pruebas unitarias |
| uuid | Generación de nombres únicos para usuarios de prueba |

## Componentes reutilizables

- `AuthService`: centraliza la lógica de registro y autenticación.
- `UsuarioRepository`: centraliza las operaciones de acceso a datos.
- `auth_bp`: agrupa las rutas de autenticación.
- `Usuario`: representa el modelo de usuario.