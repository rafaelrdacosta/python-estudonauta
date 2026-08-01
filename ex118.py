'''
Exercício 118 - Crie uma classe Churrasco, onde seja possível informar quantas pessoas
vão participar e mostre quanto de carne deve ser comprado, o custo total do churrasco
e o preço por pessoa.
'''

from rich import print
from rich.panel import Panel

class Churrasco:
    #Atributos de classe
    preco_kg = 82.4
    consumo_pessoa = 0.4 #400g por pessoa

    def __init__(self, titulo, quant):
        self.titulo = titulo
        self.quantidade = quant

    def qtd_carne(self):
        #Consumo padrão: 400g por pessoa
        return self.quantidade * self.consumo_pessoa

    def preco_pessoa(self):
        return self.consumo_pessoa * self.preco_kg

    def custo_total(self):
        return self.qtd_carne() * self.preco_kg

    def analisar(self):
        # Formatação de valores para o padrão brasileiro
        custo_total_br = f"R$ {self.custo_total():,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
        preco_pessoa_br = f"R$ {self.preco_pessoa():,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
        qtd_carne_br = f"{self.qtd_carne():,.2f}".replace(",", "x").replace(".", ",").replace("x", ".")

        conteudo = (f"Analisando [green]{self.titulo}[/] com [blue]{self.quantidade} convidados[/].\n"
                    f"Cada participante comerá 0.4Kg de carne e cada kg de carne custa R$82.40.\n"
                    f":meat_on_bone: Recomendo comprar [blue]{qtd_carne_br} kg[/] de carne.\n"
                    f":dollar_banknote: O custo total será de [green]{custo_total_br}[/].\n"
                    f":person_standing: Cada pessoa pagará [yellow]{preco_pessoa_br}[/] para participar.")

        print(Panel(conteudo, title=f":cut_of_meat: {self.titulo}", width=78))


c1 = Churrasco("Churras dos Amigos", 15)
c1.analisar()