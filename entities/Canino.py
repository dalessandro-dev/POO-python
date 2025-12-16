from abstractions.Animal import Animal

class Canino(Animal):
    def __init__(self, nome: str, idade: int, vive_em_grupo: bool):
        super().__init__(nome, idade)
        self.__vive_em_grupo = vive_em_grupo

    def vive_em_grupo(self):
        return self.__vive_em_grupo

    def mover(self):
        if self.__vive_em_grupo:
            return "Correndo em grupo"
        return "Correndo sozinho"
