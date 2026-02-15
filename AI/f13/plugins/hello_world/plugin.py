# file: f13/plugins/hello_world/plugin.py

from typing import Dict


def run() -&gt; Dict[str, str]:
    """
    Simple hello world plugin.
    """
    return {"message": "Hello from F13 plugin system."}
