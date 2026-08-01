#Declaração de classe
class Gafanhoto:
    """
    ==== Documentação da Classe ===
    Essa classe cria um Gafanhoto,
    que é uma pessoa que tem nome
    e idade.

    Para criar uma nova pessoa, use:
    variavel = Gafanhoto(nome, idade)
    ===============================
    """
    def __init__(self, nome = "", idade = 0): #método construtor
        #atributos de instância
        self.nome = nome
        self.idade = idade
    #métodos de instância
    def aniversario(self):
        self.idade = self.idade + 1
    '''DUNDER Method (str) - retorna o endereço de memória
    ou msg personalizada - chamada print(objeto)'''
    def __str__(self):
        return f"{self.nome} é Gafanhoto(a) e tem {self.idade} anos de idade."
    #o método getstate é personalizável diferente do dict
    def __getstate__(self):
        return f"Estado: nome = {self.nome}, idade = {self.idade}"

#Declaração de objetos
g1 = Gafanhoto("Maria", 17)
g1.aniversario()
#Retorna o que está no método __str__ ou endereço de memória do obj
print(g1)

g2 = Gafanhoto("Mauro", 53)
print(g2)
print(g2.__getstate__()) #dunder método

g3 = Gafanhoto()
print(g3)

print(g1.__doc__) #dunder atributo

#Exibiu o objeto como um dicionário
print(g1.__dict__) #dunder atributo
print(g1.__getstate__()) #dunder método

#Para descobrir a classe do objeto
print(g1.__class__) #dunder atributo