from collections.abc import Callable

from pydesktop.events import EventRegistry
from pydesktop.protocol import Patch
from pydesktop.state import tracking
from pydesktop.ui.base import Node


class Dynamic(Node):
    def __init__(self, factory: Callable[[], Node]) -> None:
        super().__init__("slot")
        self._factory = factory
        self._registry: EventRegistry | None = None

    def bind(self, registry: EventRegistry, patch_sink: Callable[[Patch], None]) -> None:
        self._registry = registry
        self._patch_sink = patch_sink
        self.children = [self._evaluate()]

    def _evaluate(self) -> Node:
        def notify() -> None:
            if self._patch_sink is None or self._registry is None:
                return
            child = self._evaluate()
            self.children = [child]
            child.bind(self._registry, self._patch_sink)
            self._patch_sink(Patch("replace_node", self.node_id, {"tree": child.to_tree()}))

        with tracking(notify):
            child = self._factory()
        if self._registry is not None and self._patch_sink is not None:
            child.bind(self._registry, self._patch_sink)
        return child
