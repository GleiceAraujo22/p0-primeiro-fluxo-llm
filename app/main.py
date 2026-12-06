import logging

import streamlit as st

from app.llm_client import classify_request


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
)


st.set_page_config(
    page_title="Assistente de Triagem",
    page_icon="📋",
    layout="centered",
)

st.title("Assistente de Triagem Administrativa e Financeira")

st.write(
    "Insira uma solicitação administrativa ou financeira "
    "para receber uma análise e uma sugestão de encaminhamento."
)

user_message = st.text_area(
    "Descreva a solicitação:",
    placeholder="Ex.: Preciso solicitar o reembolso de uma viagem...",
    height=150,
)

if st.button("Analisar solicitação"):
    if not user_message.strip():
        st.warning("Digite uma solicitação antes de continuar.")
    else:
        with st.spinner("Analisando solicitação..."):
            try:
                result = classify_request(user_message)

                st.subheader("Resultado da triagem")
                st.write(result)

            except (ValueError, RuntimeError) as error:
                st.error(str(error))

            except Exception:
                st.error(
                    "Ocorreu um erro inesperado ao processar a solicitação. "
                    "Tente novamente mais tarde."
                )