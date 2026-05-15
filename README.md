# 🔍 RAG Document Analyzer + Interface Streamlit

Este projeto implementa um sistema de **Retrieval-Augmented Generation (RAG)** que permite transformar documentos PDF estáticos em fontes de conhecimento dinâmicas. Através de uma interface de chat, o usuário pode interagir com documentos técnicos complexos e obter respostas precisas em português.

## 🚀 Diferencial: Interface Web MVP
O projeto evoluiu de um script de linha de comando para uma aplicação web completa utilizando **Streamlit**. Agora, o usuário pode fazer o upload de qualquer PDF e iniciar uma análise semântica imediata, com gerenciamento de estado de sessão para garantir performance.

## 🧠 Arquitetura do Sistema
O software foi desenvolvido seguindo as melhores práticas de modularização e separação de responsabilidades (Lógica vs. Interface):

1.  **Ingestão:** Extração de texto bruto de arquivos PDF via `PyPDF`.
2.  **Processamento (Chunking):** Divisão do texto em fragmentos menores com `RecursiveCharacterTextSplitter` para otimizar o contexto.
3.  **Vetorização (Embeddings):** Conversão de texto em vetores matemáticos usando o modelo `all-MiniLM-L6-v2` da HuggingFace.
4.  **Recuperação (Retrieval):** Busca por similaridade de cosseno no banco vetorial `ChromaDB` para localizar os trechos mais relevantes.
5.  **Geração:** Síntese da resposta final utilizando o modelo **Llama 3.1 8B** via API da Groq.



## 🛠️ Tecnologias Utilizadas
- **Linguagem:** Python 3.11+
- **Orquestração de IA:** LangChain
- **Interface de Usuário:** Streamlit
- **Banco de Dados:** ChromaDB (Vector Store)
- **Modelos de IA:** HuggingFace (Embeddings) e Llama 3.1 (LLM)

## ⚙️ Configuração e Instalação

1. Clonar o Repositório
git clone [https://github.com/JohnnyPnds/Analisador-de-Documentos-com-IA](https://github.com/JohnnyPnds/Analisador-de-Documentos-com-IA)
cd rag-document-analyzer
2. Variáveis de Ambiente
Crie um arquivo .env na raiz do projeto e adicione sua chave da Groq:

Plaintext
GROQ_API_KEY=sua_chave_aqui
3. Instalar Dependências
pip install -r requirements.txt
4. Executar a Aplicação
Para rodar a interface web:

streamlit run app.py
Desenvolvido por João Vitor Paro Nunes dos Santos Estudante de Ciência da Computação @ Universidade Presbiteriana Mackenzie