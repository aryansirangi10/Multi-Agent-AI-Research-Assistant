from typing import List


class RAGPipeline:
    """RAG-ready interface for embeddings and retrieval logic."""

    def __init__(self, embedding_model: str = "text-embedding-3-small"):
        self.embedding_model = embedding_model

    def embed(self, text: str) -> List[float]:
        # Placeholder for actual embedding generation with an embedding provider.
        return [float(len(text) % 10), float((len(text) * 3) % 10)]

    def retrieve(self, query: str, top_k: int = 5) -> List[str]:
        return [f"RAG evidence {i + 1} for '{query}'" for i in range(top_k)]
