import sqlite3

class UsuarioRepository:

    def __init__(self, database="usuarios.db"):
        self.database = database
        self.crear_tabla()

    def conectar(self):
        return sqlite3.connect(self.database)

    def crear_tabla(self):
        conexion = self.conectar()

        conexion.execute("""
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre_usuario TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL
            )
        """)

        conexion.commit()
        conexion.close()

    def buscar_por_nombre(self, nombre_usuario):
        conexion = self.conectar()

        cursor = conexion.execute(
            "SELECT * FROM usuarios WHERE nombre_usuario = ?",
            (nombre_usuario,)
        )

        usuario = cursor.fetchone()
        conexion.close()

        return usuario

    def guardar(self, nombre_usuario, password_hash):
        conexion = self.conectar()

        conexion.execute(
            "INSERT INTO usuarios (nombre_usuario, password_hash) VALUES (?, ?)",
            (nombre_usuario, password_hash)
        )

        conexion.commit()
        conexion.close()
