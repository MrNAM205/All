# file: f13/plugins/file_intel/plugin.py

from pathlib import Path
from typing import Any, Dict, List


def scan_directory(path: str) -&gt; Dict[str, Any]:
    """
    Placeholder file intelligence plugin: list files in a directory.
    """
    p = Path(path)
    if not p.exists():
        return {"error": f"Path does not exist: {path}"}
    files: List[str] = [str(child) for child in p.iterdir()]
    return {"files": files}
