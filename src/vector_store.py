"""R3 — adaptador do banco vetorial Pinecone."""

class VectorStore:
    def upsert(self, chunks: list[object], vectors: list[list[float]]) -> None:
        """TODO R3: persistir vetores e metadados."""
        raise NotImplementedError("R3 ainda não implementado.")

    def search(self, query_vector: list[float], top_k: int) -> list[dict]:
        """TODO R3/R4: consultar índice vetorial."""
        raise NotImplementedError("R3/R4 ainda não implementados.")
