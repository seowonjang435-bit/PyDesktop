from pydesktop import App, Window, state
from pydesktop.events import EventRegistry
from pydesktop.protocol import EventMessage
from pydesktop.ui import Button, Column, Dynamic, Text


def test_state_get_set_update_and_subscribe() -> None:
    count = state(0)
    seen: list[int] = []
    subscription = count.subscribe(lambda: seen.append(count.value))

    count.set(1)
    count.update(lambda value: value + 1)
    subscription.unsubscribe()
    count.set(3)

    assert count.value == 3
    assert seen == [1, 2]


def test_state_same_value_does_not_notify() -> None:
    count = state(0)
    seen: list[int] = []
    count.subscribe(lambda: seen.append(count.value))

    changed = count.set(0)

    assert changed is False
    assert seen == []


def test_state_subscriber_failure_does_not_stop_others() -> None:
    count = state(0)
    seen: list[int] = []

    def broken() -> None:
        raise RuntimeError("broken")

    count.subscribe(broken)
    count.subscribe(lambda: seen.append(count.value))

    count.set(1)

    assert seen == [1]
    assert count.subscriber_errors[0].args == ("broken",)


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


def test_same_value_dependency_does_not_patch() -> None:
    count = state(0)
    app = App("Counter")

    @app.window
    def main() -> Window:
        return Window("Counter", 400, 300, Column(Text(lambda: f"Count: {count.value}")))

    app.build_window()

    count.set(0)

    assert app.patches == []


def test_sync_event_dispatch_runs_handler() -> None:
    clicked = state(False)
    app = App("Events")

    @app.window
    def main() -> Window:
        return Window(
            "Events",
            300,
            200,
            Column(Button("Click", on_click=lambda: clicked.set(True))),
        )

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
    assert "traceback" in patches[0].props


def test_event_exception_hides_traceback_in_production(tmp_path) -> None:
    registry = EventRegistry.create()
    registry.debug = False
    registry.log_path = tmp_path / "errors.log"

    def handler() -> None:
        raise RuntimeError("boom")

    event_id = registry.register("node_1", "on_click", handler)

    patches = registry.dispatch_sync(EventMessage(event_id, "on_click"))

    assert "traceback" not in patches[0].props
    assert "RuntimeError: boom" in registry.log_path.read_text(encoding="utf-8")


def test_unknown_event_returns_error_patch() -> None:
    registry = EventRegistry.create()

    patches = registry.dispatch_sync(EventMessage("missing", "on_click"))

    assert patches[0].operation == "show_error"
    assert patches[0].props["error_type"] == "UnknownEventError"


def test_event_payload_can_be_ignored_by_zero_arg_handler() -> None:
    registry = EventRegistry.create()
    seen: list[str] = []
    event_id = registry.register("node_1", "on_focus", lambda: seen.append("focus"))

    registry.dispatch_sync(EventMessage(event_id, "on_focus", "payload"))

    assert seen == ["focus"]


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


def test_dynamic_slot_cleans_old_dependencies() -> None:
    first = state("A")
    second = state("B")
    switch = state(True)
    app = App("Dynamic")

    @app.window
    def main() -> Window:
        return Window(
            "Dynamic",
            300,
            200,
            Column(Dynamic(lambda: Text(first.value if switch.value else second.value))),
        )

    app.build_window()
    switch.set(False)
    app.patches.clear()
    first.set("stale")
    second.set("fresh")

    assert len(app.patches) == 1
    assert app.patches[0].props["tree"]["props"]["value"] == "fresh"
