# file: f13/api/schemas/agent.py

from pydantic import BaseModel


class GoalRequest(BaseModel):
    goal: str
