import os
from dotenv import load_dotenv
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_groq import ChatGroq

load_dotenv()

# 1. Função para extrair texto do PDF enviado pelo Streamlit
def processar_documento(arquivo_pdf):
    leitor = PdfReader(arquivo_pdf)
    texto_extraido = ""
    for pagina in leitor.pages:
        texto_extraido += pagina.extract_text() + "\n"
    
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    fatias = splitter.split_text(texto_extraido)
    
    modelo_nome = "sentence-transformers/all-MiniLM-L6-v2"
    embeddings = HuggingFaceEmbeddings(model_name=modelo_nome)
    
    # Criamos o banco em memória para o Streamlit ser mais rápido no teste
    vector_store = Chroma.from_texts(texts=fatias, embedding=embeddings)
    return vector_store

# 2. Função para consultar a Groq
def buscar_resposta(vector_store, pergunta):
    docs = vector_store.similarity_search(pergunta, k=3)
    contexto = "\n\n".join([doc.page_content for doc in docs])
    
    chave_api = os.getenv("GROQ_API_KEY")
    llm = ChatGroq(model_name="llama-3.1-8b-instant", groq_api_key=chave_api)
    
    prompt_sistema = f"""
    Você é um acadêmico especialista. Use o contexto abaixo para responder em PORTUGUÊS.
    Responda apenas com base no contexto. Se a resposta não estiver no contexto, diga que não encontrou essa informação no documento.
    CONTEXTO: {contexto}
    PERGUNTA: {pergunta}
    """
    
    resposta = llm.invoke(prompt_sistema)
    return resposta.content
