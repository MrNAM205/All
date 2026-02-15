# file: f13/tools/dispatcher.py

from typing import Any, Dict

from .registry import ToolRegistry


class ToolDispatcher:
    """
    Executes tool calls on behalf of the agent.
    """

    def __init__(self, registry: ToolRegistry) -> None:
        self.registry = registry

    def dispatch(self, tool_name: str, args: dict) -> Any:
        tool_def = self.registry.get(tool_name)
        return tool_def.func(**args)