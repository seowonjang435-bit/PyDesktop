from dataclasses import dataclass
from typing import Literal, TypeAlias

PatchOperation: TypeAlias = Literal[
    "update_props",
    "replace_node",
    "append_child",
    "remove_child",
    "insert_child",
    "show_error",
]


@dataclass(frozen=True, slots=True)
class Patch:
    operation: PatchOperation
    node_id: str
    props: dict[str, object]

    def to_json(self) -> dict[str, object]:
        return {"operation": self.operation, "node_id": self.node_id, "props": self.props}


@dataclass(frozen=True, slots=True)
class EventMessage:
    event_id: str
    event_name: str
    value: str | None = None
