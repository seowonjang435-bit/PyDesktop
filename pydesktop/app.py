from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field

from pydesktop.events import EventRegistry
from pydesktop.protocol import EventMessage, Patch
from pydesktop.runtime.webview2 import WebView2Runtime
from pydesktop.window import Window


@dataclass(slots=True)
class App:
    """PyDesktop application root that owns one window, events, and runtime state."""

    name: str
    debug: bool = True
    _window_factory: Callable[[], Window] | None = None
    events: EventRegistry = field(default_factory=EventRegistry.create)
    patches: list[Patch] = field(default_factory=list)
    runtime: WebView2Runtime = field(default_factory=WebView2Runtime)

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("App name must not be empty")

    def window(self, factory: Callable[[], Window]) -> Callable[[], Window]:
        """Register the function that builds this app's main window."""

        self._window_factory = factory
        return factory

    def build_window(self) -> Window:
        """Build and bind the registered window without starting the GUI runtime."""

        if self._window_factory is None:
            raise RuntimeError("App.window decorator was not used")
        self.events.debug = self.debug
        window = self._window_factory()
        window.content.bind(self.events, self._emit_patch)
        return window

    def run(self) -> None:
        """Start the configured desktop runtime."""

        window = self.build_window()
        self.runtime.debug = self.debug
        self.runtime.run(window, Bridge(self))

    def dispatch_event(
        self,
        event_id: str,
        event_name: str,
        value: str | None = None,
    ) -> list[Patch]:
        """Dispatch a renderer event into Python and return resulting patches."""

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

    def event(
        self,
        event_id: str,
        event_name: str,
        value: str | None = None,
    ) -> list[dict[str, object]]:
        """Entry point called by the internal renderer bridge."""

        return [patch.to_json() for patch in self.app.dispatch_event(event_id, event_name, value)]
