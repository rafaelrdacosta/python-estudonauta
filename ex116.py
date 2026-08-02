'''
Exercício 116 - Crie uma classe Funcionario, onde podemos cadastrar nome, setor, e
cargo. Crie também um método que permita ao funcionário se apresentar.
'''

from rich import print
from rich import inspect

class Funcionario:
    # Atributo de classe
    empresa = "Curso em Vídeo"

    def __init__(self, nome, setor, cargo):
        #Atributos de instância
        self.nome = nome
        self.setor = setor
        self.cargo = cargo

    def apresentacao(self) -> str:
        return f":handshake: Olá sou [blue]{self.nome}[/] e sou {self.cargo} do setor de {self.setor} da empresa {Funcionario.empresa}."

c1 = Funcionario("Maria", "Administação", "Diretora")
print(c1.apresentacao())

c2 = Funcionario("Pedro", "TI", "Programador")
print(c2.apresentacao())

inspect(c1, methods=True, dunder=False)
inspect(Funcionario)