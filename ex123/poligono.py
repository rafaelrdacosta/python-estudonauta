from abc import ABC, abstractmethod
from math import pow, pi


class Poligono(ABC):
    def __init__(self, qtd_lados):
        self.qtd_lados = qtd_lados

    @abstractmethod
    def perimetro(self) -> float:
        pass

    @abstractmethod
    def area(self) -> float:
        pass


class Quadrado(Poligono):
    def __init__(self, lado=1):
        # Deve ser adicionado o super class call para executar o init da superclasse
        super().__init__(qtd_lados=4)
        self.lado = lado

    def perimetro(self):
        return self.qtd_lados * self.lado

    def area(self):
        return pow(self.lado, 2)

class Circulo(Poligono):
    def __init__(self, raio=1):
        super().__init__(qtd_lados=0)
        self.raio = raio

    def perimetro(self):
        return 2 * self.raio * pi

    def area(self):
        return pi * pow(self.raio, 2)
