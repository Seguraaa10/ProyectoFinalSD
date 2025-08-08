class GestorFragmentos:
    def __init__(self):
        self.fragmentos = set()

    def agregar(self, id_fragmento):
        self.fragmentos.add(id_fragmento)

    def tiene(self, id_fragmento):
        return id_fragmento in self.fragmentos

    def todos(self):
        return list(self.fragmentos)
