class Carro: 
    def buzinar(self):
        print("BIBI!")


class Moto:

    def buzinar(self):
        print("BÉÉÉ!")


carro = Carro()
moto = Moto()


class Aluno: 
    def apresentar(self):
        print("Olá, sou um aluno!")

class Professor: 
    def apresentar(self):
        print("Olá, sou um professor!") 

aluno = Aluno() 
professor = Professor() 


class Futebol: 
    def jogar(self):
        print("Estou jogando futebol!")  

class Volei: 
    def jogar(self):
        print("Estou jogando vôlei!") 

class Basquete:
    def jogar(self):
        print("Estou jogando basquete!") 

class Tenis:
    def jogar(self):
        print("Estou jogando tênis!") 

futebol = Futebol()
volei = Volei()
basquete = Basquete()
tenis = Tenis()

futebol.jogar() 
volei.jogar()
basquete.jogar()
tenis.jogar()
