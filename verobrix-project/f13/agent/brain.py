# file: f13/agent/brain.py

from typing import Any, Dict

from agent.decision import AgentDecision, ToolAction
from agent.state import AgentState
from llm.client import LLMClient
from memory.retrieval import MemoryRetriever
from tools.registry import ToolRegistry


class AgentBrain:
    """
    LLM-driven planning and decision engine.
    """

    def __init__(
        self,
        llm_client: LLMClient,
        tool_registry: ToolRegistry,
        memory_retriever: MemoryRetriever,
        prompts_dir: str,
        config: dict,
    ) -> None:
        self.llm_client = llm_client
        self.tool_registry = tool_registry
        self.memory_retriever = memory_retriever
        self.prompts_dir = prompts_dir
        self.config = config

    def decide_next_action(self, state: AgentState) -> AgentDecision:
        """
        Use the LLM to decide what to do next given the current state.
        This is where you'll implement prompt construction and parsing.
        """
        # Placeholder: no-op decision
        return AgentDecision(
            thought="No-op placeholder decision.",
            actions=[ToolAction(tool="plugins.interactive_shell.run", args={})],
        )