'''
Exercício 126 - Crie a estrutura capaz de calcular salários de funcionários
diferentes
Superclasse
Funcionário (abstract) - atributos: nome, sal_bruto, salario, sal_min = 1612 (classe),
inss = 7.5(classe); método calc_sal() abstract e analisar_sal()
Subclasses
Horista - atributos valor_hora e horas_trab e método calc_sal()
Caminhao - método calc_sal()
'''

from rich import print, inspect
from rich.panel import Panel
from abc import ABC, abstractmethod

class Funcionario(ABC):
    sal_min = 1612
    inss = 7.5
    def __init__(self, nome = None):
        self.nome = nome
        self.sal_bruto = 0
        self.sal_liquido = 0

    @abstractmethod
    def calcular_salario(self):
        pass

    def analisar_salario(self):
        qtd_sal = self.calcular_salario() / Funcionario.sal_min

        # Formatação dos valores numéricos no padrão de moeda
        sal_liquido = f"R$ {self.calcular_salario():,.2f}".replace(",", "x").replace(".", ",").replace("x", ".")

        # Obtenção do nome da classe
        nome_classe = type(self).__name__

        conteudo = (f"O salário de [blue]{self.nome}[/] ([purple]{nome_classe}[/]) "
                    f"é de [green]{sal_liquido}[/] e corresponde a"
                    f" [yellow]{qtd_sal:.1f} salários mínimos.[/]")
        print(Panel(conteudo, title=":money_with_wings: Análise de Salário", width=55))

class FuncionarioHorista(Funcionario):
    def __init__(self, nome, valor_hora = 7.37, horas_trab = 220):
        super().__init__(nome)
        self.valor_hora = valor_hora
        self.horas_trab = horas_trab
        self.sal_bruto = self.horas_trab * self.valor_hora

    def calcular_salario(self):
        desconto = (self.inss / 100) * self.sal_bruto
        return self.sal_bruto - desconto

class FuncionarioMensalista(Funcionario):
    def __init__(self, nome, sal_bruto = Funcionario.sal_min):
        super().__init__(nome)
        self.sal_bruto = sal_bruto

    def calcular_salario(self):
        desconto = self.sal_bruto * (self.inss / 100)
        return self.sal_bruto - desconto
