from models.usuario import Usuario


class Entregador(Usuario):
    """Usuário responsável pela entrega dos pedidos."""

    @staticmethod
    def from_json(dic):
        return Entregador(dic["id"], dic["nome"], dic["email"], dic["fone"], dic["senha"])
