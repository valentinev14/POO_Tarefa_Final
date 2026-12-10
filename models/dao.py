"""Camada de persistência (DAO): arquivos JSON em /dados e imagens em /imagens."""
import json
import os
import uuid

from models.cliente import Cliente
from models.entregador import Entregador
from models.categoria import Categoria
from models.produto import Produto
from models.venda import Venda
from models.vendaitem import VendaItem

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS_DIR = os.path.join(BASE_DIR, "dados")
IMAGENS_DIR = os.path.join(BASE_DIR, "imagens")


class DAO:
    """DAO genérico: CRUD sobre uma lista de objetos persistida em JSON."""
    arquivo = None   # nome do arquivo json
    classe = None    # classe da entidade (precisa de to_json / from_json)

    def __init__(self):
        self._objetos = []
        self._abrir()

    def _caminho(self):
        return os.path.join(DADOS_DIR, self.arquivo)

    def _abrir(self):
        self._objetos = []
        try:
            with open(self._caminho(), mode="r", encoding="utf-8") as f:
                for dic in json.load(f):
                    self._objetos.append(self.classe.from_json(dic))
        except FileNotFoundError:
            pass

    def _salvar(self):
        os.makedirs(DADOS_DIR, exist_ok=True)
        with open(self._caminho(), mode="w", encoding="utf-8") as f:
            json.dump(self._objetos, f, default=self.classe.to_json, indent=2, ensure_ascii=False)

    def inserir(self, obj):
        ids = [o.get_id() for o in self._objetos]
        obj.set_id(max(ids) + 1 if ids else 1)   # id com incremento automático
        self._objetos.append(obj)
        self._salvar()
        return obj

    def listar(self):
        return list(self._objetos)

    def listar_id(self, id):
        for obj in self._objetos:
            if obj.get_id() == id: return obj
        return None

    def atualizar(self, obj):
        for i, aux in enumerate(self._objetos):
            if aux.get_id() == obj.get_id():
                self._objetos[i] = obj
                self._salvar()
                return

    def excluir(self, id):
        aux = self.listar_id(id)
        if aux is not None:
            self._objetos.remove(aux)
            self._salvar()


class ClienteDAO(DAO):
    arquivo, classe = "clientes.json", Cliente

class EntregadorDAO(DAO):
    arquivo, classe = "entregadores.json", Entregador

class CategoriaDAO(DAO):
    arquivo, classe = "categorias.json", Categoria

class ProdutoDAO(DAO):
    arquivo, classe = "produtos.json", Produto

class VendaDAO(DAO):
    arquivo, classe = "vendas.json", Venda

class VendaItemDAO(DAO):
    arquivo, classe = "vendaitens.json", VendaItem


class ImagemDAO:
    """Persistência dos arquivos de imagem dos produtos."""

    @staticmethod
    def salvar(conteudo, extensao):
        os.makedirs(IMAGENS_DIR, exist_ok=True)
        nome = f"{uuid.uuid4().hex}.{extensao}"
        with open(os.path.join(IMAGENS_DIR, nome), "wb") as f:
            f.write(conteudo)
        return nome

    @staticmethod
    def caminho(nome):
        """Caminho absoluto da imagem, ou None se não informada/inexistente."""
        if not nome: return None
        c = os.path.join(IMAGENS_DIR, os.path.basename(nome))
        return c if os.path.isfile(c) else None

    @staticmethod
    def excluir(nome):
        c = ImagemDAO.caminho(nome)
        if c: os.remove(c)
