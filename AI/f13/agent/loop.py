# file: f13/agent/loop.py

import time
from pathlib import Path
from typing import Any, Dict

from agent.brain import AgentBrain
from agent.events import EventBus
from agent.state import AgentState
from config.loader import load_yaml
from llm.client import LLMClient
from llm.embeddings import EmbeddingClient
from memory.retrieval import MemoryRetriever
from memory.store import MemoryStore
from tools.dispatcher import ToolDispatcher
from tools.registry import ToolRegistry


class AgentLoop:
    """
    Persistent loop that drives the agent:
    - collects events
    - queries brain
    - executes actions
    - updates memory and state
    """

    def __init__(self, config: dict) -> None:
        self.config = config
        self.state = AgentState()
        self.event_bus = EventBus()

        # Initialize subsystems
        self.llm_client = LLMClient(config=config.get("llm", {}))
        self.embedding_client = EmbeddingClient(config=config.get("embeddings", {}))
        self.memory_store = MemoryStore(config=config.get("memory", {}))
        self.memory_retriever = MemoryRetriever(
            store=self.memory_store,
            embedding_client=self.embedding_client,
            config=config.get("memory", {}),
        )

        self.tool_registry = ToolRegistry(config=config.get("tools", {}))
        self.tool_dispatcher = ToolDispatcher(self.tool_registry)

        prompts_dir = str(Path(__file__).resolve().parent / "prompts")
        capability_map_yaml = load_yaml(Path(__file__).resolve().parents[1] / "config" / "capability_map.yaml")

        self.brain = AgentBrain(
            llm_client=self.llm_client,
            tool_registry=self.tool_registry,
            memory_retriever=self.memory_retriever,
            prompts_dir=prompts_dir,
            config=config,
        )

        self.tick_interval = float(config.get("agent", {}).get("tick_interval_seconds", 1.0))

    def run(self) -> None:
        """
        Main loop. Runs until interrupted.
        """
        while True:
            # 1. Drain events (future use)
            _events = self.event_bus.drain()

            # 2. Ask brain what to do
            decision = self.brain.decide_next_action(self.state)

            # 3. Execute actions
            for action in decision.actions:
                self.tool_dispatcher.dispatch(action.tool, action.args)

            # 4. Update state (placeholder)
            if decision.new_goal:
                self.state.current_goal = decision.new_goal

            time.sleep(self.tick_interval)