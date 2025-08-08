import socket

def enviar_fragmento(ruta_archivo, host='localhost', port=9002):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((host, port))
        with open(ruta_archivo, 'rb') as f:
            fragmento = f.read()
            s.sendall(fragmento)
    print(f"[Nodo1 -> Nodo2] Fragmento {ruta_archivo} enviado a {host}:{port}")

if __name__ == "__main__":
    # Cambia la ruta por la ruta real de un fragmento existente
    enviar_fragmento('flask_server/videos/fragments/fragmento_0.avi')
