from transportes import *
from rich import print
from rich.table import Table

def main():
    # Lista com testes em vários meios de transporte e distância
    dist = 25
    tipos_entrega = [
        Moto(dist),
        Caminhao(dist),
        Drone(dist)
    ]

    tabela = Table(title="📊 Simulação de Fretes")
    tabela.add_column("Tipo", style="cyan", justify="left")
    tabela.add_column("Distância", style="yellow", justify="center")
    tabela.add_column("Valor frete", justify="right")

    for entrega in tipos_entrega:
        nome_transporte = type(entrega).__name__
        dist = f"{entrega.distancia} km"
        valor = entrega.calc_frete()

        if isinstance(valor, (float, int)):
            #Testa se o conteúdo armazenado em valor é um número (inteiro ou decimal).
            valor_formatado = f"[green]R$ {valor:,.2f}[/green]"
        else:
            # Se NÃO for número, significa que o cálculo retornou uma string.
            valor_formatado = f"[red]{valor}[/red]"

        tabela.add_row(nome_transporte, dist, valor_formatado)

    print(tabela)

    #entrega = Drone(dist)
    #print(f"Frete de {type(entrega).__name__} em {dist}km = {entrega.calc_frete()}")

if __name__ == "__main__":
    main()