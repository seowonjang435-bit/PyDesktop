from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field

from pydesktop.events import EventRegistry
from pydesktop.protocol import EventMessage, Patch
from pydesktop.runtime.webview2 import WebView2Runtime
from pydesktop.window import Window


@dataclass(slots=True)
class App:  # noqa: MUTABLE_OK
    name: str
    debug: bool = True
    _window_factory: Callable[[], Window] | None = None
    events: EventRegistry = field(default_factory=EventRegistry.create)
    patches: list[Patch] = field(default_factory=list)
    runtime: WebView2Runtime = field(default_factory=WebView2Runtime)

    def window(self, factory: Callable[[], Window]) -> Callable[[], Window]:
        self._window_factory = factory
        return factory

    def build_window(self) -> Window:
        if self._window_factory is None:
            raise RuntimeError("App.window decorator was not used")
        window = self._window_factory()
        window.content.bind(self.events, self._emit_patch)
        return window

    def run(self) -> None:
        window = self.build_window()
        self.runtime.debug = self.debug
        self.runtime.run(window, Bridge(self))

    def dispatch_event(self, event_id: str, event_name: str, value: str | None = None) -> list[Patch]:
        patches = self.events.dispatch_sync(EventMessage(event_id, event_name, value))
        for patch in patches:
            self._emit_patch(patch)
        return patches

    def _emit_patch(self, patch: Patch) -> None:
        self.patches.append(patch)
        self.runtime.apply_patch(patch)


@dataclass(frozen=True, slots=True)
class Bridge:
    app: App

    def event(self, event_id: str, event_name: str, value: str | None = None) -> list[dict[str, object]]:
        return [patch.to_json() for patch in self.app.dispatch_event(event_id, event_name, value)]
