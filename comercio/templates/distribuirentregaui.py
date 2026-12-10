import streamlit as st
from service import Service
from templates.util import k, sucesso, resumo_venda, nome_cliente, nome_entregador, mostrar_itens


class DistribuirEntregaUI:
    @staticmethod
    def main():
        st.header("Distribuir Entrega")
        pendentes = [v for v in Service.venda_listar()
                     if v.get_situacao() in (Service.REALIZADO, Service.ENVIADO)]
        entregadores = Service.entregador_listar()
        if not pendentes:
            st.info("Nenhum pedido aguardando entrega")
            return
        if not entregadores:
            st.warning("Cadastre entregadores antes de distribuir os pedidos")
            return

        def rotulo(v):
            ent = nome_entregador(v.get_id_entregador())
            return f"{resumo_venda(v)} — {nome_cliente(v.get_id_cliente())} — entregador: {ent}"

        venda = st.selectbox("Pedido", pendentes, format_func=rotulo, key=k("de_pedido"))
        with st.expander("Itens do pedido", expanded=True):
            mostrar_itens(venda.get_id())
        entregador = st.selectbox("Entregador", entregadores, key=k("de_entregador", venda.get_id()))
        if st.button("Distribuir", key=k("de_btn", venda.get_id())):
            try:
                Service.entrega_distribuir(venda.get_id(), entregador.get_id())
            except ValueError as erro:
                st.error(str(erro))
            else:
                sucesso(f"Pedido #{venda.get_id()} enviado ao entregador {entregador.get_nome()}")
