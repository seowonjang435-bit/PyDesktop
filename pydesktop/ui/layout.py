from pydesktop.ui.base import Node, make_style, normalize_children
from pydesktop.types import NodeLike, StyleValue


class Row(Node):
    def __init__(self, *children: NodeLike, **style: StyleValue) -> None:
        super().__init__("row", children=normalize_children(children), style=make_style(style))


class Column(Node):
    def __init__(self, *children: NodeLike, **style: StyleValue) -> None:
        super().__init__("column", children=normalize_children(children), style=make_style(style))


class Spacer(Node):
    def __init__(self, **style: StyleValue) -> None:
        super().__init__("spacer", style=make_style(style))
