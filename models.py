class BancoDeProdutos:
    def __init__(self):
        self._produtos = list()

    def inserir_produtos(self, produto):
        self.produtos.append(produto)

    def buscar_produto(self, nome_do_produto):
        for produto in self.produtos:
            if produto.nome.upper() == nome_do_produto.upper():
                return produto
        return None
    
    def buscar_categoria(self, nome_da_categoria=str):
        for produto in self.produtos:
            if produto.categoria.upper() == nome_da_categoria.upper():
                return produto
        return None

    @property
    def produtos(self):
        return self._produtos
    
    @produtos.setter
    def produtos(self, lista_produtos):
        self._produtos = lista_produtos

class Produto:
    def __init__(self, id, nome, categoria, preco, estoque):
        self.id = id
        self.nome = nome
        self.categoria = categoria
        self.preco = preco
        self.estoque = estoque

    def comprar(self):
        if self.estoque > 0:
            self.estoque -= 1
            return
        raise ValueError("Este produto não tem estoque no momento.")