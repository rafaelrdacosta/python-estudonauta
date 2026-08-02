'''
Exercício 119 - Crie uma classe Livro, que vai simular a passagem de páginas de um livro,
considerando também que o usuário chegou ao fim da leitura.
'''
from rich import print
from time import sleep

class Livro:

    def __init__(self, titulo, paginas):
        self.titulo = titulo
        self.total_paginas = paginas
        self.pagina_atual = 1
        print(f":open_book: [blue]Você acabou de abrir o livro \'[red]{self.titulo}[/]\' que tem[/][green] "
              f"{self.total_paginas} páginas [/][blue]no total. Você está na[/][yellow] página {self.pagina_atual}.[/]")

    def avancar_paginas(self, qtd_pag=1):
        cont = 0
        for pg in range(0, qtd_pag, 1):
            if not self.fim_do_livro():
                self.pagina_atual += 1
                print(f"Pág{self.pagina_atual} :play_button: ", end='')
                sleep(0.5)
                cont += 1
        print(f"[blue]Você avançou {qtd_pag} páginas e agora está na [/][yellow]página {self.pagina_atual}[/].")

        if self.fim_do_livro():
            print(f":closed_book: [red]Você chegou ao final do livro \'{self.titulo}\'.[/]")

    def fim_do_livro(self):
        return True if self.pagina_atual == self.total_paginas else False


l1 = Livro("10 coisas que aprendi", 20)
l1.avancar_paginas(5)
l1.avancar_paginas(10)
l1.avancar_paginas(50)
