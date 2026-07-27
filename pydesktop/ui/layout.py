from pydesktop.types import NodeLike, StyleValue
from pydesktop.ui.base import Node, make_style, normalize_children


class Row(Node):
    """Lay out child components horizontally."""

    def __init__(self, *children: NodeLike, **style: StyleValue) -> None:
        super().__init__("row", children=normalize_children(children), style=make_style(style))


class Column(Node):
    """Lay out child components vertically."""

    def __init__(self, *children: NodeLike, **style: StyleValue) -> None:
        super().__init__("column", children=normalize_children(children), style=make_style(style))


class Spacer(Node):
    """Flexible spacer for row or column layouts."""

    def __init__(self, **style: StyleValue) -> None:
        super().__init__("spacer", style=make_style(style))
