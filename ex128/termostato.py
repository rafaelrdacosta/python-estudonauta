from rich import print

class Termostato:
    temperatura_min = 16
    temperatura_max = 30

    def __init__(self, temperatura = 24):
        self.__temperatura = 24
        self.temperatura = temperatura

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
            print(f"[bold red]Temperatura inválida![/] {valor}")

    @property
    def ftemperatura(self):
        return f"{self.__temperatura}ºC"