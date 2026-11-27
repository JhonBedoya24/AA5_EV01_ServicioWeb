from werkzeug.security import generate_password_hash, check_password_hash
from repositories.usuario_repository import UsuarioRepository


class AuthService:

    def __init__(self):
        self.repositorio = UsuarioRepository()

    def registrar(self, nombre_usuario, password):
        usuario_existente = self.repositorio.buscar_por_nombre(
            nombre_usuario
        )

        if usuario_existente:
            return False, "El usuario ya está registrado"

        password_hash = generate_password_hash(password)

        self.repositorio.guardar(
            nombre_usuario,
            password_hash
        )

        return True, "Usuario registrado correctamente"

    def iniciar_sesion(self, nombre_usuario, password):
        usuario = self.repositorio.buscar_por_nombre(
            nombre_usuario
        )

        if usuario and check_password_hash(usuario[2], password):
            return True, "Autenticación satisfactoria"

        return False, "Usuario o contraseña incorrectos"
