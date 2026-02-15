# file: f13/agent/events.py

from dataclasses import dataclass
from enum import Enum
from typing import Any, Dict, List


class EventType(str, Enum):
    SYSTEM = "system"
    TOOL = "tool"
    PLUGIN = "plugin"
    USER = "user"
    MEMORY = "memory"


@dataclass
class Event:
    """
    A structured event in the agent's environment.
    """
    type: EventType
    payload: dict


class EventBus:
    """
    Simple in-memory event bus for publishing and consuming events.
    """

    def __init__(self) -> None:
        self._events: List[Event] = []

    def publish(self, event: Event) -> None:
        self._events.append(event)

    def drain(self) -> List[Event]:
        events = self._events[:]
        self._events.clear()
        return events