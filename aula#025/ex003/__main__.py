from rich import print, inspect
from aluno import Aluno
from professor import Professor
from funcionario import Funcionario

def main():
    a1 = Aluno("José", 17, 'Informática', "T01")
    #print(a1.__dict__)
    a1.fazer_aniversario()
    a1.fazer_matricula()
    #inspect(a1, methods=True)

    p1 = Professor("Samuel", 37, "Biologia", "Mestrado")
    p1.dar_aula()
    #inspect(p1, methods=True)

    f1 = Funcionario("Rafael", 46, "Subcomandante", "Estado-Maior")
    f1.bater_ponto()
    #inspect(f1, methods=True)

# Se o nome do arquivo for "__main__" executa a função main()
if __name__ == "__main__":
    main()