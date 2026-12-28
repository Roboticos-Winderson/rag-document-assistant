"""Interface inicial Streamlit. Pipeline RAG ainda não implementado."""
from typing import Any
import streamlit as st
from config import settings

st.set_page_config(page_title=settings.app_title, page_icon="🤖", layout="wide")

def initialize_pipeline() -> dict[str, Any]:
    """Placeholder: será substituído pela inicialização/cache do pipeline RAG."""
    return {"status": "not_implemented", "message": "Pipeline RAG ainda não implementado."}

def process_question(question: str) -> dict[str, Any]:
    """Placeholder de integração. Não chama Gemini, Pinecone ou Ragas."""
    return {
        "answer": (
            "A interface está pronta, mas o pipeline RAG ainda não foi implementado. "
            "Esta versão não consulta o documento nem chama serviços externos."
        ),
        "references": [],
        "metrics": {},
        "retrieved_chunks": [],
    }

st.title("🤖 RAG Document Assistant")
st.caption("Assistente conversacional sobre o capítulo Introdução à Robótica Industrial")

with st.sidebar:
    st.subheader("Documento-base")
    st.write("Introdução à Robótica Industrial")
    st.caption("URL configurada em `config.py`")
    st.code(settings.pdf_url, language="text")
    st.info("A ingestão e a indexação serão implementadas na Fase 1.")
    if st.button("Limpar conversa", use_container_width=True):
        st.session_state["visual_messages"] = []
        st.rerun()

if "visual_messages" not in st.session_state:
    st.session_state["visual_messages"] = []

with st.expander("Estado do projeto", expanded=True):
    st.warning("Versão bootstrap: interface funcional com placeholders. R1–R6 ainda não implementados.")
    st.write("Próximo passo: validar a ingestão do PDF e iniciar R1–R2.")

for message in st.session_state["visual_messages"]:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Faça uma pergunta sobre o documento...")
if question:
    st.session_state["visual_messages"].append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Preparando resposta..."):
            # Importante: apenas a pergunta atual é passada à função.
            # O histórico visual NÃO é encaminhado ao pipeline/LLM.
            result = process_question(question)
        st.markdown(result["answer"])

    st.session_state["visual_messages"].append(
        {"role": "assistant", "content": result["answer"]}
    )
