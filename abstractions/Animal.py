from abc import ABC, abstractmethod

class Animal(ABC):
    def __init__(self, nome: str, idade: int):
        self.__nome = nome
        self.__idade = idade

    def get_nome(self):
        return self.__nome

    def get_idade(self):
        return self.__idade

    @abstractmethod
    def emitir_som(self):
        pass

    @abstractmethod
    def mover(self):
        pass
