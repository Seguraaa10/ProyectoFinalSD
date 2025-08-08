import socket

HOST = 'localhost'
PORT = 9001

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    mensaje = "fragmento prueba"
    s.sendall(mensaje.encode())
    data = s.recv(1024)
    print(f"Respuesta del servidor: {data.decode()}")
