from __future__ import annotations

from collections.abc import Callable
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass, field
from threading import RLock
from typing import Generic, TypeVar

T = TypeVar("T")

Subscriber = Callable[[], None]
_CURRENT_REACTION: ContextVar[DependencyCollector | None] = ContextVar(
    "pydesktop_reaction",
    default=None,
)


@dataclass(slots=True)
class Subscription:
    """Handle returned by state subscriptions so callers can unsubscribe."""

    state: State[object]
    callback: Subscriber
    active: bool = True

    def unsubscribe(self) -> None:
        """Remove this subscription once; repeated calls are safe."""

        if not self.active:
            return
        self.state._unsubscribe(self.callback)
        self.active = False


@dataclass(slots=True)
class DependencyCollector:
    callback: Subscriber
    subscriptions: list[Subscription] = field(default_factory=list)
    _seen: set[int] = field(default_factory=set)

    def track(self, state: State[object]) -> None:
        state_id = id(state)
        if state_id in self._seen:
            return
        self._seen.add(state_id)
        self.subscriptions.append(state.subscribe(self.callback))


@dataclass(slots=True)
class State(Generic[T]):
    """Thread-safe reactive value container created with `state(value)`."""

    _value: T
    _lock: RLock = field(default_factory=RLock, init=False)
    _subscribers: set[Subscriber] = field(default_factory=set, init=False)
    _subscriber_errors: list[BaseException] = field(default_factory=list, init=False)

    @property
    def value(self) -> T:
        current = _CURRENT_REACTION.get()
        if current is not None:
            current.track(self)
        with self._lock:
            return self._value

    def set(self, value: T) -> bool:
        """Set the value and notify subscribers when the value changed."""

        with self._lock:
            if value == self._value:
                return False
            self._value = value
            subscribers = tuple(self._subscribers)
        for callback in subscribers:
            try:
                callback()
            except Exception as exc:
                with self._lock:
                    self._subscriber_errors.append(exc)
        return True

    def update(self, updater: Callable[[T], T]) -> bool:
        """Update the value from the current value and return whether it changed."""

        with self._lock:
            current = self._value
        return self.set(updater(current))

    def subscribe(self, callback: Subscriber) -> Subscription:
        """Subscribe to future changes and return an unsubscribe handle."""

        with self._lock:
            self._subscribers.add(callback)
        return Subscription(self, callback)

    def _unsubscribe(self, callback: Subscriber) -> None:
        with self._lock:
            self._subscribers.discard(callback)

    @property
    def subscriber_errors(self) -> tuple[BaseException, ...]:
        with self._lock:
            return tuple(self._subscriber_errors)


def state(value: T) -> State[T]:
    """Create a reactive state value."""

    return State(value)


@contextmanager
def tracking(callback: Subscriber):
    collector = DependencyCollector(callback)
    token = _CURRENT_REACTION.set(collector)
    try:
        yield collector.subscriptions
    finally:
        _CURRENT_REACTION.reset(token)
