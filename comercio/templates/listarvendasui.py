import streamlit as st
from service import Service
from templates.util import k, resumo_venda, nome_cliente, nome_entregador, mostrar_itens


class ListarVendasUI:
    @staticmethod
    def main():
        st.header("Vendas")
        filtro = st.selectbox("Situação", ["Todas"] + Service.situacoes(), key=k("lv_filtro"))
        vendas = [v for v in Service.venda_listar() if filtro == "Todas" or v.get_situacao() == filtro]
        if not vendas:
            st.info("Nenhuma venda encontrada")
            return
        for v in vendas:
            with st.expander(resumo_venda(v)):
                st.write(f"Cliente: {nome_cliente(v.get_id_cliente())}")
                st.write(f"Situação da entrega: **{v.get_situacao()}**")
                st.write(f"Entregador: {nome_entregador(v.get_id_entregador())}")
                mostrar_itens(v.get_id())
