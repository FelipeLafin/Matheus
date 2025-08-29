class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def __eq__(self, value):
        if isinstance(value, Produto):
            return self.nome == value.nome and self.preco == value.preco
        return False
    
    def __str__(self):
        return f"Produto: {self.nome}, Preço: {self.preco}"

    def __gt__(self, value):
        if isinstance(value, Produto):
            return self.preco > value.preco
        return NotImplemented