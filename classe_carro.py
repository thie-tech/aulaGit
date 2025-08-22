#class --> palavra chave no python paradefinir uma classe
'''carro --> nome que damos a classe. Por conveção começa com Letra Maiúscula se for nome composto, 
usamos Camel Case EX: minha casa'''
#def --> palavra chave que define uma função ou método no python
'''__int__ --> método construtor da classe. Ele é chamado automaticamene quando 
criamos a classe com um novo objeto. Serve para inicializar atributos do objeto'''
#self--> Uma referencia ao próprio objeto que está sendo criado

class Carro:
   
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def acelerar(self):
        print(f"O carro {self.marca} {self.modelo} está acelerando!")


# Criando dois objetos diferentes
carro1 = Carro("Toyota", "Corolla")
carro2 = Carro("Honda", "Civic")

# Chamando métodos
carro1.acelerar()  # Usa os atributos do carro1
carro2.acelerar()  # Usa os atributos do carro2