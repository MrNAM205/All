# file: f13/api/server.py

from typing import Any, Dict

from fastapi import FastAPI

from .routes import agent as agent_routes
from .routes import memory as memory_routes
from .routes import tools as tools_routes
from .routes import plugins as plugins_routes


def create_app(context: Dict[str, Any]) -&gt; FastAPI:
    """
    Create and configure the FastAPI app.
    `context` can hold references to the agent, memory, tools, etc.
    """
    app = FastAPI(title="F13 Autonomous Agent API")

    app.include_router(agent_routes.router, prefix="/agent", tags=["agent"])
    app.include_router(memory_routes.router, prefix="/memory", tags=["memory"])
    app.include_router(tools_routes.router, prefix="/tools", tags=["tools"])
    app.include_router(plugins_routes.router, prefix="/plugins", tags=["plugins"])

    app.state.context = context
    return app
