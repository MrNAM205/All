# file: f13/llm/client.py

from typing import Any, Dict


class LLMClient:
    """
    Thin wrapper around a local LLM provider (e.g., Ollama, llama.cpp).
    """

    def __init__(self, config: dict) -> None:
        self.config = config
        self.model_name = config.get("model_name", "unknown-model")

    def generate(self, prompt: str, **kwargs: Any) -> str:
        """
        Call the underlying LLM and return the generated text.
        Implement provider-specific logic here.
        """
        # Placeholder implementation
        return f"[LLM({self.model_name}) placeholder response to prompt length {len(prompt)}]"