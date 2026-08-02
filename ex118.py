'''
Exercício 118 - Crie uma classe Churrasco, onde seja possível informar quantas pessoas
vão participar e mostre quanto de carne deve ser comprado, o custo total do churrasco
e o preço por pessoa.
'''

from rich import print
from rich.panel import Panel

class Churrasco:
    #Atributos de classe
    preco_kg:float = 82.4
    consumo_pessoa:float = 0.4 #consumo padrão 400g por pessoa

    def __init__(self, titulo, quant):
        self.titulo = titulo
        self.quantidade = quant

    def __str__(self):
        return f"Esse é o {self.titulo} com {self.quantidade} pessoas participando."

    def calcular_qtd_carne(self) -> float:
        #Consumo padrão: 400g por pessoa
        return self.quantidade * Churrasco.consumo_pessoa

    def calcular_preco_individual(self) -> float:
        return Churrasco.consumo_pessoa * self.preco_kg

    def calcular_custo_total(self) -> float:
        return self.calcular_qtd_carne() * Churrasco.preco_kg

    def analisar(self):
        # Formatação de valores para o padrão brasileiro
        custo_total_br = f"R$ {self.calcular_custo_total():,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
        preco_pessoa_br = f"R$ {self.calcular_preco_individual():,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
        qtd_carne_br = f"{self.calcular_qtd_carne():,.2f}".replace(",", "x").replace(".", ",").replace("x", ".")

        conteudo = (f"Analisando [green]{self.titulo}[/] com [blue]{self.quantidade} convidados[/].\n"
                    f"Cada participante comerá {Churrasco.consumo_pessoa}Kg de carne e cada kg de carne custa R${Churrasco.preco_kg}.\n"
                    f":meat_on_bone: Recomendo comprar [blue]{qtd_carne_br}kg[/] de carne.\n"
                    f":dollar_banknote: O custo total será de [green]{custo_total_br}[/].\n"
                    f":person_standing: Cada pessoa pagará [yellow]{preco_pessoa_br}[/] para participar.")

        print(Panel(conteudo, title=f":cut_of_meat: {self.titulo}", width=78))


c1 = Churrasco("Churras dos Amigos", 15)
print(c1)
c1.analisar()

c2 = Churrasco("Festa do fim de ano", 80)
c2.analisar()