import streamlit as st
from analyze_document import processar_documento, buscar_resposta

st.set_page_config(page_title="Buscador IA Mackenzie", page_icon="🔍")

st.title("🔍 Analisador de Documentos IA")
st.markdown("---")

# Upload do arquivo
arquivo = st.file_uploader("Suba o documento PDF aqui", type="pdf")

if arquivo:
    # Usamos o 'session_state' para o Streamlit não processar o PDF toda hora que você digitar
    if 'vetores' not in st.session_state:
        with st.spinner("Processando PDF e criando banco vetorial..."):
            st.session_state.vetores = processar_documento(arquivo)
            st.success("Documento pronto para análise!")

    pergunta = st.text_input("O que você deseja saber sobre este documento?")

    if pergunta:
        with st.spinner("Consultando a IA Groq..."):
            resposta = buscar_resposta(st.session_state.vetores, pergunta)
            st.markdown("### 🤖 Resposta da IA:")
            st.write(resposta)
else:
    st.info("Por favor, faça o upload de um PDF para começar.")