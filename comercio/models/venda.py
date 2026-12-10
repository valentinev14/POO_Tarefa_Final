from datetime import datetime
from models.validacao import inteiro, decimal


class Venda:
    """Venda/pedido. Enquanto a situação for 'Carrinho', é o carrinho do cliente."""

    CARRINHO = "Carrinho"
    REALIZADO = "Pedido realizado"
    ENVIADO = "Pedido enviado"
    ENTREGUE = "Pedido entregue"
    SITUACOES = [CARRINHO, REALIZADO, ENVIADO, ENTREGUE]

    def __init__(self, id, data, id_cliente, situacao=CARRINHO, total=0, id_entregador=0):
        self.set_id(id)
        self.set_data(data)
        self.set_id_cliente(id_cliente)
        self.set_situacao(situacao)
        self.set_total(total)
        self.set_id_entregador(id_entregador)

    def get_id(self): return self.__id
    def get_data(self): return self.__data
    def get_id_cliente(self): return self.__id_cliente
    def get_situacao(self): return self.__situacao
    def get_total(self): return self.__total
    def get_id_entregador(self): return self.__id_entregador  # 0 = sem entregador
    def is_carrinho(self): return self.__situacao == Venda.CARRINHO

    def set_id(self, id):
        id = inteiro(id, "Id inválido")
        if id < 0: raise ValueError("Id deve ser positivo")
        self.__id = id

    def set_data(self, data):
        if not isinstance(data, datetime): raise ValueError("Data da venda inválida")
        if data > datetime.now(): raise ValueError("A data da venda não pode estar no futuro")
        self.__data = data

    def set_id_cliente(self, id_cliente):
        id_cliente = inteiro(id_cliente, "Cliente inválido")
        if id_cliente <= 0: raise ValueError("Cliente deve ser informado")
        self.__id_cliente = id_cliente

    def set_situacao(self, situacao):
        if situacao not in Venda.SITUACOES: raise ValueError("Situação do pedido inválida")
        self.__situacao = situacao

    def set_total(self, total):
        total = decimal(total, "Total inválido")
        if total < 0: raise ValueError("Total não pode ser negativo")
        self.__total = round(total, 2)

    def set_id_entregador(self, id_entregador):
        id_entregador = inteiro(id_entregador, "Entregador inválido")
        if id_entregador < 0: raise ValueError("Entregador inválido")
        self.__id_entregador = id_entregador

    def to_json(self):
        return {"id": self.__id, "data": self.__data.isoformat(), "id_cliente": self.__id_cliente,
                "situacao": self.__situacao, "total": self.__total,
                "id_entregador": self.__id_entregador}

    @staticmethod
    def from_json(dic):
        return Venda(dic["id"], datetime.fromisoformat(dic["data"]), dic["id_cliente"],
                     dic["situacao"], dic["total"], dic.get("id_entregador", 0))
