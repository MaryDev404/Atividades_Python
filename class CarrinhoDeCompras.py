class Produto:
    def __init__(self, nome, preco):
        self.__nome = nome
        self.__preco = preco

    def exibir(self):
        print(f"Produto: {self.__nome}")
        print(f"Preço: {self.__preco:.2f}")

class CarrinhoDeCompras():
    def __init__(self):
        self.itens = []

    def adicionar(self, produto, qtd):
        self.itens.append((produto, qtd))

    def total(self):
        return sum(p._Produto__preco * q
                   for p, q in self.itens)

    def remover(self, produto):
        self.itens = [
            (p, q) for p, q in self.itens
            if p != produto
        ]

    def exibir(self):
        super().exibir()
        print("Itens adicionados com sucesso!")

p = Produto("Biscoito", 2.0)
p2 = Produto("Pão de queijo", 4.0)

carrinho = CarrinhoDeCompras()
carrinho.adicionar(p, 2)
carrinho.adicionar(p2, 1)

p.exibir()
p2.exibir()
print(f"Total: R$ {carrinho.total():.2f}")