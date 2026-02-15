# file: f13/llm/embeddings.py

from typing import Any, Dict, List


class EmbeddingClient:
    """
    Local embedding model wrapper.
    """

    def __init__(self, config: dict) -> None:
        self.config = config
        self.model_name = config.get("model_name", "unknown-embedding-model")

    def embed(self, texts: List[str]) -> List[List[float]]:
        """
        Return embeddings for a list of texts.
        """
        # Placeholder: return zero vectors
        return [[0.0] * 10 for _ in texts]