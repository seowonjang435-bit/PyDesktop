from pydesktop.window import Window


def serialize_window(window: Window) -> dict[str, object]:
    return window.to_tree()
