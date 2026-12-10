from models.validacao import inteiro, decimal


class Produto:
    def __init__(self, id, descricao, preco, estoque, id_categoria, imagem=""):
        self.set_id(id)
        self.set_descricao(descricao)
        self.set_preco(preco)
        self.set_estoque(estoque)
        self.set_id_categoria(id_categoria)
        self.set_imagem(imagem)

    def get_id(self): return self.__id
    def get_descricao(self): return self.__descricao
    def get_preco(self): return self.__preco
    def get_estoque(self): return self.__estoque
    def get_id_categoria(self): return self.__id_categoria
    def get_imagem(self): return self.__imagem  # nome do arquivo em /imagens

    def set_id(self, id):
        id = inteiro(id, "Id inválido")
        if id < 0: raise ValueError("Id deve ser positivo")
        self.__id = id

    def set_descricao(self, descricao):
        descricao = str(descricao or "").strip()
        if descricao == "": raise ValueError("Descrição do produto deve ser informada")
        self.__descricao = descricao

    def set_preco(self, preco):
        preco = decimal(preco, "Preço inválido")
        if preco < 0: raise ValueError("Preço não pode ser negativo")
        self.__preco = round(preco, 2)

    def set_estoque(self, estoque):
        estoque = inteiro(estoque, "Estoque inválido")
        if estoque < 0: raise ValueError("Estoque não pode ser negativo")
        self.__estoque = estoque

    def set_id_categoria(self, id_categoria):
        id_categoria = inteiro(id_categoria, "Categoria inválida")
        if id_categoria < 0: raise ValueError("Categoria inválida")
        self.__id_categoria = id_categoria

    def set_imagem(self, imagem):
        self.__imagem = str(imagem or "").strip()

    def to_json(self):
        return {"id": self.__id, "descricao": self.__descricao, "preco": self.__preco,
                "estoque": self.__estoque, "id_categoria": self.__id_categoria,
                "imagem": self.__imagem}

    @staticmethod
    def from_json(dic):
        return Produto(dic["id"], dic["descricao"], dic["preco"], dic["estoque"],
                       dic["id_categoria"], dic.get("imagem", ""))

    def __str__(self):
        return f"{self.__id} - {self.__descricao} - R$ {self.__preco:.2f} - estoque: {self.__estoque}"
