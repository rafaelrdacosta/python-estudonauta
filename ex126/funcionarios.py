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
    def __init__(self, nome):
        self.nome = nome

    @abstractmethod
    def calcular_salario(self):
        pass

    def analisar_salario(self):
        qtd_sal = self.calcular_salario() / self.sal_min

        # Formatação dos valores numéricos no padrão de moeda
        sal_liquido = f"R$ {self.calcular_salario():,.2f}".replace(",", "x").replace(".", ",").replace("x", ".")

        # Obtenção do nome da classe
        nome_classe = type(self).__name__

        conteudo = (f"O salário de [blue]{self.nome}[/] ([purple]{nome_classe}[/]) "
                    f"é de [green]{sal_liquido}[/] e corresponde a"
                    f" [yellow]{qtd_sal:.1f} salários mínimos.[/]")
        print(Panel(conteudo, title=":money_with_wings: Análise de Salário", width=55))

class FuncionarioHorista(Funcionario):
    def __init__(self, nome, horas_trab, valor_hora):
        super().__init__(nome)
        self.horas_trab = horas_trab
        self.valor_hora = valor_hora

    def calcular_salario(self):
        salario_bruto = self.horas_trab * self.valor_hora
        desconto = (self.inss / 100) * salario_bruto
        return salario_bruto - desconto

class FuncionarioMensalista(Funcionario):
    def __init__(self, nome, sal_bruto):
        super().__init__(nome)
        self.sal_bruto = sal_bruto

    def calcular_salario(self):
        desconto = self.sal_bruto * (self.inss / 100)
        return self.sal_bruto - desconto
