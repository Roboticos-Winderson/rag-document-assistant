"""R1? Não: ingestão do documento (etapa anterior aos requisitos R1–R6)."""
from dataclasses import dataclass

@dataclass
class PageText:
    page_number: int
    text: str

def load_pdf_from_url(pdf_url: str) -> list[PageText]:
    """TODO F1: baixar, validar e extrair texto por página. Ainda não implementado."""
    raise NotImplementedError("Implementar na Fase 1 após validar a URL e a extração.")
