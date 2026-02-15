# file: f13/tools/system.py

import platform
from typing import Dict


def system_info() -&gt; Dict[str, str]:
    """
    Return basic system information.
    """
    return {
        "system": platform.system(),
        "release": platform.release(),
        "version": platform.version(),
        "machine": platform.machine(),
        "processor": platform.processor(),
    }
