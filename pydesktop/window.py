from dataclasses import dataclass

from pydesktop.ui.base import Node


@dataclass(slots=True)
class Window:
    """Top-level desktop window definition returned from an app window factory."""

    title: str
    width: int
    height: int
    content: Node
    minimized: bool = False
    maximized: bool = False
    closed: bool = False

    def __post_init__(self) -> None:
        if not self.title:
            raise ValueError("Window title must not be empty")
        if self.width <= 0 or self.height <= 0:
            raise ValueError("Window width and height must be positive")
        if not isinstance(self.content, Node):
            raise TypeError("Window content must be a PyDesktop UI node")

    def to_tree(self) -> dict[str, object]:
        return {
            "type": "window",
            "id": "window",
            "props": {"title": self.title, "width": self.width, "height": self.height},
            "children": [self.content.to_tree()],
        }

    def minimize(self) -> None:
        """Mark this window as minimized for the active runtime adapter."""

        self.minimized = True

    def maximize(self) -> None:
        """Mark this window as maximized for the active runtime adapter."""

        self.maximized = True

    def close(self) -> None:
        """Mark this window as closed for the active runtime adapter."""

        self.closed = True

    def resize(self, width: int, height: int) -> None:
        """Resize this window definition."""

        if width <= 0 or height <= 0:
            raise ValueError("Window width and height must be positive")
        self.width = width
        self.height = height
