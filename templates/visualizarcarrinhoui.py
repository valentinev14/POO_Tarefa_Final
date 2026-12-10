import streamlit as st
from service import Service
from templates.util import k, sucesso, moeda, mostrar_imagem


class VisualizarCarrinhoUI:
    @staticmethod
    def main():
        st.header("Meu Carrinho")
        id_cliente = st.session_state["usuario_id"]
        itens = Service.carrinho_itens(id_cliente)
        if not itens:
            st.info("Seu carrinho está vazio")
            return
        total = 0.0
        for item in itens:
            p = Service.produto_listar_id(item.get_id_produto())
            total += item.subtotal()
            with st.container(border=True):
                col1, col2, col3 = st.columns([1, 4, 1])
                with col1:
                    if p: mostrar_imagem(p, 90)
                with col2:
                    st.markdown(f"**{p.get_descricao() if p else 'Produto removido'}**")
                    st.write(f"{item.get_qtd()} × {moeda(item.get_preco())} = {moeda(item.subtotal())}")
                with col3:
                    if st.button("Remover", key=k("vc_rem", item.get_id())):
                        try:
                            Service.carrinho_remover_item(id_cliente, item.get_id())
                        except ValueError as erro:
                            st.error(str(erro))
                        else:
                            st.rerun()
        st.subheader(f"Total: {moeda(total)}")
        if st.button("Comprar carrinho", type="primary", key=k("vc_comprar")):
            try:
                Service.carrinho_comprar(id_cliente)
            except ValueError as erro:
                st.error(str(erro))
            else:
                sucesso("Compra realizada com sucesso! Acompanhe em 'Minhas Compras'.")
