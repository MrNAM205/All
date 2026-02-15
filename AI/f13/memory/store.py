# file: f13/memory/store.py

import sqlite3
from pathlib import Path
from typing import Any, Dict, List, Tuple


class MemoryStore:
    """
    SQLite-backed memory store for episodic and long-term memory.
    """

    def __init__(self, config: dict) -> None:
        db_path = config.get("db_path", "data/memory.db")
        Path(db_path).parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(db_path)
        self._init_schema()

    def _init_schema(self) -> None:
        with self.conn:
            self.conn.executescript((Path(__file__).resolve().parent / "schema.sql").read_text(encoding="utf-8"))

    def add_memory(self, kind: str, content: str, metadata: dict) -> None:
        with self.conn:
            self.conn.execute(
                "INSERT INTO memories (kind, content, metadata_json) VALUES (?, ?, ?)",
                (kind, content, str(metadata)),
            )

    def fetch_recent(self, limit: int = 50) -> List[Tuple[Any, ...]]:
        cur = self.conn.cursor()
        cur.execute("SELECT id, kind, content, metadata_json, created_at FROM memories ORDER BY id DESC LIMIT ?", (limit,))
        return cur.fetchall()