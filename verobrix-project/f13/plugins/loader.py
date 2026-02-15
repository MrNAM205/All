# file: f13/plugins/loader.py

from dataclasses import dataclass
from importlib import import_module
from pathlib import Path
from typing import Any, Callable, Dict, List


@dataclass
class Plugin:
    name: str
    module: Any
    manifest: Dict[str, Any]


class PluginLoader:
    """
    Discovers and loads plugins from the plugins directory.
    """

    def __init__(self, base_dir: Path | None = None) -&gt; None:
        self.base_dir = base_dir or Path(__file__).resolve().parent
        self.plugins: Dict[str, Plugin] = {}

    def discover(self) -&gt; None:
        for child in self.base_dir.iterdir():
            if child.is_dir() and (child / "plugin.py").exists():
                manifest_path = child / "plugin.json"
                manifest = {}
                if manifest_path.exists():
                    import json

                    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
                module_name = f"plugins.{child.name}.plugin"
                module = import_module(module_name)
                self.plugins[child.name] = Plugin(
                    name=child.name,
                    module=module,
                    manifest=manifest,
                )

    def get_plugin_callable(self, plugin_name: str, func_name: str = "run") -&gt; Callable[..., Any]:
        plugin = self.plugins[plugin_name]
        return getattr(plugin.module, func_name)
