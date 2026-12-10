import streamlit as st
from service import Service
from templates.util import k, sucesso


class PerfilClienteUI:
    @staticmethod
    def main():
        st.header("Meus Dados")
        id = st.session_state["usuario_id"]
        op = Service.cliente_listar_id(id)
        if op is None:
            st.error("Cadastro não encontrado")
            return
        nome = st.text_input("Nome", op.get_nome(), key=k("pc_nome", id))
        email = st.text_input("E-mail", op.get_email(), key=k("pc_email", id))
        fone = st.text_input("Fone", op.get_fone(), key=k("pc_fone", id))
        senha = st.text_input("Senha", op.get_senha(), type="password", key=k("pc_senha", id))
        if st.button("Atualizar", key=k("pc_btn", id)):
            try:
                Service.cliente_atualizar(id, nome, email, fone, senha)
            except ValueError as erro:
                st.error(str(erro))
            else:
                st.session_state["usuario_nome"] = nome.strip()
                sucesso("Dados atualizados com sucesso")
