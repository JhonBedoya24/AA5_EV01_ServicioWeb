from flask import Flask, request, jsonify
from usuarios import usuarios

# Crear la aplicación Flask
app = Flask(__name__)


# Ruta principal
@app.route("/", methods=["GET"])
def inicio():
    return jsonify({
        "mensaje": "Servicio web funcionando correctamente"
    })

# Registrar un nuevo usuario
@app.route("/registro", methods=["POST"])
def registro():
    datos = request.get_json()

    usuario = datos.get("usuario")
    password = datos.get("password")

    for usuario_registrado in usuarios:
        if usuario_registrado["usuario"] == usuario:
            return jsonify({
                "error": "El usuario ya está registrado"
            }), 409
    if not usuario or not password:
        return jsonify({
            "error": "El usuario y la contraseña son obligatorios"
        }), 400

    usuarios.append({
        "usuario": usuario,
        "password": password
    })

    return jsonify({
        "mensaje": "Usuario registrado correctamente"
    }), 201
# Iniciar sesión
@app.route("/login", methods=["POST"])
def login():
    datos = request.get_json()

    usuario = datos.get("usuario")
    password = datos.get("password")

    for usuario_registrado in usuarios:
        if (usuario_registrado["usuario"] == usuario and
                usuario_registrado["password"] == password):

            return jsonify({
                "mensaje": "Autenticación satisfactoria"
            }), 200

    return jsonify({
        "error": "Usuario o contraseña incorrectos"
    }), 401
# Iniciar el servidor
if __name__ == "__main__":
    app.run(debug=True)