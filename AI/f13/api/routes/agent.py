# file: f13/api/routes/agent.py

from typing import Any, Dict

from fastapi import APIRouter, Request

router = APIRouter()


@router.get("/status")
async def get_status(request: Request) -&gt; Dict[str, Any]:
    """
    Return basic agent status.
    """
    context = request.app.state.context
    state = context.get("agent_state")
    return {
        "current_goal": getattr(state, "current_goal", None),
    }


@router.post("/goal")
async def set_goal(request: Request, payload: Dict[str, Any]) -&gt; Dict[str, Any]:
    """
    Set a new goal for the agent.
    """
    context = request.app.state.context
    state = context.get("agent_state")
    goal = payload.get("goal")
    if state is not None:
        state.current_goal = goal
    return {"ok": True, "goal": goal}
