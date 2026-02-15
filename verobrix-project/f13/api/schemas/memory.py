# file: f13/api/schemas/memory.py

from pydantic import BaseModel


class MemoryQuery(BaseModel):
    query: str
