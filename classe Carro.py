class Carro: 
    def __init__(self, marca, modelo, velocidade, consumo_de_combustivel):
        self.marca = marca
        self.modelo = modelo
        self.velocidade = 0
        self.consumo_de_combustivel = consumo_de_combustivel

    def acelerar(self, valor):
        if valor > 0:
            self.velocidade += valor
            print("Acelerando...")
            print(f"Velocidade atual: {self.velocidade} km/h")
        else:
            print("Valor de aceleração inválido!")

    def frear(self, valor):
        if valor > 0:
            self.velocidade = max(0, self.velocidade - valor)
            print("Freando...")
            print(f"Velocidade Atual: {self.velocidade} km/h")
        else:
            print("Valor inválido!")

class CarroAutomatico(Carro):
    def __init__(self, marca, modelo, velocidade, consumo_de_combustivel,):
        super().__init__(marca, modelo, velocidade, consumo_de_combustivel)
        self.consumo_de_combustivel *= 1.20
        self.marcha = "p"

    def trocar_marcha(self, nova_marcha):
        marchas_validas = ["P", "R", "N", "D"]

        if nova_marcha not in marchas_validas:
            print("Marcha inválida!")
            return

        if self.velocidade > 0 and nova_marcha in ["P", "R"]:
            print("Não é possível P ou R com o carro em movimento!")
            return

        self.marcha = nova_marcha
        print(f"Marcha alterada para: {self.marcha}")

c1 = CarroAutomatico("Toyota", "Corolla", 10, 20)

print("Marca:", c1.marca)
print("Modelo:", c1.modelo)
print("Consumo:", c1.consumo_de_combustivel)
print("Velocidade:", c1.velocidade)
print("Marcha:", c1.marcha)

c1.trocar_marcha("D")
c1.acelerar(50)
c1.frear(20)
c1.frear(50)
c1.trocar_marcha("P")