# Arquitetura inicial

```text
Streamlit (app.py)
   |
   | pergunta atual, isolada
   v
RAG Pipeline (src/rag_pipeline.py)
   |---- Retriever (R4)
   |       |---- Embeddings (R1)
   |       |---- Vector Store / Pinecone (R3)
   |
   |---- Generator / Gemini (R5)
   |
   |---- Evaluator / Ragas (R6)

Ingestão PDF (src/document_loader.py)
   |
   v
Chunking (R2) -> Embeddings -> Pinecone
```

A interface conserva mensagens em `st.session_state` apenas para renderização. A função do pipeline recebe uma única pergunta por execução, sem parâmetro de histórico.
