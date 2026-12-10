import pandas as pd
import streamlit as st
from service import Service
from templates.util import k, sucesso


class ManterClienteUI:
    @staticmethod
    def main():
        st.header("Cadastro de Clientes")
        t1, t2, t3, t4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])
        with t1: ManterClienteUI.listar()
        with t2: ManterClienteUI.inserir()
        with t3: ManterClienteUI.atualizar()
        with t4: ManterClienteUI.excluir()

    @staticmethod
    def listar():
        clientes = Service.cliente_listar()
        if not clientes:
            st.info("Nenhum cliente cadastrado")
            return
        df = pd.DataFrame([{"Id": c.get_id(), "Nome": c.get_nome(), "E-mail": c.get_email(),
                            "Fone": c.get_fone()} for c in clientes])
        st.dataframe(df, hide_index=True)

    @staticmethod
    def inserir():
        nome = st.text_input("Nome", key=k("mc_ins_nome"))
        email = st.text_input("E-mail", key=k("mc_ins_email"))
        fone = st.text_input("Fone", key=k("mc_ins_fone"))
        senha = st.text_input("Senha", type="password", key=k("mc_ins_senha"))
        if st.button("Inserir", key=k("mc_ins_btn")):
            try:
                Service.cliente_inserir(nome, email, fone, senha)
            except ValueError as erro:
                st.error(str(erro))
            else:
                sucesso("Cliente inserido com sucesso")

    @staticmethod
    def atualizar():
        clientes = Service.cliente_listar()
        if not clientes:
            st.info("Nenhum cliente cadastrado")
            return
        op = st.selectbox("Selecione o cliente", clientes, key=k("mc_upd_sel"))
        i = op.get_id()
        nome = st.text_input("Novo nome", op.get_nome(), key=k("mc_upd_nome", i))
        email = st.text_input("Novo e-mail", op.get_email(), key=k("mc_upd_email", i))
        fone = st.text_input("Novo fone", op.get_fone(), key=k("mc_upd_fone", i))
        senha = st.text_input("Nova senha", op.get_senha(), type="password", key=k("mc_upd_senha", i))
        if st.button("Atualizar", key=k("mc_upd_btn", i)):
            try:
                Service.cliente_atualizar(i, nome, email, fone, senha)
            except ValueError as erro:
                st.error(str(erro))
            else:
                sucesso("Cliente atualizado com sucesso")

    @staticmethod
    def excluir():
        clientes = Service.cliente_listar()
        if not clientes:
            st.info("Nenhum cliente cadastrado")
            return
        op = st.selectbox("Selecione o cliente a excluir", clientes, key=k("mc_del_sel"))
        if st.button("Excluir", key=k("mc_del_btn", op.get_id())):
            try:
                Service.cliente_excluir(op.get_id())
            except ValueError as erro:
                st.error(str(erro))
            else:
                sucesso("Cliente excluído com sucesso")
