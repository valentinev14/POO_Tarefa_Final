import streamlit as st
from service import Service
from templates.util import k, sucesso


class ReajustarPrecoUI:
    @staticmethod
    def main():
        st.header("Reajustar Preços")
        st.write("Informe um percentual positivo (reajuste) ou negativo (promoção). "
                 "Ele será aplicado a todos os produtos cadastrados.")
        percentual = st.number_input("Percentual (%)", value=0.0, step=1.0, format="%.2f",
                                     key=k("rp_perc"))
        if st.button("Reajustar", key=k("rp_btn")):
            try:
                Service.produto_reajustar(percentual)
            except ValueError as erro:
                st.error(str(erro))
            else:
                sucesso(f"Preços reajustados em {percentual:.2f}%")
