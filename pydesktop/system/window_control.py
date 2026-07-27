from pydesktop.window import Window


def minimize(window: Window) -> None:
    window.minimize()


def maximize(window: Window) -> None:
    window.maximize()


def close(window: Window) -> None:
    window.close()


def resize(window: Window, width: int, height: int) -> None:
    window.resize(width, height)
