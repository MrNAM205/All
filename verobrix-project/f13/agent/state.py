# file: f13/agent/state.py

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional


@dataclass
class AgentState:
    """
    Represents the current state of the agent:
    goals, working memory, history, and metadata.
    """
    current_goal: Optional[str] = None
    working_memory: List[str] = field(default_factory=list)
    history: List[Dict[str, Any]] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)
