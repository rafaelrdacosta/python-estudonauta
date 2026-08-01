'''
Exercício 119 - Crie uma classe Livro, que vai simular a passagem de páginas de um livro,
considerando também que o usuário chegou ao fim da leitura.
'''
from rich import print

class Livro:
    nr_pag = 1
    def __init__(self, titulo, paginas):
        self.titulo = titulo
        self.paginas = paginas
        print(f":open_book: [blue]Você acabou de abrir o livro \'[red]{self.titulo}[/]\' que tem[/][green] "
              f"{self.paginas} páginas [/][blue]no total. Você está na[/][yellow] página {self.nr_pag}.[/]")

    def avancar_paginas(self, qtd_pag):
        pag_avancar = self.nr_pag + qtd_pag
        if pag_avancar <= self.paginas:
            for i in range(self.nr_pag, pag_avancar):
                print(f"Pág{self.nr_pag + 1} :play_button: ", end='')
                self.nr_pag += 1
            print(f"[blue]Você avançou {qtd_pag} páginas e agora está na [/][yellow]página {self.nr_pag}[/].")
        else:
            nr_pag_avc = self.paginas - self.nr_pag
            for i in range(self.nr_pag, self.paginas):
                print(f"Pág{self.nr_pag + 1} :play_button: ", end='')
                self.nr_pag += 1
            print(f"[blue]Você avançou {nr_pag_avc} páginas e agora está na [/][yellow]página {self.nr_pag}[/].")
            print(f":closed_book: [red]Você chegou ao final do livro \'{self.titulo}\'.[/]")



l1 = Livro("10 coisas que aprendi", 20)
l1.avancar_paginas(5)
l1.avancar_paginas(10)
l1.avancar_paginas(100)
