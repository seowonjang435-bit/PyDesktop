from collections.abc import Callable

from pydesktop.ui.base import Node, make_style
from pydesktop.types import StyleValue


class Button(Node):
    def __init__(
        self,
        label: str,
        on_click: Callable[..., object] | None = None,
        **style: StyleValue,
    ) -> None:
        super().__init__("button", {"label": label}, style=make_style(style))
        self._on_click = on_click

    def event_handlers(self) -> dict[str, Callable[..., object]]:
        if self._on_click is None:
            return {}
        return {"on_click": self._on_click}
