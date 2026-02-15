# file: f13/api/schemas/tools.py

from typing import Any, Dict

from pydantic import BaseModel


class ToolCall(BaseModel):
    tool: str
    args: Dict[str, Any] = {}
