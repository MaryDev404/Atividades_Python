class Produto:
    def __init__(self, nome, preco, estoque):
        self.__nome = ""
        self.__preco = 0.0
        self.__estoque = 0
        self.set_estoque(estoque)
        self.set_preco(preco)
        self.set_nome(nome)

    def get_nome(self):
        return self.__nome

    def get_preco(self):
        return self.__preco

    def get_estoque(self):
        return self.__estoque

    def set_nome(self, nome):
        if len(nome) > 2 and len(nome) < 100:
            self.__nome = nome
        else:
            print("Nome fora do escopo, Operação cancelada")

    def set_preco(self, valor):
        if valor >= 0:
            self.__preco = valor
        else:
            print("Preço não pode ser negativo. Operação ignorada.")

    def set_estoque(self, valor2):
        if valor2 >= 0:
            self.__estoque = valor2
        else:
             print("Estoque não pode ser negativo. Operação ignorada.")

    def exibir(self):
      print(f"Produto: {self.get_nome()}")
      print(f"Preço: R$ {self.get_preco():.2f}")
      print(f"Estoque: {self.get_estoque()}")

p = Produto("Notebook", 1000, 30)
p.exibir()
print("-" * 40)

from datetime import date
class ProdutoPerecivel(Produto):     #Herda de produto
    def __init__(self, nome, preco, estoque, data_validade):
        super().__init__(nome, preco, estoque)
        self.__validade = data_validade
    def get_data_validade(self):
        return self.__validade

    def set_data_validade(self, data):
        if isinstance(data, date):   #Valida o tipo
            self.__validade = data
        else:
            print("data_validade deve ser um objeto date(aaaa,mm,dd)")

    def esta_vencido(self):
        #Retorna True se o produto está vencido
        return date.today() > self.__validade

    def exibir(self):
        super().exibir()
        print(f"Validade: {self.__validade}")
        if self.esta_vencido():
            print("PRODUTO VENCIDO!")
            print("-" * 40)
        else:
            print("Produto dentro do prazo de validade.")
            print("-" * 40)

pp1 = ProdutoPerecivel("Toddynho", 2, 10, date(2027, 10, 20))
pp1.exibir()

class ProdutoEletronico(Produto):
    def __init__(self, nome, preco, estoque, garantia_meses):
        super().__init__(nome, preco, estoque)
        self.__garantia = ""
        self.set_garantia_meses(garantia_meses)

    def get_garantia_meses(self):
        return self.__garantia

    def set_garantia_meses(self, meses):
        if meses >= 0:
            self.__garantia = meses
            print(f"Esse produto tem: {self.get_garantia_meses()} meses de garantia")
        else:
            print("Garantia invalida")

    def exibir(self):
        super().exibir()
        print(f"Garantia: {self.get_garantia_meses()} meses")
        print("-" * 40)

Tv = ProdutoEletronico("Televisão 45 polegadas", 2000, 50, 5)
Tv.exibir()