import pandas as pd
import streamlit as st
from service import Service
from templates.util import moeda


class PainelUI:
    """Nova funcionalidade (admin): painel de indicadores gerenciais."""

    @staticmethod
    def main():
        st.header("Painel de Indicadores")
        ind = Service.indicadores()
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Vendas realizadas", ind["total_vendas"])
        c2.metric("Faturamento", moeda(ind["faturamento"]))
        c3.metric("Ticket médio", moeda(ind["ticket_medio"]))
        c4.metric("Clientes / Entregadores", f"{ind['clientes']} / {ind['entregadores']}")

        st.subheader("Pedidos por situação")
        sit = ind["por_situacao"]
        st.bar_chart(pd.DataFrame({"Pedidos": list(sit.values())}, index=list(sit.keys())))

        st.subheader("Produtos mais vendidos")
        if ind["ranking"]: st.dataframe(pd.DataFrame(ind["ranking"]), hide_index=True)
        else: st.info("Ainda não há vendas")

        st.subheader("Estoque baixo (5 unidades ou menos)")
        if ind["estoque_baixo"]:
            df = pd.DataFrame([{"Produto": p.get_descricao(), "Estoque": p.get_estoque()}
                               for p in ind["estoque_baixo"]])
            st.dataframe(df, hide_index=True)
        else:
            st.success("Nenhum produto com estoque baixo")
