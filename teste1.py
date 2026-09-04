'''nome = "Dudinha"
idade = 25 
cidade = "Fortaleza"

print("Meu nome e", nome) 
print("Tenho", idade, "anos") 
print("Moro em",cidade)''' 

class Pessoa:

    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def apresentar(self):
        print("Nome:", self.nome)
        print("Idade:", self.idade)


    def isaac(self, futebol, volei, futvolei, natação, programaçao, academia, futmessa):
        self.futebol = futebol
        self.volei = volei
        self.futvolei = futvolei
        self.natação = natação
        self.programaçao = programaçao
        self.academia = academia
        self.futmessa = futmessa
        print(self.nome, "tem", self.idade, "anos")
        print("Habilidades de Isaac:")

        print("Futebol:", self.futebol)
        print("Volei:", self.volei)
        print("Futvolei:", self.futvolei)
        print("Natação:", self.natação)
        print("Programação:", self.programaçao)
        print("Academia:", self.academia)
        print("Futmessa:", self.futmessa, "\n\n nivel de abilidade boa!")

      
        


class Aluno(Pessoa):


    def apresentar(self):
        print("Olá!",)
        print("Meu nome é", self.nome)
        print("Tenho", self.idade, "anos") 

aluno1 = Aluno("Dudinha", 25)
aluno2 = Aluno("Isaac", 16)




pessoa2 = Pessoa("Isaac", 16)

pessoa2.isaac("Bom", "Medio", "Medio", "Bom", "Bom", "Iniciante", "Medio")

aluno2.apresentar()

