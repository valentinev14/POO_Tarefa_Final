from models.validacao import inteiro, decimal


class VendaItem:
    def __init__(self, id, qtd, preco, id_venda, id_produto):
        self.set_id(id)
        self.set_qtd(qtd)
        self.set_preco(preco)
        self.set_id_venda(id_venda)
        self.set_id_produto(id_produto)

    def get_id(self): return self.__id
    def get_qtd(self): return self.__qtd
    def get_preco(self): return self.__preco
    def get_id_venda(self): return self.__id_venda
    def get_id_produto(self): return self.__id_produto

    def set_id(self, id):
        id = inteiro(id, "Id inválido")
        if id < 0: raise ValueError("Id deve ser positivo")
        self.__id = id

    def set_qtd(self, qtd):
        qtd = inteiro(qtd, "Quantidade inválida")
        if qtd <= 0: raise ValueError("Quantidade deve ser maior que zero")
        self.__qtd = qtd

    def set_preco(self, preco):
        preco = decimal(preco, "Preço inválido")
        if preco < 0: raise ValueError("Preço não pode ser negativo")
        self.__preco = round(preco, 2)

    def set_id_venda(self, id_venda):
        id_venda = inteiro(id_venda, "Venda inválida")
        if id_venda <= 0: raise ValueError("Venda deve ser informada")
        self.__id_venda = id_venda

    def set_id_produto(self, id_produto):
        id_produto = inteiro(id_produto, "Produto inválido")
        if id_produto <= 0: raise ValueError("Produto deve ser informado")
        self.__id_produto = id_produto

    def subtotal(self):
        return round(self.__qtd * self.__preco, 2)

    def to_json(self):
        return {"id": self.__id, "qtd": self.__qtd, "preco": self.__preco,
                "id_venda": self.__id_venda, "id_produto": self.__id_produto}

    @staticmethod
    def from_json(dic):
        return VendaItem(dic["id"], dic["qtd"], dic["preco"], dic["id_venda"], dic["id_produto"])
