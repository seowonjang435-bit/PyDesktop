from collections.abc import Callable

from pydesktop.types import StyleValue
from pydesktop.ui.base import Node, make_style


class Text(Node):
    """Render static text or text derived from reactive state."""

    def __init__(self, value: str | Callable[[], str], **style: StyleValue) -> None:
        if not isinstance(value, str) and not callable(value):
            raise TypeError("Text value must be a string or zero-argument callable")
        super().__init__("text", style=make_style(style))
        if callable(value):
            self._dynamic_props["value"] = value
        else:
            self.props["value"] = value
