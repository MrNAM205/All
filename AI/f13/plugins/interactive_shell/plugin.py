# file: f13/plugins/interactive_shell/plugin.py

from typing import Any, Dict


def run() -&gt; Dict[str, Any]:
    """
    Simple interactive shell plugin.
    In autonomous mode, this might be replaced or disabled.
    """
    cmd = input("F13 interactive shell&gt; ")
    from tools.shell import run_shell

    return run_shell(cmd=cmd)
