from dataclasses import dataclass

from pydesktop.ui.base import Node


@dataclass(slots=True)
class Window:  # noqa: MUTABLE_OK
    title: str
    width: int
    height: int
    content: Node
    minimized: bool = False
    maximized: bool = False
    closed: bool = False

    def to_tree(self) -> dict[str, object]:
        return {
            "type": "window",
            "id": "window",
            "props": {"title": self.title, "width": self.width, "height": self.height},
            "children": [self.content.to_tree()],
        }

    def minimize(self) -> None:
        self.minimized = True

    def maximize(self) -> None:
        self.maximized = True

    def close(self) -> None:
        self.closed = True

    def resize(self, width: int, height: int) -> None:
        self.width = width
        self.height = height
