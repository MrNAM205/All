# file: f13/memory/working.py

from typing import List


class WorkingMemory:
    """
    In-memory short-term working memory for the current context.
    """

    def __init__(self) -&gt; None:
        self._items: List[str] = []

    def add(self, item: str) -&gt; None:
        self._items.append(item)

    def get_all(self) -&gt; List[str]:
        return list(self._items)

    def clear(self) -&gt; None:
        self._items.clear()
