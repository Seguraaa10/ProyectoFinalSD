from flask import Flask, send_from_directory
import os

app = Flask(__name__)

@app.route('/fragmento/<filename>')
def servir_fragmento(filename):
    carpeta_fragmentos = os.path.join(os.path.dirname(__file__), 'videos', 'fragments')
    return send_from_directory(carpeta_fragmentos, filename)

if __name__ == '__main__':
    app.run(port=5001)
