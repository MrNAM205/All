# file: f13/scripts/benchmark_llm.py

import time

from config.loader import load_config
from llm.client import LLMClient


def main() -&gt; None:
    config = load_config()
    client = LLMClient(config=config.get("llm", {}))
    prompt = "You are a local autonomous agent. Say one sentence about your purpose."
    t0 = time.time()
    out = client.generate(prompt)
    dt = time.time() - t0
    print(f"Response in {dt:.2f}s:
{out}")


if __name__ == "__main__":
    main()
