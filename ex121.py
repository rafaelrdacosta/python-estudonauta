'''
Exercício 121 - Crie a classe Caneta, que simule o funcionamento de uma caneta
colorida, podendo escrever frases na cor relativa.
'''

from rich import print

class Caneta:
    def __init__(self, cor, tampada = True):
        self.cor = cor
        self.tampada = tampada

    def quebrar_linha(self, qtd):
        print("\n"*qtd, end="")

    def destampar(self):
        self.tampada = False

    def tampar(self):
        self.tampada = True

    def escrever(self, frase):
        if not self.tampada:
            opcao = self.cor.lower()
            match opcao:
                case "azul":
                    print(f" [blue]{frase}[/]", end="")
                case "vermelha":
                    print(f" [red]{frase}[/]", end="")
                case "verde":
                    print(f" [green]{frase}[/]", end="")
                case _:
                    print(f"{frase}", end="")
        else:
            print(f":prohibited: A caneta está tampada!")

# --- Testando ---
c1 = Caneta("VERMELHA")
c2 = Caneta("verde")
c3 = Caneta("azul")

# 1. Tentando escrever com c1 tampada:
c1.escrever("Olá, Gafanhoto!")

c1.quebrar_linha(1)

# 2. Destampando as canetas para conseguir escrever:
c1.destampar()
c2.destampar()
c3.destampar()

c1.escrever("Olá, Gafanhoto!")
c3.escrever("Tudo bem?")
c1.quebrar_linha(2)
c2.escrever("Vamos exercitar!")

