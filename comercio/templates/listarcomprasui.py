import streamlit as st
from service import Service
from templates.util import resumo_venda, nome_entregador, mostrar_itens


class ListarComprasUI:
    @staticmethod
    def main():
        st.header("Minhas Compras")
        compras = Service.venda_listar_cliente(st.session_state["usuario_id"])
        if not compras:
            st.info("Você ainda não realizou compras")
            return
        for v in compras:
            with st.expander(resumo_venda(v)):
                st.write(f"Situação: **{v.get_situacao()}**")
                if v.get_id_entregador():
                    st.write(f"Entregador: {nome_entregador(v.get_id_entregador())}")
                st.markdown("**Itens da compra**")
                mostrar_itens(v.get_id())
