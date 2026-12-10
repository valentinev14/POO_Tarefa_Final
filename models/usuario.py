from models.validacao import inteiro


class Usuario:
    """Superclasse de Cliente e Entregador (dados de acesso ao sistema)."""

    def __init__(self, id, nome, email, fone, senha):
        self.set_id(id)
        self.set_nome(nome)
        self.set_email(email)
        self.set_fone(fone)
        self.set_senha(senha)

    def get_id(self): return self.__id
    def get_nome(self): return self.__nome
    def get_email(self): return self.__email
    def get_fone(self): return self.__fone
    def get_senha(self): return self.__senha

    def set_id(self, id):
        id = inteiro(id, "Id inválido")
        if id < 0: raise ValueError("Id deve ser positivo")
        self.__id = id

    def set_nome(self, nome):
        nome = str(nome or "").strip()
        if nome == "": raise ValueError("Nome deve ser informado")
        self.__nome = nome

    def set_email(self, email):
        email = str(email or "").strip()
        if email == "": raise ValueError("E-mail deve ser informado")
        self.__email = email

    def set_fone(self, fone):
        self.__fone = str(fone or "").strip()

    def set_senha(self, senha):
        senha = str(senha or "")
        if senha.strip() == "": raise ValueError("Senha deve ser informada")
        self.__senha = senha

    def to_json(self):
        return {"id": self.__id, "nome": self.__nome, "email": self.__email,
                "fone": self.__fone, "senha": self.__senha}

    def __str__(self):
        return f"{self.__id} - {self.__nome} - {self.__email}"
