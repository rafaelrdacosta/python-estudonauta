from rich import print

class Termostato:
    temperatura_min = 16
    temperatura_max = 30

    def __init__(self):
        self.__temperatura = 24

    @property
    def temperatura(self):
        return self.__temperatura

    @temperatura.setter
    def temperatura(self, valor):
        if 16 <= valor <= 30 and valor % 0.5 == 0:
            self.__temperatura = valor
        elif valor < 16:
            self.__temperatura = temperatura_min
        elif valor > 30:
            self.__temperatura = temperatura_max
        else:
            raise ValueError(f"Temperatura de {valor}{chr(176)}C é inválida!")

    @property
    def ftemperatura(self):
        return f"{self.__temperatura}ºC"