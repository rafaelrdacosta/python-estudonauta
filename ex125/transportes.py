from abc import ABC, abstractmethod
from rich import print

class Transporte(ABC):
    def __init__(self, distancia):
        self.distancia = distancia
        self.frete = 0

    @abstractmethod
    def calc_frete(self):
        pass

class Moto(Transporte):
    fator = 0.5

    def __init__(self, distancia):
        super().__init__(distancia)

    def calc_frete(self):
        return self.distancia * Moto.fator

class Caminhao(Transporte):
    fator = 1.2

    def __init__(self, distancia):
        super().__init__(distancia)

    def calc_frete(self):
        if self.distancia >= 50:
            return self.distancia * Caminhao.fator
        else:
            return f":cross_mark:  Raio mínimo de 50Km."

class Drone(Transporte):
    fator = 9.5

    def __init__(self, distancia):
        super().__init__(distancia)

    def calc_frete(self):
        if self.distancia <= 10:
            return self.distancia * self.fator
        else:
            return f":cross_mark:  Raio máximo de 10Km."