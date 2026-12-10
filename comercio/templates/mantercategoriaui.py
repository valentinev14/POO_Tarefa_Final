import pandas as pd
import streamlit as st
from service import Service
from templates.util import k, sucesso


class ManterCategoriaUI:
    @staticmethod
    def main():
        st.header("Cadastro de Categorias")
        t1, t2, t3, t4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])
        with t1: ManterCategoriaUI.listar()
        with t2: ManterCategoriaUI.inserir()
        with t3: ManterCategoriaUI.atualizar()
        with t4: ManterCategoriaUI.excluir()

    @staticmethod
    def listar():
        categorias = Service.categoria_listar()
        if not categorias:
            st.info("Nenhuma categoria cadastrada")
            return
        df = pd.DataFrame([{"Id": c.get_id(), "Descrição": c.get_descricao()} for c in categorias])
        st.dataframe(df, hide_index=True)

    @staticmethod
    def inserir():
        descricao = st.text_input("Descrição", key=k("mcat_ins_desc"))
        if st.button("Inserir", key=k("mcat_ins_btn")):
            try:
                Service.categoria_inserir(descricao)
            except ValueError as erro:
                st.error(str(erro))
            else:
                sucesso("Categoria inserida com sucesso")

    @staticmethod
    def atualizar():
        categorias = Service.categoria_listar()
        if not categorias:
            st.info("Nenhuma categoria cadastrada")
            return
        op = st.selectbox("Selecione a categoria", categorias, key=k("mcat_upd_sel"))
        descricao = st.text_input("Nova descrição", op.get_descricao(), key=k("mcat_upd_desc", op.get_id()))
        if st.button("Atualizar", key=k("mcat_upd_btn", op.get_id())):
            try:
                Service.categoria_atualizar(op.get_id(), descricao)
            except ValueError as erro:
                st.error(str(erro))
            else:
                sucesso("Categoria atualizada com sucesso")

    @staticmethod
    def excluir():
        categorias = Service.categoria_listar()
        if not categorias:
            st.info("Nenhuma categoria cadastrada")
            return
        op = st.selectbox("Selecione a categoria a excluir", categorias, key=k("mcat_del_sel"))
        if st.button("Excluir", key=k("mcat_del_btn", op.get_id())):
            try:
                Service.categoria_excluir(op.get_id())
            except ValueError as erro:
                st.error(str(erro))
            else:
                sucesso("Categoria excluída com sucesso")
