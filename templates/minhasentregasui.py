import streamlit as st
from service import Service
from templates.util import k, sucesso, resumo_venda, mostrar_itens, nome_cliente


class MinhasEntregasUI:
    @staticmethod
    def main():
        st.header("Minhas Entregas")
        id_entregador = st.session_state["usuario_id"]
        entregas = Service.entrega_listar(id_entregador)
        a_entregar = [v for v in entregas if v.get_situacao() == Service.ENVIADO]
        entregues = [v for v in entregas if v.get_situacao() == Service.ENTREGUE]
        t1, t2 = st.tabs([f"A entregar ({len(a_entregar)})", f"Entregues ({len(entregues)})"])
        with t1:
            if not a_entregar: st.info("Nenhuma entrega pendente")
            for v in a_entregar:
                MinhasEntregasUI.cartao(v, id_entregador, confirmar=True)
        with t2:
            if not entregues: st.info("Nenhuma entrega concluída")
            for v in entregues:
                MinhasEntregasUI.cartao(v, id_entregador, confirmar=False)

    @staticmethod
    def cartao(venda, id_entregador, confirmar):
        cliente = Service.cliente_listar_id(venda.get_id_cliente())
        with st.container(border=True):
            st.markdown(f"**{resumo_venda(venda)}**")
            fone = f" — fone: {cliente.get_fone()}" if cliente and cliente.get_fone() else ""
            st.write(f"Cliente: {nome_cliente(venda.get_id_cliente())}{fone}")
            mostrar_itens(venda.get_id())
            if confirmar and st.button("Confirmar entrega", key=k("me_conf", venda.get_id())):
                try:
                    Service.entrega_confirmar(venda.get_id(), id_entregador)
                except ValueError as erro:
                    st.error(str(erro))
                else:
                    sucesso(f"Entrega do pedido #{venda.get_id()} confirmada")
