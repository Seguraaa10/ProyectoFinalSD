import socket

def solicitar_fragmento(ip, puerto, nombre_fragmento, archivo_destino):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((ip, puerto))
        s.sendall(nombre_fragmento.encode())

        with open(archivo_destino, "wb") as f:
            while True:
                data = s.recv(1024)
                if not data:
                    break
                f.write(data)

    print(f"Fragmento recibido y guardado como {archivo_destino}")

# Parámetros: IP del nodo2, puerto, fragmento solicitado, nombre del archivo de salida
solicitar_fragmento("localhost", 9002, "fragmento_3.avi", "fragmento_3_recibido.avi")
