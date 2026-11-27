from flask import Blueprint, request, jsonify
from services.auth_service import AuthService

auth_bp = Blueprint("auth", __name__)

auth_service = AuthService()


@auth_bp.route("/registro", methods=["POST"])
def registro():
    datos = request.get_json(silent=True) or {}

    usuario = datos.get("usuario")
    password = datos.get("password")

    if not usuario or not password:
        return jsonify({
            "error": "El usuario y la contraseña son obligatorios"
        }), 400

    resultado, mensaje = auth_service.registrar(
        usuario,
        password
    )

    if not resultado:
        return jsonify({"error": mensaje}), 409

    return jsonify({"mensaje": mensaje}), 201


@auth_bp.route("/login", methods=["POST"])
def login():
    datos = request.get_json(silent=True) or {}

    usuario = datos.get("usuario")
    password = datos.get("password")

    if not usuario or not password:
        return jsonify({
            "error": "El usuario y la contraseña son obligatorios"
        }), 400

    resultado, mensaje = auth_service.iniciar_sesion(
        usuario,
        password
    )

    if not resultado:
        return jsonify({"error": mensaje}), 401

    return jsonify({"mensaje": mensaje}), 200
