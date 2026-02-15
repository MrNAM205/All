# file: f13/api/routes/tools.py

from typing import Any, Dict

from fastapi import APIRouter, Request

router = APIRouter()


@router.get("/")
async def list_tools(request: Request) -&gt; Dict[str, Any]:
    context = request.app.state.context
    registry = context.get("tool_registry")
    tools = registry.list_tools() if registry else {}
    return {"tools": list(tools.keys())}
