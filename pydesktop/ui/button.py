from collections.abc import Callable

from pydesktop.types import StyleValue
from pydesktop.ui.base import Node, make_style


class Button(Node):
    """Render a clickable button with an optional Python click handler."""

    def __init__(
        self,
        label: str,
        on_click: Callable[..., object] | None = None,
        **style: StyleValue,
    ) -> None:
        if not label:
            raise ValueError("Button label must not be empty")
        if on_click is not None and not callable(on_click):
            raise TypeError("Button on_click must be callable")
        super().__init__("button", {"label": label}, style=make_style(style))
        self._on_click = on_click

    def event_handlers(self) -> dict[str, Callable[..., object]]:
        if self._on_click is None:
            return {}
        return {"on_click": self._on_click}
