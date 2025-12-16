from abstractions.Animal import Animal

class Felino(Animal):
    def __init__(self, nome: str, idade: int, pode_rugir: bool):
        super().__init__(nome, idade)
        self.__pode_rugir = pode_rugir

    def pode_rugir(self):
        return self.__pode_rugir

    def mover(self):
        return "Movendo-se silenciosamente"
