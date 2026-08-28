'''
Exercício 127 - Simule o sistema de batalha entre personagens de um RPG.
Superclasse
Personagem (abstract) - atributos: nome, vida, golpes. Métodos: atacar(alvo, força),
receber_dano(dano), curar(abstract).
Subclasses
Guerreiro - método curar
Mago - método curar
'''

from abc import ABC, abstractmethod
from rich import print
from rich.panel import Panel
from random import randint, choice

class Personagem(ABC):
    def __init__(self, nome, vida=100):
        self.nome = nome
        self.vida = vida
        '''vida_max: Uma cópia imutável do valor inicial
         da vida com o qual o personagem nasceu (ex: 100 HP).'''
        self.vida_max = vida
        self.golpes = []

    @abstractmethod
    def curar(self):
        pass

    def atacar(self, alvo: "Personagem", forca: int = 200):
        if self.vida > 0 and alvo.vida > 0:
            dano = randint(0, forca)
            golpe_sorteado = choice(self.golpes)

            conteudo = (f":crossed_swords: [green]{self.nome}[/] [blue]({self.vida})[/] "
                        f"atacou [red]{alvo.nome}[/][blue]({alvo.vida})[/] com um [blue]{golpe_sorteado}[/] de força {forca}.")
            print(Panel(conteudo, title="⚔️ Ataque", width=55))

            # Aplica o dano diretamente na instância do alvo
            alvo.receber_dano(dano)
        else:
            conteudo = f"O ataque {self.nome} -> {alvo.nome} não pode acontecer!!"
            print(Panel(conteudo, title = ":no_entry_sign: Error !!!", width=55))

    def receber_dano(self, dano: int):
        self.vida -= dano
        if self.vida < 0:
            self.vida = 0

        conteudo = f":shield: [blue]{self.nome}[/] recebeu dano de [red]{dano}[/]!! Vida restante: [bold yellow]{self.vida} HP[/bold yellow]"

        if self.vida == 0:
            conteudo += f"\n:skull: [bold red]GAME OVER! {self.nome} foi derrotado![/bold red]"

        print(Panel(conteudo, title="🛡️ Dano Recebido", width=55))

class Guerreiro(Personagem):
    def __init__(self, nome, vida=120):
        super().__init__(nome, vida)
        self.golpes = ['Soco', 'Pulo Giratório', 'Chute', 'Golpe de Machado', 'Fúria de Tártaro']

    def curar(self):
        qtd_cura = randint(0, 100)
        self.vida = min(self.vida_max, self.vida + qtd_cura)

        conteudo = (
            f"[blue]{self.nome}[/] enrolou ataduras nos ferimentos.\n"
            f":sparkles: Recuperou [green]+{qtd_cura} HP[/] | Vida atual: [bold yellow]{self.vida}/{self.vida_max} HP[/bold yellow]"
        )
        print(Panel(conteudo, title="🩹 Cura", width=55))

class Mago(Personagem):
    def __init__(self, nome, vida):
        super().__init__(nome, vida)
        self.golpes = ['Bola de fogo', 'Metamorfose', 'Paralisia', 'Magia Estática', 'Raio de Luz']

    def curar(self):
        qtd_cura = randint(0, 100)
        self.vida = min(self.vida_max, self.vida + qtd_cura)

        conteudo = (
            f"[blue]{self.nome}[/] conjurou uma magia restauradora.\n"
            f":sparkles: Recuperou [green]+{qtd_cura} HP[/] | Vida atual: [bold yellow]{self.vida}/{self.vida_max} HP[/bold yellow]"
        )
        print(Panel(conteudo, title="✨ Cura Mágica", width=55))

