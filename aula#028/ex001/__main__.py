from ex001 import Avaliacao
from rich import print, inspect

def main():
    av1 = Avaliacao("Pedro", "Matemática")
    av1.set_nota(7.4)
    print(f"O aluno [blue]{av1.nome}[/] tirou {av1.get_nota()} em [green]{av1.disciplina}[/].")
    #inspect(av1, private=True)


if __name__ == "__main__":
    main()