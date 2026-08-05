from abc import ABC, abstractmethod # Abstract Base Classes

class Pessoa(ABC):
    def __init__(self, nome="", idade = 0):
        self.nome = nome
        self.idade = idade

    def fazer_aniversario(self):
        self.idade += 1

    @abstractmethod   #Esse método deverá ser implementado em todas subclasses
    def estudar(self):
        pass

class Aluno(Pessoa): #Aluno é uma subclasse da classe Pessoa
    def __init__(self, nome, idade, curso, turma):
        # Deve ser adicionado o super class call para executar o init da superclasse
        super().__init__(nome, idade)
        self.curso = curso
        self.turma = turma

    def fazer_matricula(self):
        print(f"{self.nome} acabou de fazer a matrícula.")

    def estudar(self):
        print(f"O {self.nome} está estudando no curso de {self.curso} na turma {self.turma}.")

class Professor(Pessoa): #Professo é uma subclasse da classe Pessoa
    def __init__(self, nome, idade, especialidade, nivel):
        super().__init__(nome, idade)
        self.especialidade = especialidade
        self.nivel = nivel

    def dar_aula(self):
        print(f"Prof. {self.nome} começou a dar aula.")

    def estudar(self):
        print(f"Ele é especialista em {self.especialidade} com nível de {self.nivel}.")

class Funcionario(Pessoa): #Funcionario é uma subclasse da classe Pessoa
    def __init__(self, nome, idade, cargo, setor):
        super().__init__(nome, idade)
        self.cargo = cargo
        self.setor = setor

    def bater_ponto(self):
        print(f"O {self.nome} acabou de bater o ponto.")

    def estudar(self):
        print(f"Ele está se especializando para a área de Oficial de {self.setor}.")