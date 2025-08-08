from app.nodo import Nodo
import os

if __name__ == "__main__":
    os.makedirs("videos/nodo2/", exist_ok=True)

    nodo2 = Nodo(2, "videos/nodo2/")
    nodo2.listar_fragmentos()
