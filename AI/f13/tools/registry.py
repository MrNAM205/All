# file: f13/tools/registry.py

from dataclasses import dataclass
from typing import Any, Callable, Dict


@dataclass
class ToolDefinition:
    name: str
    description: str
    func: Callable[..., Any]


class ToolRegistry:
    """
    Registry of all tools available to the agent.
    """

    def __init__(self, config: dict) -> None:
        self.config = config
        self._tools: dict = {}

        # Registration happens here
        from .shell import run_shell
        from .filesystem import read_file, write_file
        from .http import http_request
        from .system import system_info

        self.register("shell.run", "Execute a shell command.", run_shell)
        self.register("fs.read_file", "Read a file from disk.", read_file)
        self.register("fs.write_file", "Write a file to disk.", write_file)
        self.register("http.request", "Make an HTTP request.", http_request)
        self.register("system.info", "Get basic system info.", system_info)

    def register(self, name: str, description: str, func: Callable[..., Any]) -> None:
        self._tools[name] = ToolDefinition(name=name, description=description, func=func)

    def get(self, name: str) -> ToolDefinition:
        return self._tools[name]

    def list_tools(self) -> dict:
        return dict(self._tools)