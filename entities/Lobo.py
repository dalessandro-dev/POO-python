from entities.Canino import Canino

class Lobo(Canino):
    def __init__(self, nome: str, idade: int):
        super().__init__(nome, idade, True)

    def emitir_som(self):
        return "Auuuu"
