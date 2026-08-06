from rich import print, inspect
from poligono import *
from rich import print
from rich.panel import Panel

def main():
    p1 = Quadrado(12)

    conteudo_q = (
        f"Lado do quadrado: [yellow]{p1.lado}cm[/]\n"
        f"Quantidade de lados: [blue]{p1.qtd_lados}[/]\n"
        f"Perímetro = [green]{p1.perimetro():.1f}cm[/]\n"
        f"Área = [green]{p1.area():.1f}cm²[/]"
    )
    print(Panel(conteudo_q, title=":triangular_ruler: Geometria: Quadrado", width=45))


    p2 = Circulo(20)
    conteudo_c = (
        f"Raio do círculo: [yellow]{p2.raio}cm[/]\n"
        f"Quantidade de lados:[blue] Círculo não tem lados.[/]\n"
        f"Perímetro = [green]{p2.perimetro():.1f}cm[/]\n"
        f"Área = [green]{p2.area():.1f}cm²[/]"
    )
    print(Panel(conteudo_c, title=":triangular_ruler: Geometria: Círculo", width=50 ))


if __name__ == "__main__":
    main()