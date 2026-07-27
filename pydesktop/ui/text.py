from collections.abc import Callable

from pydesktop.ui.base import Node, make_style
from pydesktop.types import StyleValue


class Text(Node):
    def __init__(self, value: str | Callable[[], str], **style: StyleValue) -> None:
        super().__init__("text", style=make_style(style))
        if callable(value):
            self._dynamic_props["value"] = value
        else:
            self.props["value"] = value
