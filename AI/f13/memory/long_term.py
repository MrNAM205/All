# file: f13/memory/long_term.py

from typing import Any, Dict

from .store import MemoryStore


class LongTermMemory:
    """
    Stores facts, knowledge, and preferences.
    """

    def __init__(self, store: MemoryStore) -&gt; None:
        self.store = store

    def add_fact(self, fact: str, metadata: Dict[str, Any]) -&gt; None:
        self.store.add_memory(kind="long_term", content=fact, metadata=metadata)
