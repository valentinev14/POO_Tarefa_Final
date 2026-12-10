"""Camada de operações (Service): regras de negócio e validações do sistema."""
from datetime import datetime

from models.cliente import Cliente
from models.entregador import Entregador
from models.categoria import Categoria
from models.produto import Produto
from models.venda import Venda
from models.vendaitem import VendaItem
from models.validacao import inteiro, decimal
from models.dao import (ClienteDAO, EntregadorDAO, CategoriaDAO, ProdutoDAO,
                        VendaDAO, VendaItemDAO, ImagemDAO)

ADMIN_EMAIL = "admin"
TAMANHO_MAX_IMAGEM = 5 * 1024 * 1024
ASSINATURAS_IMAGEM = {
    "png": [b"\x89PNG\r\n\x1a\n"],
    "jpg": [b"\xff\xd8\xff"],
    "jpeg": [b"\xff\xd8\xff"],
    "gif": [b"GIF87a", b"GIF89a"],
    "webp": [b"RIFF"],
}


class Service:
    # Situações dos pedidos (expostas para a UI)
    REALIZADO = Venda.REALIZADO
    ENVIADO = Venda.ENVIADO
    ENTREGUE = Venda.ENTREGUE

    @staticmethod
    def situacoes():
        return [Venda.REALIZADO, Venda.ENVIADO, Venda.ENTREGUE]

    # ------------------------------------------------------------------ usuários
    @staticmethod
    def _validar_email_unico(email, tipo=None, id=0):
        """O e-mail é o login: não pode repetir entre clientes e entregadores."""
        alvo = email.strip().lower()
        for c in ClienteDAO().listar():
            if c.get_email().lower() == alvo and not (tipo == "cliente" and c.get_id() == id):
                raise ValueError("E-mail já cadastrado")
        for e in EntregadorDAO().listar():
            if e.get_email().lower() == alvo and not (tipo == "entregador" and e.get_id() == id):
                raise ValueError("E-mail já cadastrado")

    @staticmethod
    def usuario_autenticar(email, senha):
        """Retorna {'id','nome','perfil'} (perfil: admin, cliente ou entregador) ou None."""
        alvo = str(email or "").strip().lower()
        for c in ClienteDAO().listar():
            if c.get_email().lower() == alvo and c.get_senha() == senha:
                perfil = "admin" if alvo == ADMIN_EMAIL else "cliente"
                return {"id": c.get_id(), "nome": c.get_nome(), "perfil": perfil}
        for e in EntregadorDAO().listar():
            if e.get_email().lower() == alvo and e.get_senha() == senha:
                return {"id": e.get_id(), "nome": e.get_nome(), "perfil": "entregador"}
        return None

    @staticmethod
    def abrir_conta(tipo, nome, email, fone, senha):
        if tipo == "Entregador":
            return Service.entregador_inserir(nome, email, fone, senha)
        return Service.cliente_inserir(nome, email, fone, senha)

    # ------------------------------------------------------------------ clientes
    @staticmethod
    def cliente_criar_admin():
        for c in ClienteDAO().listar():
            if c.get_email().lower() == ADMIN_EMAIL: return
        Service.cliente_inserir("admin", ADMIN_EMAIL, "", "1234")

    @staticmethod
    def cliente_inserir(nome, email, fone, senha):
        obj = Cliente(0, nome, email, fone, senha)
        Service._validar_email_unico(obj.get_email())
        return ClienteDAO().inserir(obj)

    @staticmethod
    def cliente_listar(): return ClienteDAO().listar()

    @staticmethod
    def cliente_listar_id(id): return ClienteDAO().listar_id(id)

    @staticmethod
    def cliente_atualizar(id, nome, email, fone, senha):
        atual = ClienteDAO().listar_id(id)
        if atual is None: raise ValueError("Cliente não encontrado")
        obj = Cliente(id, nome, email, fone, senha)
        if atual.get_email().lower() == ADMIN_EMAIL and obj.get_email().lower() != ADMIN_EMAIL:
            raise ValueError("O e-mail do administrador não pode ser alterado")
        Service._validar_email_unico(obj.get_email(), "cliente", id)
        ClienteDAO().atualizar(obj)

    @staticmethod
    def cliente_excluir(id):
        c = ClienteDAO().listar_id(id)
        if c is None: raise ValueError("Cliente não encontrado")
        if c.get_email().lower() == ADMIN_EMAIL:
            raise ValueError("O administrador não pode ser excluído")
        if any(v.get_id_cliente() == id for v in VendaDAO().listar()):
            raise ValueError("Cliente possui carrinho ou compras cadastradas e não pode ser excluído")
        ClienteDAO().excluir(id)

    # --------------------------------------------------------------- entregadores
    @staticmethod
    def entregador_inserir(nome, email, fone, senha):
        obj = Entregador(0, nome, email, fone, senha)
        Service._validar_email_unico(obj.get_email())
        return EntregadorDAO().inserir(obj)

    @staticmethod
    def entregador_listar(): return EntregadorDAO().listar()

    @staticmethod
    def entregador_listar_id(id): return EntregadorDAO().listar_id(id)

    @staticmethod
    def entregador_atualizar(id, nome, email, fone, senha):
        if EntregadorDAO().listar_id(id) is None: raise ValueError("Entregador não encontrado")
        obj = Entregador(id, nome, email, fone, senha)
        Service._validar_email_unico(obj.get_email(), "entregador", id)
        EntregadorDAO().atualizar(obj)

    @staticmethod
    def entregador_excluir(id):
        if EntregadorDAO().listar_id(id) is None: raise ValueError("Entregador não encontrado")
        if any(v.get_id_entregador() == id for v in VendaDAO().listar()):
            raise ValueError("Entregador possui entregas vinculadas e não pode ser excluído")
        EntregadorDAO().excluir(id)

    # ----------------------------------------------------------------- categorias
    @staticmethod
    def _validar_categoria_unica(descricao, id=0):
        for c in CategoriaDAO().listar():
            if c.get_descricao().casefold() == descricao.casefold() and c.get_id() != id:
                raise ValueError("Já existe uma categoria com essa descrição")

    @staticmethod
    def categoria_inserir(descricao):
        obj = Categoria(0, descricao)
        Service._validar_categoria_unica(obj.get_descricao())
        return CategoriaDAO().inserir(obj)

    @staticmethod
    def categoria_listar(): return CategoriaDAO().listar()

    @staticmethod
    def categoria_listar_id(id): return CategoriaDAO().listar_id(id)

    @staticmethod
    def categoria_atualizar(id, descricao):
        if CategoriaDAO().listar_id(id) is None: raise ValueError("Categoria não encontrada")
        obj = Categoria(id, descricao)
        Service._validar_categoria_unica(obj.get_descricao(), id)
        CategoriaDAO().atualizar(obj)

    @staticmethod
    def categoria_excluir(id):
        if CategoriaDAO().listar_id(id) is None: raise ValueError("Categoria não encontrada")
        if any(p.get_id_categoria() == id for p in ProdutoDAO().listar()):
            raise ValueError("Categoria possui produtos cadastrados e não pode ser excluída")
        CategoriaDAO().excluir(id)

    # ------------------------------------------------------------------- produtos
    @staticmethod
    def _validar_produto_unico(descricao, id=0):
        for p in ProdutoDAO().listar():
            if p.get_descricao().casefold() == descricao.casefold() and p.get_id() != id:
                raise ValueError("Já existe um produto com essa descrição")

    @staticmethod
    def _validar_categoria_existente(id_categoria):
        if CategoriaDAO().listar_id(id_categoria) is None:
            raise ValueError("Categoria não encontrada")

    @staticmethod
    def _validar_imagem(conteudo, nome):
        ext = nome.rsplit(".", 1)[-1].lower() if nome and "." in nome else ""
        if ext not in ASSINATURAS_IMAGEM:
            raise ValueError("Formato de imagem inválido (use PNG, JPG, GIF ou WEBP)")
        if not conteudo:
            raise ValueError("O arquivo de imagem está vazio")
        if len(conteudo) > TAMANHO_MAX_IMAGEM:
            raise ValueError("Imagem muito grande (máximo de 5 MB)")
        if not any(conteudo.startswith(a) for a in ASSINATURAS_IMAGEM[ext]):
            raise ValueError("O arquivo enviado não é uma imagem válida")
        return ext

    @staticmethod
    def produto_inserir(descricao, preco, estoque, id_categoria, imagem_bytes=None, imagem_nome=None):
        obj = Produto(0, descricao, preco, estoque, id_categoria)
        Service._validar_categoria_existente(obj.get_id_categoria())
        Service._validar_produto_unico(obj.get_descricao())
        if imagem_bytes is not None:
            ext = Service._validar_imagem(imagem_bytes, imagem_nome)
            obj.set_imagem(ImagemDAO.salvar(imagem_bytes, ext))
        return ProdutoDAO().inserir(obj)

    @staticmethod
    def produto_listar(): return ProdutoDAO().listar()

    @staticmethod
    def produto_listar_id(id): return ProdutoDAO().listar_id(id)

    @staticmethod
    def produto_imagem(produto):
        """Caminho do arquivo de imagem do produto (ou None se não tiver)."""
        return ImagemDAO.caminho(produto.get_imagem())

    @staticmethod
    def produto_atualizar(id, descricao, preco, estoque, id_categoria,
                          imagem_bytes=None, imagem_nome=None, remover_imagem=False):
        atual = ProdutoDAO().listar_id(id)
        if atual is None: raise ValueError("Produto não encontrado")
        obj = Produto(id, descricao, preco, estoque, id_categoria, atual.get_imagem())
        Service._validar_categoria_existente(obj.get_id_categoria())
        Service._validar_produto_unico(obj.get_descricao(), id)
        nova = None
        if imagem_bytes is not None:
            ext = Service._validar_imagem(imagem_bytes, imagem_nome)
            nova = ImagemDAO.salvar(imagem_bytes, ext)
            obj.set_imagem(nova)
        elif remover_imagem:
            obj.set_imagem("")
        ProdutoDAO().atualizar(obj)
        if (nova or remover_imagem) and atual.get_imagem():
            ImagemDAO.excluir(atual.get_imagem())

    @staticmethod
    def produto_excluir(id):
        p = ProdutoDAO().listar_id(id)
        if p is None: raise ValueError("Produto não encontrado")
        if any(i.get_id_produto() == id for i in VendaItemDAO().listar()):
            raise ValueError("Produto está em algum carrinho ou foi vendido e não pode ser excluído")
        ImagemDAO.excluir(p.get_imagem())
        ProdutoDAO().excluir(id)

    @staticmethod
    def produto_reajustar(percentual):
        """Aplica percentual positivo (reajuste) ou negativo (promoção) a todos os produtos."""
        percentual = decimal(percentual, "Percentual inválido")
        if percentual == 0: raise ValueError("O percentual de reajuste não pode ser zero")
        if percentual <= -100: raise ValueError("A promoção deve ser maior que -100%")
        produtos = ProdutoDAO().listar()
        if not produtos: raise ValueError("Nenhum produto cadastrado")
        for p in produtos:
            p.set_preco(p.get_preco() * (1 + percentual / 100))
            ProdutoDAO().atualizar(p)

    # -------------------------------------------------------------------- carrinho
    @staticmethod
    def carrinho_obter(id_cliente):
        for v in VendaDAO().listar():
            if v.get_id_cliente() == id_cliente and v.is_carrinho(): return v
        return None

    @staticmethod
    def venda_itens(id_venda):
        return [i for i in VendaItemDAO().listar() if i.get_id_venda() == id_venda]

    @staticmethod
    def _recalcular_total(venda):
        venda.set_total(sum(i.subtotal() for i in Service.venda_itens(venda.get_id())))
        VendaDAO().atualizar(venda)

    @staticmethod
    def _sincronizar_carrinho(venda):
        """Atualiza os preços dos itens para os preços atuais dos produtos."""
        itens = Service.venda_itens(venda.get_id())
        for i in itens:
            p = ProdutoDAO().listar_id(i.get_id_produto())
            if p is not None and p.get_preco() != i.get_preco():
                i.set_preco(p.get_preco())
                VendaItemDAO().atualizar(i)
        Service._recalcular_total(venda)
        return itens

    @staticmethod
    def carrinho_itens(id_cliente):
        venda = Service.carrinho_obter(id_cliente)
        return [] if venda is None else Service._sincronizar_carrinho(venda)

    @staticmethod
    def carrinho_inserir_produto(id_cliente, id_produto, qtd):
        if ClienteDAO().listar_id(id_cliente) is None: raise ValueError("Cliente não encontrado")
        p = ProdutoDAO().listar_id(id_produto)
        if p is None: raise ValueError("Produto não encontrado")
        qtd = inteiro(qtd, "Quantidade inválida")
        if qtd <= 0: raise ValueError("Quantidade deve ser maior que zero")
        venda = Service.carrinho_obter(id_cliente)
        existente = None
        if venda is not None:
            for i in Service.venda_itens(venda.get_id()):
                if i.get_id_produto() == id_produto: existente = i
        total_qtd = qtd + (existente.get_qtd() if existente else 0)
        if total_qtd > p.get_estoque():
            raise ValueError(f"Estoque insuficiente de '{p.get_descricao()}': "
                             f"{p.get_estoque()} unidade(s) disponível(is)")
        if venda is None:
            venda = VendaDAO().inserir(Venda(0, datetime.now(), id_cliente))
        if existente:
            existente.set_qtd(total_qtd)
            existente.set_preco(p.get_preco())
            VendaItemDAO().atualizar(existente)
        else:
            VendaItemDAO().inserir(VendaItem(0, qtd, p.get_preco(), venda.get_id(), id_produto))
        Service._recalcular_total(venda)

    @staticmethod
    def carrinho_remover_item(id_cliente, id_item):
        venda = Service.carrinho_obter(id_cliente)
        item = VendaItemDAO().listar_id(id_item)
        if venda is None or item is None or item.get_id_venda() != venda.get_id():
            raise ValueError("Item não encontrado no carrinho")
        VendaItemDAO().excluir(id_item)
        if Service.venda_itens(venda.get_id()):
            Service._recalcular_total(venda)
        else:
            VendaDAO().excluir(venda.get_id())  # carrinho vazio deixa de existir

    @staticmethod
    def carrinho_comprar(id_cliente):
        venda = Service.carrinho_obter(id_cliente)
        itens = [] if venda is None else Service._sincronizar_carrinho(venda)
        if not itens: raise ValueError("O carrinho está vazio")
        produtos = {}
        for i in itens:                       # valida tudo antes de alterar o estoque
            p = ProdutoDAO().listar_id(i.get_id_produto())
            if p is None: raise ValueError("Um produto do carrinho não existe mais")
            if p.get_estoque() < i.get_qtd():
                raise ValueError(f"Estoque insuficiente de '{p.get_descricao()}': disponível "
                                 f"{p.get_estoque()}, no carrinho {i.get_qtd()}")
            produtos[i.get_id()] = p
        for i in itens:
            p = produtos[i.get_id()]
            p.set_estoque(p.get_estoque() - i.get_qtd())
            ProdutoDAO().atualizar(p)
        venda.set_data(datetime.now())
        venda.set_situacao(Venda.REALIZADO)
        VendaDAO().atualizar(venda)
        return venda

    # ----------------------------------------------------------------- vendas
    @staticmethod
    def venda_listar():
        """Todos os pedidos (exceto carrinhos), do mais recente ao mais antigo."""
        vs = [v for v in VendaDAO().listar() if not v.is_carrinho()]
        return sorted(vs, key=lambda v: v.get_data(), reverse=True)

    @staticmethod
    def venda_listar_cliente(id_cliente):
        return [v for v in Service.venda_listar() if v.get_id_cliente() == id_cliente]

    @staticmethod
    def venda_listar_id(id): return VendaDAO().listar_id(id)

    # ----------------------------------------------------------------- entregas
    @staticmethod
    def entrega_distribuir(id_venda, id_entregador):
        v = VendaDAO().listar_id(id_venda)
        if v is None or v.is_carrinho(): raise ValueError("Pedido não encontrado")
        if v.get_situacao() == Venda.ENTREGUE:
            raise ValueError("Pedido já foi entregue e não pode ser redistribuído")
        if v.get_situacao() not in (Venda.REALIZADO, Venda.ENVIADO):
            raise ValueError("Situação do pedido não permite distribuição")
        if EntregadorDAO().listar_id(id_entregador) is None:
            raise ValueError("Entregador não encontrado")
        v.set_id_entregador(id_entregador)
        v.set_situacao(Venda.ENVIADO)
        VendaDAO().atualizar(v)

    @staticmethod
    def entrega_listar(id_entregador):
        return [v for v in Service.venda_listar() if v.get_id_entregador() == id_entregador]

    @staticmethod
    def entrega_confirmar(id_venda, id_entregador):
        v = VendaDAO().listar_id(id_venda)
        if v is None or v.is_carrinho(): raise ValueError("Pedido não encontrado")
        if v.get_id_entregador() != id_entregador:
            raise ValueError("Este pedido não está atribuído a você")
        if v.get_situacao() == Venda.ENTREGUE: raise ValueError("Pedido já foi entregue")
        if v.get_situacao() != Venda.ENVIADO:
            raise ValueError("Só é possível confirmar a entrega de pedidos enviados")
        v.set_situacao(Venda.ENTREGUE)
        VendaDAO().atualizar(v)

    # ------------------------------------------------- nova funcionalidade (admin)
    @staticmethod
    def indicadores(limite_estoque=5):
        """Painel de indicadores gerenciais para o administrador."""
        vendas = Service.venda_listar()
        por_situacao = {s: 0 for s in Service.situacoes()}
        for v in vendas: por_situacao[v.get_situacao()] += 1
        faturamento = round(sum(v.get_total() for v in vendas), 2)
        ids = {v.get_id() for v in vendas}
        acumulado = {}
        for i in VendaItemDAO().listar():
            if i.get_id_venda() in ids:
                qtd, receita = acumulado.get(i.get_id_produto(), (0, 0.0))
                acumulado[i.get_id_produto()] = (qtd + i.get_qtd(), receita + i.subtotal())
        ranking = []
        for id_p, (qtd, receita) in acumulado.items():
            p = ProdutoDAO().listar_id(id_p)
            ranking.append({"Produto": p.get_descricao() if p else f"#{id_p}",
                            "Unidades vendidas": qtd, "Receita (R$)": round(receita, 2)})
        ranking.sort(key=lambda r: r["Unidades vendidas"], reverse=True)
        baixo = [p for p in ProdutoDAO().listar() if p.get_estoque() <= limite_estoque]
        baixo.sort(key=lambda p: p.get_estoque())
        return {"total_vendas": len(vendas), "faturamento": faturamento,
                "ticket_medio": round(faturamento / len(vendas), 2) if vendas else 0.0,
                "clientes": len(ClienteDAO().listar()) - 1,  # exclui o admin
                "entregadores": len(EntregadorDAO().listar()),
                "por_situacao": por_situacao, "ranking": ranking[:5], "estoque_baixo": baixo}
