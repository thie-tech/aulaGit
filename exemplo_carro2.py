class Carro:
   
    def __init__(self, marca, modelo, cor, ano):
        self.marca = marca
        self.modelo = modelo
        self.cor = cor
        self.ano = ano

    def acelerar(self):
        print(f"O carro {self.marca} {self.modelo} {self.cor} de {self.ano} está acelerando!")

    def frear(self):
        print(f"O carro {self.marca} {self.modelo} {self.cor} de {self.ano} esta freando!")


carro1 = Carro("Toyota", "Corolla", "azul", "2009")
carro2 = Carro("kia", "stonic", "vermelho", "2022")

carro1.acelerar()
carro2.frear()  