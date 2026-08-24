from abc import ABC, abstractmethod
from rich.panel import Panel
from rich import print

class BebidaQuente(ABC):
    def __init__(self):
        self.conteudo = ""

    def ferver_agua(self):
       self.conteudo += f":thermometer: 1. Fervendo água a 100º Celsius.\n"

    @abstractmethod
    def misturar(self):
       pass

    @abstractmethod
    def servir(self):
       pass


    def preparar(self):
        self.ferver_agua()
        self.misturar()
        self.servir()

        texto_title = ":fire: Iniciando o Preparo"
        texto_subtitle = ":heavy_check_mark: Bebida Pronta"

        print(Panel(
            self.conteudo,
            title=f"{texto_title}",
            title_align="center",
            subtitle=f"{texto_subtitle}",
            subtitle_align="center",
            width=70
        ))

class Cafe(BebidaQuente):
    def __init__(self):
        super().__init__()

    def misturar(self):
        self.conteudo += f":hot_springs:  2. Passando água pressurizada pelo pó de café moído.\n"

    def servir(self):
        self.conteudo += f":coffee:  3. Servindo em xícara pequena."

class Cha(BebidaQuente):
    def __init__(self):
        super().__init__()

    def misturar(self):
        self.conteudo += f":hot_springs:  2. Mergulhando o sachê de ervas na água fervente.\n"

    def servir(self):
        self.conteudo += f":teacup_without_handle:  3. Servindo em caneca de porcelana com limão."

class Leite(BebidaQuente):
    def __init__(self):
        super().__init__()

    def misturar(self):
        self.conteudo += f":hot_springs:  2. Passando vapor pressurizado pelo bico do leite.\n"

    def servir(self):
        self.conteudo += f":hot_beverage:  3. Servindo em caneca grande, já com café!"