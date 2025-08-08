import socket
import os

def recibir_fragmento(guardar_en, host='0.0.0.0', port=9002):
    carpeta = os.path.dirname(guardar_en)
    if not os.path.exists(carpeta):
        os.makedirs(carpeta)
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((host, port))
        s.listen()
        print(f"[TCP Nodo2] Esperando conexiones en el puerto {port}...")
        conn, addr = s.accept()
        with conn:
            print(f"[TCP Nodo2] Conexión recibida desde {addr}")
            data = b''
            while True:
                fragmento = conn.recv(4096)
                if not fragmento:
                    break
                data += fragmento
            with open(guardar_en, 'wb') as f:
                f.write(data)
            print(f"[TCP Nodo2] Fragmento recibido y guardado en {guardar_en}")

if __name__ == "__main__":
    recibir_fragmento('flask_server/videos/fragments_nodo2/fragmento_recibido.avi')
