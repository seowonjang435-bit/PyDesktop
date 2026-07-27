from collections.abc import Mapping
from dataclasses import dataclass
from typing import Final

from pydesktop.types import StyleValue

STYLE_KEYS: Final[frozenset[str]] = frozenset(
    {
        "width",
        "height",
        "padding",
        "margin",
        "gap",
        "background",
        "color",
        "font_size",
        "font_weight",
        "border",
        "border_radius",
        "alignment",
        "visibility",
        "disabled",
    },
)


@dataclass(frozen=True, slots=True)
class StyleError(Exception):
    key: str

    def __str__(self) -> str:
        return f"Unsupported style property: {self.key}"


def split_style(values: Mapping[str, StyleValue]) -> dict[str, StyleValue]:
    style: dict[str, StyleValue] = {}
    for key, value in values.items():
        if key not in STYLE_KEYS:
            raise StyleError(key=key)
        if value is not None:
            style[key] = value
    return style
