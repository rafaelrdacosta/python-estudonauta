'''
Exercício 121 - Crie a classe Caneta, que simule o funcionamento de uma caneta
colorida, podendo escrever frases na cor relativa.
'''

from rich import print

class Caneta:
    def __init__(self, cor="azul", tampada = True):
        self.cor = cor
        self.tampada = tampada

    def quebrar_linha(self, qtd=1):
        print("\n"*qtd, end="")

    def destampar(self):
        self.tampada = False

    def tampar(self):
        self.tampada = True

    def _obter_tag_cor(self):
        opcao = self.cor.lower().strip()
        match opcao:
            case "azul":
                return "[blue]"
            case "vermelha" | "vermelho":
                return "[red]"
            case "verde":
                return "[green]"
            case _:
                return "[white]"

    def escrever(self, frase):
        tag_cor = self._obter_tag_cor()
        if not self.tampada:
            print(f" {tag_cor}{frase}[/]", end="")
        else:
            print(f":prohibited: A {tag_cor}caneta[/] está tampada!")

# --- Testando ---
c1 = Caneta("azul")
c2 = Caneta("vermelha")
c3 = Caneta("verde")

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

