import socket

HOST = 'localhost'
PORT = 9001

def iniciar_servidor():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"Servidor TCP nodo1 esperando conexiones en {HOST}:{PORT}")
        conn, addr = s.accept()
        with conn:
            print(f"Conexión recibida de {addr}")
            while True:
                data = conn.recv(1024)
                if not data:
                    break
                print(f"Recibido: {data.decode()}")
                conn.sendall("Fragmento recibido".encode())

if __name__ == "__main__":
    iniciar_servidor()
