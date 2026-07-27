from pydesktop import App, Window, state
from pydesktop.events import EventRegistry
from pydesktop.protocol import EventMessage
from pydesktop.ui import Button, Column, Dynamic, Text


def test_state_get_set_update_and_subscribe() -> None:
    count = state(0)
    seen: list[int] = []
    count.subscribe(lambda: seen.append(count.value))

    count.set(1)
    count.update(lambda value: value + 1)

    assert count.value == 2
    assert seen == [1, 2]


def test_state_dependency_creates_single_node_patch() -> None:
    count = state(0)
    app = App("Counter")

    @app.window
    def main() -> Window:
        return Window("Counter", 400, 300, Column(Text(lambda: f"Count: {count.value}")))

    window = app.build_window()
    text_id = window.content.children[0].node_id

    count.set(1)

    assert app.patches[-1].to_json() == {
        "operation": "update_props",
        "node_id": text_id,
        "props": {"value": "Count: 1"},
    }


def test_sync_event_dispatch_runs_handler() -> None:
    clicked = state(False)
    app = App("Events")

    @app.window
    def main() -> Window:
        return Window("Events", 300, 200, Column(Button("Click", on_click=lambda: clicked.set(True))))

    window = app.build_window()
    event_id = window.content.children[0].props["on_click"]

    app.dispatch_event(str(event_id), "on_click")

    assert clicked.value is True


def test_async_event_dispatch_runs_handler() -> None:
    registry = EventRegistry.create()
    called = state(False)

    async def handler() -> None:
        called.set(True)

    event_id = registry.register("node_1", "on_click", handler)

    registry.dispatch_sync(EventMessage(event_id, "on_click"))

    assert called.value is True


def test_event_exception_returns_error_patch() -> None:
    registry = EventRegistry.create()

    def handler() -> None:
        raise RuntimeError("boom")

    event_id = registry.register("node_1", "on_click", handler)

    patches = registry.dispatch_sync(EventMessage(event_id, "on_click"))

    assert patches[0].operation == "show_error"
    assert patches[0].props["error_type"] == "RuntimeError"


def test_dynamic_slot_replaces_child_tree_when_state_changes() -> None:
    label = state("A")
    app = App("Dynamic")

    @app.window
    def main() -> Window:
        return Window("Dynamic", 300, 200, Column(Dynamic(lambda: Text(label.value))))

    window = app.build_window()
    slot_id = window.content.children[0].node_id

    label.set("B")

    assert app.patches[-1].operation == "replace_node"
    assert app.patches[-1].node_id == slot_id
    assert app.patches[-1].props["tree"]["props"]["value"] == "B"
