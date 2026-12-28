"""R2 — estratégia de segmentação."""
from dataclasses import dataclass

@dataclass
class Chunk:
    chunk_id: str
    text: str
    page: int
    section: str | None = None
    section_title: str | None = None

def split_into_chunks(pages: list[object]) -> list[Chunk]:
    """TODO R2: implementar chunking configurável preservando metadados."""
    raise NotImplementedError("R2 ainda não implementado.")
