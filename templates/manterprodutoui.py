import streamlit as st
from service import Service
from templates.util import k, sucesso, moeda, mostrar_imagem

TIPOS_IMAGEM = ["png", "jpg", "jpeg", "gif", "webp"]


class ManterProdutoUI:
    @staticmethod
    def main():
        st.header("Cadastro de Produtos")
        t1, t2, t3, t4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])
        with t1: ManterProdutoUI.listar()
        with t2: ManterProdutoUI.inserir()
        with t3: ManterProdutoUI.atualizar()
        with t4: ManterProdutoUI.excluir()

    @staticmethod
    def _categoria(id_categoria):
        c = Service.categoria_listar_id(id_categoria)
        return c.get_descricao() if c else "—"

    @staticmethod
    def listar():
        produtos = Service.produto_listar()
        if not produtos:
            st.info("Nenhum produto cadastrado")
            return
        for p in produtos:
            with st.container(border=True):
                col1, col2 = st.columns([1, 4])
                with col1: mostrar_imagem(p, 110)
                with col2:
                    st.markdown(f"**{p.get_descricao()}** (id {p.get_id()})")
                    st.write(f"Categoria: {ManterProdutoUI._categoria(p.get_id_categoria())}")
                    st.write(f"Preço: {moeda(p.get_preco())} — Estoque: {p.get_estoque()}")

    @staticmethod
    def inserir():
        categorias = Service.categoria_listar()
        if not categorias:
            st.warning("Cadastre ao menos uma categoria antes de inserir produtos")
            return
        descricao = st.text_input("Descrição", key=k("mp_ins_desc"))
        preco = st.number_input("Preço (R$)", min_value=0.0, step=0.5, format="%.2f", key=k("mp_ins_preco"))
        estoque = st.number_input("Estoque", min_value=0, step=1, key=k("mp_ins_est"))
        categoria = st.selectbox("Categoria", categorias, key=k("mp_ins_cat"))
        arquivo = st.file_uploader("Imagem do produto", type=TIPOS_IMAGEM, key=k("mp_ins_img"))
        if arquivo is not None: st.image(arquivo, width=150)
        if st.button("Inserir", key=k("mp_ins_btn")):
            try:
                Service.produto_inserir(descricao, preco, estoque, categoria.get_id(),
                                        arquivo.getvalue() if arquivo else None,
                                        arquivo.name if arquivo else None)
            except ValueError as erro:
                st.error(str(erro))
            else:
                sucesso("Produto inserido com sucesso")

    @staticmethod
    def atualizar():
        produtos = Service.produto_listar()
        categorias = Service.categoria_listar()
        if not produtos:
            st.info("Nenhum produto cadastrado")
            return
        op = st.selectbox("Selecione o produto", produtos, key=k("mp_upd_sel"))
        i = op.get_id()
        descricao = st.text_input("Nova descrição", op.get_descricao(), key=k("mp_upd_desc", i))
        preco = st.number_input("Novo preço (R$)", min_value=0.0, value=float(op.get_preco()),
                                step=0.5, format="%.2f", key=k("mp_upd_preco", i))
        estoque = st.number_input("Novo estoque", min_value=0, value=int(op.get_estoque()),
                                  step=1, key=k("mp_upd_est", i))
        idx = next((n for n, c in enumerate(categorias) if c.get_id() == op.get_id_categoria()), 0)
        categoria = st.selectbox("Categoria", categorias, index=idx, key=k("mp_upd_cat", i))
        st.write("Imagem atual:")
        mostrar_imagem(op, 150)
        arquivo = st.file_uploader("Nova imagem (opcional)", type=TIPOS_IMAGEM, key=k("mp_upd_img", i))
        remover = st.checkbox("Remover imagem atual", key=k("mp_upd_rem", i))
        if st.button("Atualizar", key=k("mp_upd_btn", i)):
            try:
                Service.produto_atualizar(i, descricao, preco, estoque, categoria.get_id(),
                                          arquivo.getvalue() if arquivo else None,
                                          arquivo.name if arquivo else None, remover)
            except ValueError as erro:
                st.error(str(erro))
            else:
                sucesso("Produto atualizado com sucesso")

    @staticmethod
    def excluir():
        produtos = Service.produto_listar()
        if not produtos:
            st.info("Nenhum produto cadastrado")
            return
        op = st.selectbox("Selecione o produto a excluir", produtos, key=k("mp_del_sel"))
        if st.button("Excluir", key=k("mp_del_btn", op.get_id())):
            try:
                Service.produto_excluir(op.get_id())
            except ValueError as erro:
                st.error(str(erro))
            else:
                sucesso("Produto excluído com sucesso")
