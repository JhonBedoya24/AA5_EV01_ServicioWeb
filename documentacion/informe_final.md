# Informe final del proyecto
## Servicio web de registro y autenticación de usuarios

**Aprendiz:** Jhon Bedoya
**Programa:** Análisis y Desarrollo de Software (ADSO)
**Actividad:** GA8-220501096-AA1-EV01
**Proyecto:** Servicio web de registro y autenticación

---

## 1. Introducción

El presente proyecto consiste en el desarrollo de un servicio web utilizando Python y Flask. La aplicación permite registrar usuarios e iniciar sesión mediante nombre de usuario y contraseña.

La información de los usuarios se almacena en una base de datos SQLite. Para proteger las contraseñas, se utiliza un mecanismo de hash proporcionado por Werkzeug.

El proyecto se desarrolló mediante módulos independientes, facilitando la organización, mantenimiento y reutilización del código.

## 2. Requerimientos e historias de usuario

Se documentaron los requerimientos funcionales, no funcionales e historias de usuario del sistema.

Los principales requerimientos implementados son:

- Verificar el funcionamiento del servicio.
- Registrar nuevos usuarios.
- Validar los datos obligatorios.
- Evitar usuarios duplicados.
- Almacenar contraseñas mediante hash.
- Permitir el inicio de sesión.
- Rechazar credenciales incorrectas.
- Almacenar usuarios en SQLite.

La documentación completa se encuentra en:

`documentacion/requerimientos.md`

## 3. Entorno de desarrollo

| Elemento | Tecnología |
|---|---|
| Lenguaje | Python |
| Framework | Flask |
| Base de datos | SQLite |
| IDE | PyCharm |
| Seguridad | Werkzeug |
| Pruebas | pytest |
| Control de versiones | Git |
| Repositorio remoto | GitHub |

Las dependencias del proyecto se encuentran registradas en el archivo `requirements.txt`.

## 4. Arquitectura y organización del sistema

El sistema utiliza una arquitectura por capas que separa las responsabilidades de presentación, lógica de negocio, acceso a datos y modelo.

### Módulos principales

- `app.py`: inicia la aplicación Flask.
- `routes/auth_routes.py`: contiene las rutas de registro e inicio de sesión.
- `services/auth_service.py`: implementa la lógica de autenticación.
- `repositories/usuario_repository.py`: gestiona las operaciones con SQLite.
- `models/usuario.py`: representa el modelo de usuario.
- `tests/test_auth.py`: contiene las pruebas unitarias.

### Diagramas

Se elaboraron los siguientes diagramas:

- Diagrama de clases.
- Diagrama de paquetes.
- Diagrama de componentes.
- Diagrama de arquitectura por capas.
- Mapa de navegación.

Los diagramas se encuentran en la carpeta `documentacion`.

## 5. Seguridad y buenas prácticas

El sistema implementa los siguientes mecanismos:

- Hash de contraseñas mediante Werkzeug.
- Consultas SQL parametrizadas.
- Validación de campos obligatorios.
- Validación de usuarios duplicados.
- Rechazo de credenciales incorrectas.
- Separación de responsabilidades mediante módulos.
- Uso de respuestas JSON y códigos HTTP.
- Pruebas unitarias para verificar funcionalidades.

La documentación de seguridad se encuentra en `documentacion/seguridad.md`.

## 6. Base de datos y configuración del servidor

La aplicación utiliza SQLite para almacenar los usuarios registrados.

La base de datos se crea automáticamente mediante el repositorio cuando se inicializa la aplicación.

El servicio web se ejecuta localmente utilizando Flask en la dirección:

`http://127.0.0.1:5000`

La ruta principal permite verificar que el servicio se encuentra funcionando.

## 7. Rutas del servicio web

| Método | Ruta | Funcionalidad |
|---|---|---|
| GET | `/` | Verificar funcionamiento del servicio |
| POST | `/registro` | Registrar un usuario |
| POST | `/login` | Autenticar un usuario |

Las rutas de registro e inicio de sesión reciben y devuelven información en formato JSON.

## 8. Pruebas unitarias

Se utilizó pytest para verificar el funcionamiento de la aplicación.

Las pruebas realizadas verifican:

- Funcionamiento de la ruta principal.
- Registro de usuarios.
- Rechazo de contraseñas incorrectas.
- Inicio de sesión con credenciales válidas.

Resultado de ejecución:

**4 pruebas aprobadas.**

## 9. Control de versiones

Se utilizó Git para realizar el control de versiones del proyecto.

El código fuente y la documentación fueron publicados en GitHub.

Repositorio:

https://github.com/JhonBedoya24/AA5_EV01_ServicioWeb

## 10. Evidencias

Se anexan las siguientes evidencias del desarrollo:

- Servicio web funcionando.
- Ejecución de pruebas unitarias.
- Repositorio publicado en GitHub.
- Estructura de carpetas y módulos del proyecto.

Las capturas se encuentran organizadas en la carpeta `evidencias`.

## 11. Conclusión

Se desarrolló un servicio web funcional para el registro y autenticación de usuarios, utilizando Flask, SQLite y Werkzeug.

El proyecto cuenta con una estructura modular, documentación técnica, diagramas, mecanismos básicos de seguridad, pruebas unitarias y control de versiones mediante Git y GitHub.

El desarrollo permitió integrar los diferentes módulos de software y verificar su funcionamiento mediante pruebas.