from entities.Felino import Felino

class Gato(Felino):
    def __init__(self, nome: str, idade: int):
        super().__init__(nome, idade, False)

    def emitir_som(self):
        return "Miau"
