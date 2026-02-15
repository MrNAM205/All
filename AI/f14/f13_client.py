from __future__ import annotations
from dataclasses import dataclass
from typing import Optional, Dict, Any
import requests


@dataclass
class F13ClientConfig:
    base_url: str = "http://localhost:5000"
    endpoint: str = "/generate"
    timeout_seconds: int = 15


class F13HttpClient:
    """
    Production-grade HTTP client for the f13 intelligence kernel.

    Assumes f13 exposes an HTTP endpoint like:

        POST /generate
        {
            "prompt": "string",
            "metadata": { ... }   # optional
        }

    And returns:

        {
            "output": "model response",
            ... (other fields ignored)
        }
    """

    def __init__(self, config: Optional[F13ClientConfig] = None):
        self.config = config or F13ClientConfig()

    def generate(self, prompt: str, metadata: Optional[Dict[str, Any]] = None) -> str:
        url = self.config.base_url.rstrip("/") + self.config.endpoint
        payload: Dict[str, Any] = {"prompt": prompt}
        if metadata:
            payload["metadata"] = metadata

        try:
            resp = requests.post(url, json=payload, timeout=self.config.timeout_seconds)
        except requests.RequestException as e:
            # You can route this into your telemetry / alerts
            return f"[f13 error] Failed to reach f13 at {url}: {e}"

        if resp.status_code != 200:
            return f"[f13 error] Non-200 status from f13: {resp.status_code} - {resp.text}"

        try:
            data = resp.json()
        except ValueError:
            return f"[f13 error] Invalid JSON response from f13: {resp.text}"

        # Adjust this key if your f13 API uses a different field name
        output = data.get("output") or data.get("response") or data.get("text")
        if not output:
            return f"[f13 error] Missing 'output' field in f13 response: {data}"

        return output