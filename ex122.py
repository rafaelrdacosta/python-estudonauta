'''
Exercício 122 - Crie a classe ControleRemoto, onde vamos simular o funcionamento
de um controle simples (canal, volume e liga/desliga).
'''

from rich import print
from rich.panel import Panel

class ControleRemoto:
    def __init__(self, ligada = False):
        self.ligada = ligada

    def volume_canal(self):
       print("< CH1 >  - VOL +")

    def ligar_desligar(self):
        if not self.ligada:
            conteudo = f":prohibited: [red]A TV está desligada[/]"
            print(Panel(conteudo, title="[ TV ]", width=30))

        else:
            conteudo = (f"CANAL = 1 2 3 4 5"
                        f"VOLUME = ")
            print(Panel(conteudo, title="[ TV ]", width=30 ))
        self.volume_canal()


c1 = ControleRemoto()
c1.ligar_desligar()