from collections.abc import Callable

from pydesktop.ui.base import Node, make_style
from pydesktop.types import StyleValue


class Image(Node):
    def __init__(self, source: str | Callable[[], str], alt: str = "", **style: StyleValue) -> None:
        super().__init__("image", {"alt": alt}, style=make_style(style))
        if callable(source):
            self._dynamic_props["source"] = source
        else:
            self.props["source"] = source
