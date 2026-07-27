from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from inspect import isawaitable
import traceback

import anyio

from pydesktop.protocol import EventMessage, Patch


@dataclass(frozen=True, slots=True)
class EventError:
    error_type: str
    message: str
    component: str
    event_name: str
    traceback: str

    def to_props(self) -> dict[str, object]:
        return {
            "error_type": self.error_type,
            "message": self.message,
            "component": self.component,
            "event_name": self.event_name,
            "traceback": self.traceback,
        }


@dataclass(frozen=True, slots=True)
class RegisteredEvent:
    node_id: str
    event_name: str
    handler: Callable[..., object]


@dataclass(slots=True)
class EventRegistry:  # noqa: MUTABLE_OK
    _events: dict[str, RegisteredEvent]
    _counter: int = 0

    @classmethod
    def create(cls) -> EventRegistry:
        return cls({})

    def register(self, node_id: str, event_name: str, handler: Callable[..., object]) -> str:
        self._counter += 1
        event_id = f"event_{self._counter}"
        self._events[event_id] = RegisteredEvent(node_id, event_name, handler)
        return event_id

    async def dispatch(self, message: EventMessage) -> list[Patch]:
        event = self._events[message.event_id]
        try:
            result = event.handler(message.value) if message.value is not None else event.handler()
            if isawaitable(result):
                await result
        except Exception as exc:  # noqa: BROAD_EXCEPT_OK
            error = EventError(
                error_type=type(exc).__name__,
                message=str(exc),
                component=event.node_id,
                event_name=event.event_name,
                traceback="".join(traceback.format_exception(exc)),
            )
            return [Patch("show_error", event.node_id, error.to_props())]
        return []

    def dispatch_sync(self, message: EventMessage) -> list[Patch]:
        return anyio.run(self.dispatch, message)
