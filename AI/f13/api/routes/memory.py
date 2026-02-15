# file: f13/api/routes/memory.py

from typing import Any, Dict

from fastapi import APIRouter, Request

router = APIRouter()


@router.get("/recent")
async def get_recent_memory(request: Request) -&gt; Dict[str, Any]:
    context = request.app.state.context
    store = context.get("memory_store")
    rows = store.fetch_recent(limit=20) if store else []
    return {"memories": rows}
