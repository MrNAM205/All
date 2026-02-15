# file: f13/tools/http.py

from typing import Any, Dict, Optional

import requests


def http_request(
    method: str,
    url: str,
    headers: Optional[Dict[str, str]] = None,
    json: Optional[Dict[str, Any]] = None,
    timeout: int = 30,
) -&gt; Dict[str, Any]:
    try:
        resp = requests.request(method=method, url=url, headers=headers, json=json, timeout=timeout)
        return {
            "status_code": resp.status_code,
            "headers": dict(resp.headers),
            "text": resp.text,
        }
    except Exception as e:
        return {"error": str(e)}
