from __future__ import annotations

import traceback
from collections.abc import Callable
from dataclasses import dataclass
from inspect import Parameter, isawaitable, signature
from pathlib import Path

import anyio

from pydesktop.protocol import EventMessage, Patch


@dataclass(frozen=True, slots=True)
class EventError:
    error_type: str
    message: str
    component: str
    event_name: str
    traceback: str

    def to_props(self, include_traceback: bool) -> dict[str, object]:
        props: dict[str, object] = {
            "error_type": self.error_type,
            "message": self.message,
            "component": self.component,
            "event_name": self.event_name,
        }
        if include_traceback:
            props["traceback"] = self.traceback
        return props


@dataclass(frozen=True, slots=True)
class RegisteredEvent:
    node_id: str
    event_name: str
    handler: Callable[..., object]


@dataclass(slots=True)
class EventRegistry:
    _events: dict[str, RegisteredEvent]
    _counter: int = 0
    debug: bool = True
    log_path: Path = Path("pydesktop-errors.log")

    @classmethod
    def create(cls) -> EventRegistry:
        return cls({})

    def register(self, node_id: str, event_name: str, handler: Callable[..., object]) -> str:
        self._counter += 1
        event_id = f"event_{self._counter}"
        self._events[event_id] = RegisteredEvent(node_id, event_name, handler)
        return event_id

    def unregister_node(self, node_id: str) -> None:
        stale = [event_id for event_id, event in self._events.items() if event.node_id == node_id]
        for event_id in stale:
            del self._events[event_id]

    async def dispatch(self, message: EventMessage) -> list[Patch]:
        event = self._events.get(message.event_id)
        if event is None:
            error = EventError(
                error_type="UnknownEventError",
                message=f"Unknown event id: {message.event_id}",
                component="runtime",
                event_name=message.event_name,
                traceback="",
            )
            return [Patch("show_error", "runtime", error.to_props(self.debug))]
        try:
            result = _call_handler(event.handler, message.value)
            if isawaitable(result):
                await result
        except Exception as exc:
            formatted = "".join(traceback.format_exception(exc))
            error = EventError(
                error_type=type(exc).__name__,
                message=str(exc),
                component=event.node_id,
                event_name=event.event_name,
                traceback=formatted,
            )
            if not self.debug:
                with self.log_path.open("a", encoding="utf-8") as log_file:
                    log_file.write(formatted)
                    log_file.write("\n")
            return [Patch("show_error", event.node_id, error.to_props(self.debug))]
        return []

    def dispatch_sync(self, message: EventMessage) -> list[Patch]:
        return anyio.run(self.dispatch, message)


def _call_handler(handler: Callable[..., object], value: str | None) -> object:
    parameters = [
        parameter
        for parameter in signature(handler).parameters.values()
        if parameter.kind
        in {
            Parameter.POSITIONAL_ONLY,
            Parameter.POSITIONAL_OR_KEYWORD,
            Parameter.KEYWORD_ONLY,
        }
        and parameter.default is Parameter.empty
    ]
    if not parameters:
        return handler()
    return handler(value)
