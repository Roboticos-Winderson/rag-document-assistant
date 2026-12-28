"""R1 — adaptador de embeddings."""

class EmbeddingProvider:
    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        """TODO R1: gerar embeddings para documentos."""
        raise NotImplementedError("R1 ainda não implementado.")

    def embed_query(self, text: str) -> list[float]:
        """TODO R1: gerar embedding da consulta."""
        raise NotImplementedError("R1 ainda não implementado.")
