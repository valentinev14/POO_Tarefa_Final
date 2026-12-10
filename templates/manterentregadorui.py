import pandas as pd
import streamlit as st
from service import Service
from templates.util import k, sucesso


class ManterEntregadorUI:
    @staticmethod
    def main():
        st.header("Cadastro de Entregadores")
        t1, t2, t3, t4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])
        with t1: ManterEntregadorUI.listar()
        with t2: ManterEntregadorUI.inserir()
        with t3: ManterEntregadorUI.atualizar()
        with t4: ManterEntregadorUI.excluir()

    @staticmethod
    def listar():
        entregadores = Service.entregador_listar()
        if not entregadores:
            st.info("Nenhum entregador cadastrado")
            return
        df = pd.DataFrame([{"Id": c.get_id(), "Nome": c.get_nome(), "E-mail": c.get_email(),
                            "Fone": c.get_fone()} for c in entregadores])
        st.dataframe(df, hide_index=True)

    @staticmethod
    def inserir():
        nome = st.text_input("Nome", key=k("me_ins_nome"))
        email = st.text_input("E-mail", key=k("me_ins_email"))
        fone = st.text_input("Fone", key=k("me_ins_fone"))
        senha = st.text_input("Senha", type="password", key=k("me_ins_senha"))
        if st.button("Inserir", key=k("me_ins_btn")):
            try:
                Service.entregador_inserir(nome, email, fone, senha)
            except ValueError as erro:
                st.error(str(erro))
            else:
                sucesso("Entregador inserido com sucesso")

    @staticmethod
    def atualizar():
        entregadores = Service.entregador_listar()
        if not entregadores:
            st.info("Nenhum entregador cadastrado")
            return
        op = st.selectbox("Selecione o entregador", entregadores, key=k("me_upd_sel"))
        i = op.get_id()
        nome = st.text_input("Novo nome", op.get_nome(), key=k("me_upd_nome", i))
        email = st.text_input("Novo e-mail", op.get_email(), key=k("me_upd_email", i))
        fone = st.text_input("Novo fone", op.get_fone(), key=k("me_upd_fone", i))
        senha = st.text_input("Nova senha", op.get_senha(), type="password", key=k("me_upd_senha", i))
        if st.button("Atualizar", key=k("me_upd_btn", i)):
            try:
                Service.entregador_atualizar(i, nome, email, fone, senha)
            except ValueError as erro:
                st.error(str(erro))
            else:
                sucesso("Entregador atualizado com sucesso")

    @staticmethod
    def excluir():
        entregadores = Service.entregador_listar()
        if not entregadores:
            st.info("Nenhum entregador cadastrado")
            return
        op = st.selectbox("Selecione o entregador a excluir", entregadores, key=k("me_del_sel"))
        if st.button("Excluir", key=k("me_del_btn", op.get_id())):
            try:
                Service.entregador_excluir(op.get_id())
            except ValueError as erro:
                st.error(str(erro))
            else:
                sucesso("Entregador excluído com sucesso")
