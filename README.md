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

## ⚙️ Como executar

1. Clone o repositório:

```bash
git clone https://github.com/JohnnyPnds/Analisador-de-Documentos-com-IA.git
cd Analisador-de-Documentos-com-IA
```

2. Crie um arquivo `.env` na raiz do projeto com a sua chave da Groq:

```
GROQ_API_KEY=sua_chave_aqui
```

3. Instale as dependências:

```bash
pip install -r requirements.txt
```

4. Execute a interface web:

```bash
streamlit run app.py
```

## 📌 Status

Projeto de estudo desenvolvido em maio de 2026 para aprender na prática a arquitetura RAG. Quando o documento não contém a informação pedida, o modelo é instruído a dizer isso em vez de inventar uma resposta.

---

Desenvolvido por **João Vitor Paro Nunes dos Santos**, estudante de Ciência da Computação na Universidade Presbiteriana Mackenzie · [LinkedIn](https://www.linkedin.com/in/joaov-paro)
