# file: f13/agent/decision.py

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional


@dataclass
class ToolAction:
    """
    Represents a single tool invocation requested by the agent.
    """
    tool: str
    args: Dict[str, Any] = field(default_factory=dict)


@dataclass
class AgentDecision:
    """
    Represents the result of a planning step:
    internal thought, actions, and optional goal updates.
    """
    thought: str
    actions: List[ToolAction] = field(default_factory=list)
    new_goal: Optional[str] = None
    subgoals: List[str] = field(default_factory=list)
