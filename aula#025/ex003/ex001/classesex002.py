
class Pessoa:
    def __init__(self, nome="", idade = 0):
        self.nome = nome
        self.idade = idade

    def fazer_aniversario(self):
        self.idade += 1


class Aluno(Pessoa): #Aluno é uma subclasse da classe Pessoa
    def __init__(self, nome, idade, curso, turma):
        # Deve ser adicionado o super class call para executar o init da superclasse
        super().__init__(nome, idade)
        self.curso = curso
        self.turma = turma

    def fazer_matricula(self):
        print(f"{self.nome} acabou de fazer a matrícula.")


class Professor(Pessoa): #Professo é uma subclasse da classe Pessoa
    def __init__(self, nome, idade, especialidade, nivel):
        super().__init__(nome, idade)
        self.especialidade = especialidade
        self.nivel = nivel

    def dar_aula(self):
        print(f"Prof. {self.nome} começou a dar aula.")


class Funcionario(Pessoa): #Funcionario é uma subclasse da classe Pessoa
    def __init__(self, nome, idade, cargo, setor):
        super().__init__(nome, idade)
        self.cargo = cargo
        self.setor = setor

    def bater_ponto(self):
        print(f"O {self.nome} acabou de bater o ponto.")