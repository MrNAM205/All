# file: f13/memory/episodic.py

from typing import Any, Dict

from .store import MemoryStore


class EpisodicMemory:
    """
    Stores events, actions, and results as episodic memories.
    """

    def __init__(self, store: MemoryStore) -&gt; None:
        self.store = store

    def record_event(self, description: str, metadata: Dict[str, Any]) -&gt; None:
        self.store.add_memory(kind="episodic", content=description, metadata=metadata)
