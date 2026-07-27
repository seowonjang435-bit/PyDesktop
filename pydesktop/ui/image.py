from collections.abc import Callable

from pydesktop.types import StyleValue
from pydesktop.ui.base import Node, make_style


class Image(Node):
    """Render an image from a URL, data URI, or file URI."""

    def __init__(self, source: str | Callable[[], str], alt: str = "", **style: StyleValue) -> None:
        if not isinstance(source, str) and not callable(source):
            raise TypeError("Image source must be a string or zero-argument callable")
        super().__init__("image", {"alt": alt}, style=make_style(style))
        if callable(source):
            self._dynamic_props["source"] = source
        else:
            self.props["source"] = source
