from collections.abc import Callable

from pydesktop.ui.base import Node, make_style
from pydesktop.types import StyleValue


class Input(Node):
    def __init__(
        self,
        value: str | Callable[[], str] = "",
        placeholder: str = "",
        on_change: Callable[..., object] | None = None,
        on_submit: Callable[..., object] | None = None,
        on_focus: Callable[..., object] | None = None,
        on_blur: Callable[..., object] | None = None,
        **style: StyleValue,
    ) -> None:
        super().__init__(
            "input",
            {"placeholder": placeholder},
            style=make_style(style),
        )
        if callable(value):
            self._dynamic_props["value"] = value
        else:
            self.props["value"] = value
        self._handlers = {
            "on_change": on_change,
            "on_submit": on_submit,
            "on_focus": on_focus,
            "on_blur": on_blur,
        }

    def event_handlers(self) -> dict[str, Callable[..., object]]:
        return {name: handler for name, handler in self._handlers.items() if handler is not None}
