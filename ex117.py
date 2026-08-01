'''
Exercício 117 - Crie a classe Produto, onde podemos cadastrar nome e o preço. Crie
também um método que mostre uma etiqueta de preço do produto.
'''

from rich import print
from rich.panel import Panel

class Produto:
    def __init__(self, produto, preco):
        self.nome = produto
        self.preco = preco
    def preco_formatado(self):
        preco_br = f"{self.preco:,.2f}".replace(",", "x").replace(".", ",").replace("x", ".")
        return f"R$ {preco_br}"

    def etiqueta(self):
        conteudo = f"{self.nome:^36}\n{'-'*36}\n{'.'*12}{self.preco_formatado()}{'.'*12}"
        print(Panel
              (conteudo,title="Etiqueta do Produto", title_align="center", width=40))


p1 = Produto("iPhone 17 Pro Max", 25000.85)
p1.etiqueta()
p2 = Produto("Notebook Gamer", 8000)
p2.etiqueta()