# file: f13/tools/filesystem.py

from pathlib import Path
from typing import Any, Dict


def read_file(path: str, encoding: str = "utf-8") -&gt; Dict[str, Any]:
    try:
        content = Path(path).read_text(encoding=encoding)
        return {"content": content}
    except Exception as e:
        return {"error": str(e)}


def write_file(path: str, content: str, encoding: str = "utf-8") -&gt; Dict[str, Any]:
    try:
        p = Path(path)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding=encoding)
        return {"ok": True}
    except Exception as e:
        return {"error": str(e)}
