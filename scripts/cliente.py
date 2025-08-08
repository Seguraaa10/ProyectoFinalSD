import requests
import os

class ClienteNodo:
    def __init__(self, url_nodo, carpeta_local):
        self.url_nodo = url_nodo
        self.carpeta_local = carpeta_local
        if not os.path.exists(carpeta_local):
            os.makedirs(carpeta_local)

    def listar_fragmentos_locales(self):
        return [f for f in os.listdir(self.carpeta_local) if f.endswith(".avi")]

    def listar_fragmentos_remotos(self):
        try:
            r = requests.get(f"{self.url_nodo}/fragmentos")
            if r.status_code == 200:
                return r.json().get("fragmentos", [])
            else:
                print("Error al listar fragmentos remotos")
                return []
        except Exception as e:
            print(f"Error al conectar con nodo remoto: {e}")
            return []

    def descargar_fragmento(self, nombre_fragmento):
        url = f"{self.url_nodo}/fragmento/{nombre_fragmento}"
        try:
            r = requests.get(url)
            if r.status_code == 200:
                ruta_local = os.path.join(self.carpeta_local, nombre_fragmento)
                with open(ruta_local, "wb") as f:
                    f.write(r.content)
                print(f"Descargado {nombre_fragmento} en {ruta_local}")
            else:
                print(f"Error al descargar {nombre_fragmento}: Código {r.status_code}")
        except Exception as e:
            print(f"Error al descargar {nombre_fragmento}: {e}")

    def sincronizar(self):
        print("Iniciando sincronización con nodo remoto...")
        fragmentos_remotos = self.listar_fragmentos_remotos()
        fragmentos_locales = self.listar_fragmentos_locales()

        faltantes = [f for f in fragmentos_remotos if f not in fragmentos_locales]

        if not faltantes:
            print("No hay fragmentos faltantes. Ya estás sincronizado.")
            return

        print(f"Fragmentos faltantes para descargar: {faltantes}")

        for frag in faltantes:
            self.descargar_fragmento(frag)

        print("Sincronización completada.")

if __name__ == "__main__":
    # Ejemplo para nodo 2 sincronizando desde nodo 1
    nodo_remoto = "http://127.0.0.1:5000"  # Nodo 1
    carpeta_local = "videos/nodo2/"        # Carpeta local de Nodo 2

    cliente = ClienteNodo(nodo_remoto, carpeta_local)
    cliente.sincronizar()
