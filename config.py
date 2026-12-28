"""Configurações centrais do projeto. Não armazene segredos neste arquivo."""
from dataclasses import dataclass
import os

@dataclass(frozen=True)
class Settings:
    app_title: str = "RAG Document Assistant"
    pdf_url: str = "COLE_AQUI_A_URL_RAW_DO_PDF"
    top_k: int = 5
    gemini_model: str = "CONFIGURAR_MODELO_GEMINI"
    pinecone_index_name: str = os.getenv("PINECONE_INDEX_NAME", "rag-document-assistant")

settings = Settings()
