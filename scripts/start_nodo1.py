import time
import requests
import os

class Nodo:
    def __init__(self, id_nodo, url_base, carpeta_local):
        self.id = id_nodo
        self.url_base = url_base
        self.carpeta_local = carpeta_local
        self.fragmentos = set()
        self.suscriptores = []

        if not os.path.exists(self.carpeta_local):
            os.makedirs(self.carpeta_local)

    def agregar_fragmento(self, fragmento):
        if fragmento not in self.fragmentos:
            self.fragmentos.add(fragmento)
            print(f"Nodo {self.id} agregó fragmento {fragmento}")
            self.notificar_suscriptores(fragmento)

    def notificar_suscriptores(self, fragmento):
        for suscriptor in self.suscriptores:
            suscriptor.recibir_notificacion(self.id, fragmento)

    def suscribir(self, otro_nodo):
        self.suscriptores.append(otro_nodo)
        print(f"Nodo {self.id} se suscribió a Nodo {otro_nodo.id}")

    def recibir_notificacion(self, id_emisor, fragmento):
        print(f"Nodo {self.id} recibió notificación: Nodo {id_emisor} envió fragmento {fragmento}")
        if fragmento not in self.fragmentos:
            print(f"Nodo {self.id} está descargando fragmento {fragmento} desde Nodo {id_emisor}...")

            # Buscar URL base del nodo emisor (buscamos entre suscriptores)
            url_emisor = None
            for nodo in self.suscriptores:
                if nodo.id == id_emisor:
                    url_emisor = nodo.url_base
                    break

            if not url_emisor:
                print(f"Error: no se encontró URL del nodo emisor {id_emisor}")
                return

            try:
                url_fragmento = f"{url_emisor}/fragmento/{fragmento}"
                r = requests.get(url_fragmento)
                if r.status_code == 200:
                    ruta_local = os.path.join(self.carpeta_local, fragmento)
                    with open(ruta_local, "wb") as f:
                        f.write(r.content)
                    print(f"Nodo {self.id} descargó fragmento {fragmento} correctamente.")
                    self.agregar_fragmento(fragmento)
                else:
                    print(f"Error al descargar {fragmento}: Código {r.status_code}")
            except Exception as e:
                print(f"Error en descarga HTTP: {e}")

if __name__ == "__main__":
    # Cambia las URLs según donde estén corriendo tus servidores Flask
    nodo1 = Nodo(1, "http://127.0.0.1:5000", "videos/fragments/")
    nodo2 = Nodo(2, "http://127.0.0.1:5001", "videos/nodo2/")

    nodo1.suscribir(nodo2)
    nodo2.suscribir(nodo1)

    fragmentos_iniciales = ["fragmento_0.avi", "fragmento_1.avi", "fragmento_2.avi"]
    for f in fragmentos_iniciales:
        nodo1.agregar_fragmento(f)
        time.sleep(1)

    nodo2.agregar_fragmento("fragmento_3.avi")
