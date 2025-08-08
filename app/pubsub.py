class PubSub:
    def __init__(self):
        self.subs = {}

    def suscribirse(self, evento, callback):
        if evento not in self.subs:
            self.subs[evento] = []
        self.subs[evento].append(callback)

    def publicar(self, evento, data):
        if evento in self.subs:
            for callback in self.subs[evento]:
                callback(data)
