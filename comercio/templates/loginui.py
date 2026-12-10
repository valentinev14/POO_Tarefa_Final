import streamlit as st
from service import Service


class LoginUI:
    @staticmethod
    def main():
        st.header("Entrar no Sistema")
        email = st.text_input("Informe o e-mail", key="login_email")
        senha = st.text_input("Informe a senha", type="password", key="login_senha")
        if st.button("Entrar", key="login_btn"):
            usuario = Service.usuario_autenticar(email, senha)
            if usuario is None:
                st.error("E-mail ou senha inválidos")
            else:
                st.session_state["usuario_id"] = usuario["id"]
                st.session_state["usuario_nome"] = usuario["nome"]
                st.session_state["usuario_perfil"] = usuario["perfil"]
                st.rerun()
