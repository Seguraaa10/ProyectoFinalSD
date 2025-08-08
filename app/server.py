from flask import Flask, jsonify, request, send_file
import os

app = Flask(__name__)

NODO_ID = 1
RUTA_FRAGMENTOS = "videos/fragments/"

def listar_fragmentos():
    if not os.path.exists(RUTA_FRAGMENTOS):
        os.makedirs(RUTA_FRAGMENTOS)
    return [f for f in os.listdir(RUTA_FRAGMENTOS) if f.endswith(".avi")]

@app.route("/ping", methods=["GET"])
def ping():
    return jsonify({"mensaje": "pong desde nodo 1"})

@app.route("/fragmentos", methods=["GET"])
def endpoint_listar_fragmentos():
    fragmentos = listar_fragmentos()
    return jsonify({"nodo": NODO_ID, "fragmentos": fragmentos})

@app.route("/fragmento/<nombre>", methods=["GET"])
def endpoint_descargar_fragmento(nombre):
    path = os.path.join(RUTA_FRAGMENTOS, nombre)
    if os.path.exists(path):
        return send_file(path, as_attachment=True)
    return "Fragmento no encontrado", 404

@app.route("/fragmento/<nombre>", methods=["POST"])
def endpoint_recibir_fragmento(nombre):
    if 'file' not in request.files:
        return "Archivo no enviado", 400
    archivo = request.files['file']
    if archivo.filename != nombre:
        return "Nombre del archivo no coincide", 400
    if not os.path.exists(RUTA_FRAGMENTOS):
        os.makedirs(RUTA_FRAGMENTOS)
    destino = os.path.join(RUTA_FRAGMENTOS, nombre)
    archivo.save(destino)
    return f"Fragmento {nombre} recibido en Nodo {NODO_ID}", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
