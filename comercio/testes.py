"""Testes da lógica (modelos + DAO + Service). Execute: python testes.py
Usa uma pasta temporária; não altera os dados reais."""
import os
import tempfile

import models.dao as dao

tmp = tempfile.mkdtemp()
dao.DADOS_DIR = os.path.join(tmp, "dados")
dao.IMAGENS_DIR = os.path.join(tmp, "imagens")

from service import Service  # noqa: E402

PNG = b"\x89PNG\r\n\x1a\n" + b"0" * 50


def falha(msg_esperada, f, *args, **kw):
    try:
        f(*args, **kw)
    except ValueError as e:
        assert msg_esperada.lower() in str(e).lower(), f"mensagem inesperada: {e}"
        return
    raise AssertionError(f"não lançou exceção: {msg_esperada}")


# ---- admin e autenticação
Service.cliente_criar_admin(); Service.cliente_criar_admin()
assert len(Service.cliente_listar()) == 1
assert Service.usuario_autenticar("admin", "1234")["perfil"] == "admin"
assert Service.usuario_autenticar("admin", "x") is None
falha("administrador", Service.cliente_excluir, 1)
falha("e-mail do administrador", Service.cliente_atualizar, 1, "admin", "outro", "", "1234")

# ---- clientes / entregadores
ana = Service.cliente_inserir("Ana", "ana@x.com", "111", "pw")
falha("e-mail já", Service.cliente_inserir, "Outra", "ANA@x.com", "", "pw")
falha("nome", Service.cliente_inserir, "", "b@x.com", "", "pw")
falha("senha", Service.cliente_inserir, "B", "b@x.com", "", "")
ent = Service.abrir_conta("Entregador", "Beto", "beto@x.com", "222", "pw")
falha("e-mail já", Service.abrir_conta, "Cliente", "Beto2", "beto@x.com", "", "pw")
assert Service.usuario_autenticar("beto@x.com", "pw")["perfil"] == "entregador"
falha("e-mail já", Service.entregador_atualizar, ent.get_id(), "Beto", "ana@x.com", "", "pw")
Service.entregador_atualizar(ent.get_id(), "Beto S.", "beto@x.com", "333", "pw")
assert Service.entregador_listar_id(ent.get_id()).get_nome() == "Beto S."

# ---- categorias
cat = Service.categoria_inserir("Livros")
falha("já existe", Service.categoria_inserir, "livros")
falha("descrição", Service.categoria_inserir, " ")

# ---- produtos e imagens
falha("categoria", Service.produto_inserir, "X", 10, 1, 99)
falha("negativo", Service.produto_inserir, "X", -1, 1, cat.get_id())
falha("negativo", Service.produto_inserir, "X", 1, -1, cat.get_id())
falha("formato", Service.produto_inserir, "X", 1, 1, cat.get_id(), b"abc", "a.txt")
falha("não é uma imagem", Service.produto_inserir, "X", 1, 1, cat.get_id(), b"abc", "a.png")
assert Service.produto_listar() == []          # nada foi salvo nas tentativas inválidas
p1 = Service.produto_inserir("Livro Python", 50, 5, cat.get_id(), PNG, "capa.png")
p2 = Service.produto_inserir("Livro POO", 30, 1, cat.get_id())
assert os.path.isfile(Service.produto_imagem(p1)) and Service.produto_imagem(p2) is None
falha("já existe", Service.produto_inserir, "livro python", 1, 1, cat.get_id())
antiga = Service.produto_imagem(p1)
Service.produto_atualizar(p1.get_id(), "Livro Python", 55, 5, cat.get_id(), PNG, "nova.png")
assert not os.path.exists(antiga) and Service.produto_imagem(Service.produto_listar_id(p1.get_id()))
Service.produto_atualizar(p1.get_id(), "Livro Python", 50, 5, cat.get_id(), remover_imagem=True)
assert Service.produto_imagem(Service.produto_listar_id(p1.get_id())) is None
falha("produtos cadastrados", Service.categoria_excluir, cat.get_id())

# ---- reajuste
falha("zero", Service.produto_reajustar, 0)
falha("-100", Service.produto_reajustar, -100)
Service.produto_reajustar(10)
assert Service.produto_listar_id(p1.get_id()).get_preco() == 55.0
Service.produto_reajustar(-10)
assert Service.produto_listar_id(p1.get_id()).get_preco() == 49.5

# ---- carrinho e compra
cid = ana.get_id()
falha("vazio", Service.carrinho_comprar, cid)
falha("maior que zero", Service.carrinho_inserir_produto, cid, p1.get_id(), 0)
falha("estoque", Service.carrinho_inserir_produto, cid, p2.get_id(), 2)
Service.carrinho_inserir_produto(cid, p1.get_id(), 2)
Service.carrinho_inserir_produto(cid, p1.get_id(), 1)           # soma no mesmo item
Service.carrinho_inserir_produto(cid, p2.get_id(), 1)
itens = Service.carrinho_itens(cid)
assert len(itens) == 2 and sorted(i.get_qtd() for i in itens) == [1, 3]
falha("estoque", Service.carrinho_inserir_produto, cid, p1.get_id(), 3)
falha("carrinho", Service.cliente_excluir, cid)
falha("em algum carrinho", Service.produto_excluir, p1.get_id())
Service.produto_reajustar(10)                                    # preço muda com item no carrinho
assert Service.carrinho_obter(cid).get_total() > 0
Service.carrinho_itens(cid)
total_esperado = round(3 * 54.45 + 1 * 32.67, 2)
assert Service.carrinho_obter(cid).get_total() == total_esperado, Service.carrinho_obter(cid).get_total()
Service.carrinho_remover_item(cid, [i for i in itens if i.get_id_produto() == p2.get_id()][0].get_id())
Service.carrinho_inserir_produto(cid, p2.get_id(), 1)
venda = Service.carrinho_comprar(cid)
assert venda.get_situacao() == Service.REALIZADO and Service.carrinho_obter(cid) is None
assert Service.produto_listar_id(p1.get_id()).get_estoque() == 2
assert Service.produto_listar_id(p2.get_id()).get_estoque() == 0
assert len(Service.venda_listar_cliente(cid)) == 1
falha("cliente possui", Service.cliente_excluir, cid)
falha("foi vendido", Service.produto_excluir, p2.get_id())

# ---- estoque insuficiente na compra (outro cliente disputa o último item)
bia = Service.cliente_inserir("Bia", "bia@x.com", "", "pw")
Service.carrinho_inserir_produto(bia.get_id(), p1.get_id(), 2)
Service.carrinho_inserir_produto(cid, p1.get_id(), 2)
Service.carrinho_comprar(cid)
falha("estoque insuficiente", Service.carrinho_comprar, bia.get_id())
assert Service.produto_listar_id(p1.get_id()).get_estoque() == 0

# ---- entregas
v1, v2 = [v.get_id() for v in Service.venda_listar()][-1], Service.venda_listar()[0].get_id()
falha("não encontrado", Service.entrega_distribuir, 999, ent.get_id())
falha("entregador", Service.entrega_distribuir, v1, 999)
falha("não está atribuído", Service.entrega_confirmar, v1, ent.get_id())
Service.entrega_distribuir(v1, ent.get_id())
assert Service.venda_listar_id(v1).get_situacao() == Service.ENVIADO
outro = Service.entregador_inserir("Caio", "caio@x.com", "", "pw")
falha("não está atribuído", Service.entrega_confirmar, v1, outro.get_id())
falha("entregador possui", Service.entregador_excluir, ent.get_id())
Service.entrega_confirmar(v1, ent.get_id())
assert Service.venda_listar_id(v1).get_situacao() == Service.ENTREGUE
falha("já foi entregue", Service.entrega_confirmar, v1, ent.get_id())
falha("já foi entregue", Service.entrega_distribuir, v1, outro.get_id())
Service.entregador_excluir(outro.get_id())

# ---- exclusões permitidas
Service.carrinho_remover_item(bia.get_id(), Service.carrinho_itens(bia.get_id())[0].get_id())
assert Service.carrinho_obter(bia.get_id()) is None       # carrinho vazio some
Service.cliente_excluir(bia.get_id())

# ---- indicadores
ind = Service.indicadores()
assert ind["total_vendas"] == 2 and ind["por_situacao"][Service.ENTREGUE] == 1
assert ind["ranking"][0]["Unidades vendidas"] >= 1 and len(ind["estoque_baixo"]) == 2

# ---- persistência: outra "sessão" enxerga os mesmos dados
assert len(Service.venda_listar()) == 2 and Service.cliente_listar_id(cid).get_nome() == "Ana"

# ---- datas futuras
from datetime import datetime, timedelta  # noqa: E402
from models.venda import Venda  # noqa: E402
falha("futuro", Venda, 0, datetime.now() + timedelta(days=1), 1)

print("Todos os testes passaram.")
