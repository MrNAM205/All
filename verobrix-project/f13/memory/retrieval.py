# file: f13/memory/retrieval.py

from typing import Any, Dict, List

from llm.embeddings import EmbeddingClient
from .store import MemoryStore


class MemoryRetriever:
    """
    Uses embeddings + store to retrieve relevant memories.
    """

    def __init__(self, store: MemoryStore, embedding_client: EmbeddingClient, config: dict) -> None:
        self.store = store
        self.embedding_client = embedding_client
        self.top_k = int(config.get("top_k_retrieval", 8))

    def retrieve(self, query: str) -> List[dict]:
        """
        Retrieve top-k relevant memories for a query.
        Placeholder: returns recent memories without real similarity.
        """
        rows = self.store.fetch_recent(limit=self.top_k)
        return [
            {"id": r[0], "kind": r[1], "content": r[2], "metadata_json": r[3], "created_at": r[4]}
            for r in rows
        ]