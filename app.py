from flask import Flask, jsonify, request
import os

app = Flask(__name__)

peritajes = []

@app.route("/")
def inicio():
    return jsonify({
        "mensaje": "API de Peritajes funcionando"
    })

@app.route("/api/peritajes", methods=["GET"])
def obtener_peritajes():
    return jsonify(peritajes), 200

@app.route("/api/peritajes", methods=["POST"])
def agregar_peritaje():

    datos = request.get_json()

    nuevo = {
        "placa": datos.get("placa"),
        "marca": datos.get("marca"),
        "modelo": datos.get("modelo"),
        "color": datos.get("color"),
        "propietario": datos.get("propietario")
    }

    peritajes.append(nuevo)

    return jsonify({
        "mensaje": "Moto registrada",
        "datos": nuevo
    }), 201

if __name__ == "__main__":
    puerto = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=puerto)