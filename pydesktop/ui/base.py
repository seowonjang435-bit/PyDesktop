from __future__ import annotations

from collections.abc import Callable, Iterable, Mapping
from dataclasses import dataclass, field
from itertools import count

from pydesktop.events import EventRegistry
from pydesktop.protocol import Patch
from pydesktop.state import Subscription, tracking
from pydesktop.style import split_style
from pydesktop.types import NodeLike, StyleValue

_NODE_COUNTER = count(1)


def next_node_id() -> str:
    return f"node_{next(_NODE_COUNTER)}"


@dataclass(slots=True)
class Node:
    node_type: str
    props: dict[str, object] = field(default_factory=dict)
    children: list[Node] = field(default_factory=list)
    style: dict[str, StyleValue] = field(default_factory=dict)
    node_id: str = field(default_factory=next_node_id)
    _dynamic_props: dict[str, Callable[[], object]] = field(default_factory=dict)
    _patch_sink: Callable[[Patch], None] | None = None
    _registry: EventRegistry | None = None
    _subscriptions: dict[str, list[Subscription]] = field(default_factory=dict)

    def bind(self, registry: EventRegistry, patch_sink: Callable[[Patch], None]) -> None:
        self.dispose()
        self._registry = registry
        self._patch_sink = patch_sink
        for key, factory in self._dynamic_props.items():
            self.props[key] = self._evaluate_dynamic(key, factory)
        for event_name, handler in self.event_handlers().items():
            event_id = registry.register(self.node_id, event_name, handler)
            self.props[event_name] = event_id
        for child in self.children:
            child.bind(registry, patch_sink)

    def dispose(self) -> None:
        for subscriptions in self._subscriptions.values():
            for subscription in subscriptions:
                subscription.unsubscribe()
        self._subscriptions.clear()
        for child in self.children:
            child.dispose()
        if self._registry is not None:
            self._registry.unregister_node(self.node_id)
        self._registry = None

    def event_handlers(self) -> Mapping[str, Callable[..., object]]:
        return {}

    def to_tree(self) -> dict[str, object]:
        props = dict(self.props)
        if self.style:
            props["style"] = dict(self.style)
        return {
            "type": self.node_type,
            "id": self.node_id,
            "props": props,
            "children": [child.to_tree() for child in self.children],
        }

    def _evaluate_dynamic(self, key: str, factory: Callable[[], object]) -> object:
        def notify() -> None:
            if self._patch_sink is None:
                return
            value = self._evaluate_dynamic(key, factory)
            self.props[key] = value
            self._patch_sink(Patch("update_props", self.node_id, {key: value}))

        for subscription in self._subscriptions.pop(key, []):
            subscription.unsubscribe()
        with tracking(notify) as subscriptions:
            value = factory()
        self._subscriptions[key] = subscriptions
        return value


def normalize_child(child: NodeLike) -> Node:
    if isinstance(child, Node):
        return child
    if isinstance(child, str):
        return Node("text", {"value": child})
    raise TypeError(f"Unsupported child type: {type(child).__name__}")


def normalize_children(items: Iterable[NodeLike]) -> list[Node]:
    children: list[Node] = []
    for item in items:
        if isinstance(item, list | tuple):
            children.extend(normalize_children(item))
        else:
            children.append(normalize_child(item))
    return children


def make_style(values: Mapping[str, StyleValue]) -> dict[str, StyleValue]:
    return split_style(values)
