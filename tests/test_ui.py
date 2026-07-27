from pydesktop.events import EventRegistry
from pydesktop.style import StyleError
from pydesktop.ui import Button, Column, Input, Row, Text
import pytest


def test_text_node_serializes_value() -> None:
    node = Text("Hello", color="#fff")

    tree = node.to_tree()

    assert tree["type"] == "text"
    assert tree["props"] == {"value": "Hello", "style": {"color": "#fff"}}


def test_layout_normalizes_string_children() -> None:
    node = Column("Hello", Row(Text("World")))

    tree = node.to_tree()

    assert tree["children"][0]["type"] == "text"
    assert tree["children"][1]["type"] == "row"


def test_button_registers_click_event() -> None:
    registry = EventRegistry.create()
    patches = []
    node = Button("Save", on_click=lambda: None)

    node.bind(registry, patches.append)

    assert node.to_tree()["props"]["on_click"] == "event_1"


def test_input_registers_all_events() -> None:
    registry = EventRegistry.create()
    node = Input(
        on_change=lambda value: value,
        on_submit=lambda value: value,
        on_focus=lambda value: value,
        on_blur=lambda value: value,
    )

    node.bind(registry, lambda patch: None)

    props = node.to_tree()["props"]
    assert props["on_change"] == "event_1"
    assert props["on_submit"] == "event_2"
    assert props["on_focus"] == "event_3"
    assert props["on_blur"] == "event_4"


def test_invalid_style_raises() -> None:
    with pytest.raises(StyleError):
        Text("Hello", shadow="nope")
