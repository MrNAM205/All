# file: f13/api/routes/plugins.py

from typing import Any, Dict

from fastapi import APIRouter, Request

router = APIRouter()


@router.get("/")
async def list_plugins(request: Request) -&gt; Dict[str, Any]:
    context = request.app.state.context
    loader = context.get("plugin_loader")
    plugins = list(loader.plugins.keys()) if loader else []
    return {"plugins": plugins}
