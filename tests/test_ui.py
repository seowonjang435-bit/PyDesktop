import pytest

from pydesktop import App, Window, component, state
from pydesktop.events import EventRegistry
from pydesktop.style import StyleError
from pydesktop.ui import Button, Column, Dynamic, Image, Input, Row, Spacer, Text


def test_public_api_imports() -> None:
    assert App("Demo").name == "Demo"
    assert callable(component)
    assert state(1).value == 1
    assert Text("x").node_type == "text"
    assert Button("x").node_type == "button"
    assert Input().node_type == "input"
    assert Image("file:///tmp/x.png").node_type == "image"
    assert Row().node_type == "row"
    assert Column().node_type == "column"
    assert Spacer().node_type == "spacer"
    assert Dynamic(lambda: Text("x")).node_type == "slot"


def test_text_node_serializes_value() -> None:
    node = Text("Hello", color="#fff")

    tree = node.to_tree()

    assert tree["type"] == "text"
    assert tree["props"] == {"value": "Hello", "style": {"color": "#fff"}}


def test_layout_flattens_nested_children() -> None:
    node = Column("Hello", [Row(Text("World"))])

    tree = node.to_tree()

    assert tree["children"][0]["type"] == "text"
    assert tree["children"][1]["type"] == "row"


def test_layout_rejects_invalid_child() -> None:
    with pytest.raises(TypeError):
        Column(123)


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


def test_invalid_style_value_raises() -> None:
    with pytest.raises(TypeError):
        Text("Hello", color=[])


def test_public_constructor_validation() -> None:
    with pytest.raises(ValueError):
        Button("")
    with pytest.raises(TypeError):
        Button("x", on_click="bad")
    with pytest.raises(ValueError):
        Window("", 1, 1, Text("x"))
    with pytest.raises(ValueError):
        Window("x", 0, 1, Text("x"))
