'''
Exercício 120 - Crie a classe Gamer, onde podemos cadastrar nome, nick e os jogos
favoritos de uma pessoa. Crie um método que permita mostrar a ficha desse gamer.
'''

from rich import print
from rich.panel import Panel
from rich import inspect

class Gamer:
    def __init__(self, nome, nick):
        self.nome = nome
        self.nick = nick
        self.jogos_favoritos = []

    def add_favoritos(self, nome_jogo):
       self.jogos_favoritos.append(nome_jogo)
       self.jogos_favoritos = sorted(self.jogos_favoritos, key=str.lower)

    def exibir_favoritos(self):
        # Se a lista de jogos estiver vazia
        if not self.jogos_favoritos:
            return f"[blue]Nenhum jogo adicionado.[/]"
        #Se não estiver vazia
        return "\n".join([f":video_game: [blue]{jogo}[/]" for jogo in self.jogos_favoritos])

    def ficha(self):
        conteudo = (f"Nome real: [black on blue]{self.nome}[/]\n"
                    f"Jogos favoritos:\n"
                    f"{self.exibir_favoritos()}")
        print(Panel(conteudo, title=f":person_raising_hand: Jogador [red]<{self.nick}>[/]", width=40))


j1 = Gamer("Fabrício da Silva", "detonator2025")
j1.add_favoritos("Mário Bros.")
j1.add_favoritos("Sonic")
j1.add_favoritos("God of War")
j1.add_favoritos("Fortnite")
#inspect(j1)
j1.ficha()

j2 = Gamer("Olívia Souza", "peach_raivosa")
j2.add_favoritos("Mário Bros.")
j2.add_favoritos("Call of Duty")
j2.ficha()
