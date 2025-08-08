import os
import shutil

class Nodo:
    def __init__(self, id_nodo, ruta_fragmentos):
        self.id = id_nodo
        self.ruta_fragmentos = ruta_fragmentos
        if not os.path.exists(ruta_fragmentos):
            os.makedirs(ruta_fragmentos)
        self.fragmentos = self._cargar_fragmentos()
        self.suscriptores = []  # lista de nodos suscritos a este nodo para notificaciones

    def _cargar_fragmentos(self):
        return [f for f in os.listdir(self.ruta_fragmentos) if f.endswith(".avi")]

    def suscribir(self, nodo):
        if nodo not in self.suscriptores:
            self.suscriptores.append(nodo)
            print(f"Nodo {nodo.id} se suscribió a Nodo {self.id}")

    def notificar_suscriptores(self, mensaje):
        for nodo in self.suscriptores:
            nodo.recibir_notificacion(mensaje)

    def recibir_notificacion(self, mensaje):
        print(f"Nodo {self.id} recibió notificación: {mensaje}")

    def recibir_fragmento(self, ruta_video):
        nombre_archivo = os.path.basename(ruta_video)
        destino = os.path.join(self.ruta_fragmentos, nombre_archivo)
        # Simulamos copiar el archivo para simular recepción
        shutil.copyfile(ruta_video, destino)
        self.fragmentos.append(nombre_archivo)
        print(f"Nodo {self.id} recibió el video {nombre_archivo}")
        self.notificar_suscriptores(f"Nodo {self.id} recibió fragmento {nombre_archivo}")

    def listar_fragmentos(self):
        print(f"Fragmentos del Nodo {self.id}:")
        for f in self.fragmentos:
            print(f"  - {f}")

    def enviar_fragmento(self, nombre_fragmento, nodo_destino):
        origen = os.path.join(self.ruta_fragmentos, nombre_fragmento)
        destino = os.path.join(nodo_destino.ruta_fragmentos, nombre_fragmento)
        if os.path.exists(origen):
            shutil.copy(origen, destino)
            nodo_destino.fragmentos.append(nombre_fragmento)
            print(f"Nodo {self.id} envió {nombre_fragmento} a Nodo {nodo_destino.id}")
            nodo_destino.recibir_notificacion(f"Nodo {nodo_destino.id} recibió {nombre_fragmento} de Nodo {self.id}")
        else:
            print(f"Fragmento {nombre_fragmento} no existe en Nodo {self.id}")
