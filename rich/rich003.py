from rich import print
from rich.table import Table

# 1. Cria o objeto da tabela
tabela = Table(title="Tabela de Preços")

# 2. Adiciona as colunas
tabela.add_column("Nome", justify="center", style="red")
tabela.add_column("Preço", justify="center", style="blue")

# 3. Adiciona as linhas
tabela.add_row("Lápis", "R$ 1,50")
tabela.add_row("Borracha", "R$ 5,00")

# 4. Imprime a tabela DEPOIS de estar preenchida
print(tabela)