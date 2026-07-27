from __future__ import annotations

from collections.abc import Callable, Mapping, Sequence
from typing import TypeAlias

StyleValue: TypeAlias = str | int | float | bool | None
StyleMap: TypeAlias = Mapping[str, StyleValue]
EventHandler: TypeAlias = Callable[..., object]
class SerializableNode:
    def to_tree(self) -> Mapping[str, object]:
        raise NotImplementedError


NodeLike: TypeAlias = str | SerializableNode
Children: TypeAlias = Sequence[NodeLike]
