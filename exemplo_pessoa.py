from exemplo_carro2 import Carro #importando a classe Carro

class Pessoa:
   
    def __init__(self, nome, idade, cidade, exemplo_carro2:Carro):
        self.nome = nome
        self.idade = idade
        self.cidade = cidade
        self.exemplo_carro2 = exemplo_carro2

    def apresentar(self):
        print(f"Meu nome é {self.nome} tenho {self.idade} e moro em {self.cidade} ")



Pessoa1 = Pessoa("Thiego", "16 anos", "São paulo")

Pessoa1.apresentar() 