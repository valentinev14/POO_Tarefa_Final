import streamlit as st
from service import Service
from templates.util import k, sucesso


class AbrirContaUI:
    @staticmethod
    def main():
        st.header("Abrir Conta no Sistema")
        tipo = st.radio("Tipo de conta", ["Cliente", "Entregador"], horizontal=True, key=k("ac_tipo"))
        nome = st.text_input("Informe o nome", key=k("ac_nome"))
        email = st.text_input("Informe o e-mail", key=k("ac_email"))
        fone = st.text_input("Informe o fone", key=k("ac_fone"))
        senha = st.text_input("Informe a senha", type="password", key=k("ac_senha"))
        if st.button("Criar conta", key=k("ac_btn")):
            try:
                Service.abrir_conta(tipo, nome, email, fone, senha)
            except ValueError as erro:
                st.error(str(erro))
            else:
                sucesso("Conta criada com sucesso! Entre no sistema pelo menu.")
