from pessoa import Pessoa

class Aluno(Pessoa): #Aluno é uma subclasse da classe Pessoa
    def __init__(self, nome, idade, curso, turma):
        # Deve ser adicionado o super class call para executar o init da superclasse
        super().__init__(nome, idade)
        self.curso = curso
        self.turma = turma

    def fazer_matricula(self):
        print(f"{self.nome} acabou de fazer a matrícula.")
