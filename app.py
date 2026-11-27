from flask import Flask, jsonify
from routes.auth_routes import auth_bp

app = Flask(__name__)

app.register_blueprint(auth_bp)


@app.route("/", methods=["GET"])
def inicio():
    return jsonify({
        "mensaje": "Servicio web funcionando correctamente"
    })


if __name__ == "__main__":
    app.run(debug=True)
