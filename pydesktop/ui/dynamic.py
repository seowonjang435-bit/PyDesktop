from collections.abc import Callable

from pydesktop.events import EventRegistry
from pydesktop.protocol import Patch
from pydesktop.state import tracking
from pydesktop.ui.base import Node


class Dynamic(Node):
    """Replace a child subtree when reactive state read by the factory changes."""

    def __init__(self, factory: Callable[[], Node]) -> None:
        if not callable(factory):
            raise TypeError("Dynamic factory must be callable")
        super().__init__("slot")
        self._factory = factory
        self._registry: EventRegistry | None = None

    def bind(self, registry: EventRegistry, patch_sink: Callable[[Patch], None]) -> None:
        self.dispose()
        self._registry = registry
        self._patch_sink = patch_sink
        self.children = [self._evaluate()]

    def _evaluate(self) -> Node:
        def notify() -> None:
            if self._patch_sink is None or self._registry is None:
                return
            for old_child in self.children:
                old_child.dispose()
            child = self._evaluate()
            self.children = [child]
            self._patch_sink(Patch("replace_node", self.node_id, {"tree": child.to_tree()}))

        for subscription in self._subscriptions.pop("factory", []):
            subscription.unsubscribe()
        with tracking(notify) as subscriptions:
            child = self._factory()
        if not isinstance(child, Node):
            raise TypeError(f"Dynamic factory must return a Node, got {type(child).__name__}")
        self._subscriptions["factory"] = subscriptions
        if self._registry is not None and self._patch_sink is not None:
            child.bind(self._registry, self._patch_sink)
        return child
