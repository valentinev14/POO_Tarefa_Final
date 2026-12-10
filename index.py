import streamlit as st

st.set_page_config(page_title="Comércio Eletrônico", layout="wide")

from service import Service
from templates.loginui import LoginUI
from templates.abrircontaui import AbrirContaUI
from templates.perfilclienteui import PerfilClienteUI
from templates.perfilentregadorui import PerfilEntregadorUI
from templates.manterclienteui import ManterClienteUI
from templates.mantercategoriaui import ManterCategoriaUI
from templates.manterprodutoui import ManterProdutoUI
from templates.manterentregadorui import ManterEntregadorUI
from templates.reajustarprecoui import ReajustarPrecoUI
from templates.distribuirentregaui import DistribuirEntregaUI
from templates.listarvendasui import ListarVendasUI
from templates.painelui import PainelUI
from templates.listarprodutosui import ListarProdutosUI
from templates.visualizarcarrinhoui import VisualizarCarrinhoUI
from templates.listarcomprasui import ListarComprasUI
from templates.minhasentregasui import MinhasEntregasUI


class IndexUI:
    @staticmethod
    def menu_visitante():
        op = st.sidebar.selectbox("Menu", ["Entrar no Sistema", "Abrir Conta"])
        if op == "Entrar no Sistema": LoginUI.main()
        if op == "Abrir Conta": AbrirContaUI.main()

    @staticmethod
    def menu_admin():
        op = st.sidebar.selectbox("Menu", [
            "Cadastro de Clientes", "Cadastro de Categorias", "Cadastro de Produtos",
            "Cadastro de Entregadores", "Reajustar Preços", "Distribuir Entrega",
            "Vendas", "Painel de Indicadores"])
        if op == "Cadastro de Clientes": ManterClienteUI.main()
        if op == "Cadastro de Categorias": ManterCategoriaUI.main()
        if op == "Cadastro de Produtos": ManterProdutoUI.main()
        if op == "Cadastro de Entregadores": ManterEntregadorUI.main()
        if op == "Reajustar Preços": ReajustarPrecoUI.main()
        if op == "Distribuir Entrega": DistribuirEntregaUI.main()
        if op == "Vendas": ListarVendasUI.main()
        if op == "Painel de Indicadores": PainelUI.main()

    @staticmethod
    def menu_cliente():
        op = st.sidebar.selectbox("Menu", ["Produtos", "Meu Carrinho", "Minhas Compras", "Meus Dados"])
        if op == "Produtos": ListarProdutosUI.main()
        if op == "Meu Carrinho": VisualizarCarrinhoUI.main()
        if op == "Minhas Compras": ListarComprasUI.main()
        if op == "Meus Dados": PerfilClienteUI.main()

    @staticmethod
    def menu_entregador():
        op = st.sidebar.selectbox("Menu", ["Minhas Entregas", "Meus Dados"])
        if op == "Minhas Entregas": MinhasEntregasUI.main()
        if op == "Meus Dados": PerfilEntregadorUI.main()

    @staticmethod
    def sair_do_sistema():
        if st.sidebar.button("Sair"):
            for chave in ("usuario_id", "usuario_nome", "usuario_perfil"):
                st.session_state.pop(chave, None)
            st.rerun()

    @staticmethod
    def sidebar():
        if "usuario_id" not in st.session_state:
            IndexUI.menu_visitante()
        else:
            perfil = st.session_state.get("usuario_perfil")
            st.sidebar.write("Bem-vindo(a), " + st.session_state["usuario_nome"])
            if perfil == "admin": IndexUI.menu_admin()
            elif perfil == "entregador": IndexUI.menu_entregador()
            else: IndexUI.menu_cliente()
            IndexUI.sair_do_sistema()

    @staticmethod
    def main():
        Service.cliente_criar_admin()   # garante que o usuário admin existe
        IndexUI.sidebar()


IndexUI.main()
