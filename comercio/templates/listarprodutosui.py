import streamlit as st
from service import Service
from templates.util import k, moeda, mostrar_imagem


class ListarProdutosUI:
    @staticmethod
    def main():
        st.header("Produtos")
        produtos = Service.produto_listar()
        if not produtos:
            st.info("Nenhum produto cadastrado")
            return
        categorias = {c.get_id(): c.get_descricao() for c in Service.categoria_listar()}
        filtro = st.selectbox("Categoria", ["Todas"] + list(categorias.values()), key=k("lp_filtro"))
        if filtro != "Todas":
            produtos = [p for p in produtos if categorias.get(p.get_id_categoria()) == filtro]
        colunas = st.columns(3)
        for n, p in enumerate(produtos):
            with colunas[n % 3]:
                ListarProdutosUI.cartao(p, categorias)

    @staticmethod
    def cartao(p, categorias):
        with st.container(border=True):
            mostrar_imagem(p, 180)
            st.markdown(f"**{p.get_descricao()}**")
            st.caption(categorias.get(p.get_id_categoria(), "—"))
            st.write(moeda(p.get_preco()))
            if p.get_estoque() <= 0:
                st.warning("Esgotado")
                return
            st.caption(f"{p.get_estoque()} em estoque")
            qtd = st.number_input("Quantidade", min_value=1, max_value=p.get_estoque(), value=1,
                                  step=1, key=k("lp_qtd", p.get_id()))
            if st.button("Adicionar ao carrinho", key=k("lp_add", p.get_id())):
                try:
                    Service.carrinho_inserir_produto(st.session_state["usuario_id"], p.get_id(), qtd)
                except ValueError as erro:
                    st.error(str(erro))
                else:
                    st.toast("Produto adicionado ao carrinho")
