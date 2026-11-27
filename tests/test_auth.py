import uuid
from app import app


def test_inicio():
    cliente = app.test_client()

    respuesta = cliente.get("/")

    assert respuesta.status_code == 200
    assert respuesta.json["mensaje"] == "Servicio web funcionando correctamente"


def test_registro_usuario():
    cliente = app.test_client()

    usuario_prueba = f"usuario_prueba_{uuid.uuid4().hex}"

    respuesta = cliente.post(
        "/registro",
        json={
            "usuario": usuario_prueba,
            "password": "Clave123"
        }
    )

    assert respuesta.status_code == 201
    assert respuesta.json["mensaje"] == "Usuario registrado correctamente"


def test_login_password_incorrecta():
    cliente = app.test_client()

    usuario_prueba = f"usuario_login_{uuid.uuid4().hex}"

    cliente.post(
        "/registro",
        json={
            "usuario": usuario_prueba,
            "password": "Clave123"
        }
    )

    respuesta = cliente.post(
        "/login",
        json={
            "usuario": usuario_prueba,
            "password": "Incorrecta"
        }
    )

    assert respuesta.status_code == 401
    assert respuesta.json["error"] == "Usuario o contraseña incorrectos"


def test_login_correcto():
    cliente = app.test_client()

    usuario_prueba = f"usuario_login_correcto_{uuid.uuid4().hex}"

    cliente.post(
        "/registro",
        json={
            "usuario": usuario_prueba,
            "password": "Clave123"
        }
    )

    respuesta = cliente.post(
        "/login",
        json={
            "usuario": usuario_prueba,
            "password": "Clave123"
        }
    )

    assert respuesta.status_code == 200
    assert respuesta.json["mensaje"] == "Autenticación satisfactoria"