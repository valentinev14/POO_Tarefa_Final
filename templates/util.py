"""Funções de apoio compartilhadas pelas páginas (somente apresentação)."""
import time
import streamlit as st
from service import Service


def k(base, *extra):
    """Chave de widget. Muda após cada operação bem-sucedida, o que limpa os formulários."""
    versao = st.session_state.get("_versao", 0)
    return "_".join([base, *map(str, extra), str(versao)])


def sucesso(mensagem, tempo=1.5):
    """Mostra a mensagem, zera os formulários e recarrega a página."""
    st.session_state["_versao"] = st.session_state.get("_versao", 0) + 1
    st.success(mensagem)
    time.sleep(tempo)
    st.rerun()


def moeda(valor):
    texto = f"{valor:,.2f}"
    return "R$ " + texto.replace(",", "X").replace(".", ",").replace("X", ".")


def data_hora(data):
    return data.strftime("%d/%m/%Y %H:%M")


def nome_cliente(id_cliente):
    c = Service.cliente_listar_id(id_cliente)
    return c.get_nome() if c else "—"


def nome_entregador(id_entregador):
    e = Service.entregador_listar_id(id_entregador) if id_entregador else None
    return e.get_nome() if e else "—"


def mostrar_imagem(produto, largura=120):
    """Mostra a imagem do produto, tratando ausência de arquivo sem quebrar a página."""
    try:
        caminho = Service.produto_imagem(produto)
        if caminho: st.image(caminho, width=largura)
        else: st.caption("Sem imagem")
    except Exception:
        st.caption("Imagem indisponível")


def resumo_venda(venda):
    return (f"Pedido #{venda.get_id()} — {data_hora(venda.get_data())} — "
            f"{moeda(venda.get_total())} — {venda.get_situacao()}")


def mostrar_itens(id_venda):
    """Lista os itens de uma venda com imagem, quantidade, preço e subtotal."""
    for item in Service.venda_itens(id_venda):
        p = Service.produto_listar_id(item.get_id_produto())
        col1, col2 = st.columns([1, 4])
        with col1:
            if p: mostrar_imagem(p, 90)
            else: st.caption("Produto removido")
        with col2:
            st.markdown(f"**{p.get_descricao() if p else 'Produto removido'}**")
            st.write(f"{item.get_qtd()} × {moeda(item.get_preco())} = {moeda(item.subtotal())}")
