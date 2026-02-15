# file: f13/ui/cockpit_bridge.py

from typing import Any, Dict


class CockpitBridge:
    """
    Adapter between the F13 agent and your cockpit UI.
    """

    def __init__(self, context: Dict[str, Any]) -&gt; None:
        self.context = context

    def get_status_snapshot(self) -&gt; Dict[str, Any]:
        state = self.context.get("agent_state")
        return {
            "current_goal": getattr(state, "current_goal", None),
        }
