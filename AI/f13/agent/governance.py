# file: f13/agent/governance.py

from dataclasses import dataclass
from typing import Any, Dict


@dataclass
class CapabilityMap:
    """
    Represents which capabilities/tools are enabled and how they are constrained.
    """
    raw: Dict[str, Any]

    def is_enabled(self, capability: str) -&gt; bool:
        entry = self.raw.get("capabilities", {}).get(capability, {})
        return bool(entry.get("enabled", False))


def build_capability_map(config: Dict[str, Any], capability_yaml: Dict[str, Any]) -&gt; CapabilityMap:
    """
    Build a capability map from config and capability_map.yaml.
    """
    # For now, just wrap the YAML; later you can merge with config.
    return CapabilityMap(raw=capability_yaml)
