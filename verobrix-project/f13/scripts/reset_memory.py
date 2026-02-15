# file: f13/scripts/reset_memory.py

from memory.store import MemoryStore


def main() -&gt; None:
    store = MemoryStore(config={"db_path": "data/memory.db"})
    store.conn.execute("DELETE FROM memories")
    store.conn.commit()
    print("Memory cleared.")


if __name__ == "__main__":
    main()
