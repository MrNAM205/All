# file: f13/tools/shell.py

import subprocess
from typing import Any, Dict


def run_shell(cmd: str, cwd: str | None = None, timeout: int = 60) -> dict:
    """
    Execute a shell command and return stdout/stderr/returncode.
    """
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            cwd=cwd,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
        return {
            "stdout": result.stdout,
            "stderr": result.stderr,
            "returncode": result.returncode,
        }
    except Exception as e:
        return {"error": str(e)}