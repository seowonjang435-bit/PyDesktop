from __future__ import annotations

from collections.abc import Callable
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass, field
from threading import RLock
from typing import Generic, TypeVar

T = TypeVar("T")

Subscriber = Callable[[], None]
_CURRENT_REACTION: ContextVar[Subscriber | None] = ContextVar("pydesktop_reaction", default=None)


@dataclass(slots=True)
class State(Generic[T]):  # noqa: MUTABLE_OK
    _value: T
    _lock: RLock = field(default_factory=RLock, init=False)
    _subscribers: set[Subscriber] = field(default_factory=set, init=False)

    @property
    def value(self) -> T:
        current = _CURRENT_REACTION.get()
        if current is not None:
            self.subscribe(current)
        with self._lock:
            return self._value

    def set(self, value: T) -> None:
        with self._lock:
            self._value = value
            subscribers = tuple(self._subscribers)
        for callback in subscribers:
            callback()

    def update(self, updater: Callable[[T], T]) -> None:
        self.set(updater(self.value))

    def subscribe(self, callback: Subscriber) -> None:
        with self._lock:
            self._subscribers.add(callback)


def state(value: T) -> State[T]:
    return State(value)


@contextmanager
def tracking(callback: Subscriber):
    token = _CURRENT_REACTION.set(callback)
    try:
        yield
    finally:
        _CURRENT_REACTION.reset(token)
