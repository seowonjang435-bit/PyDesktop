from ctypes import windll


def send(title: str, message: str) -> None:
    windll.user32.MessageBoxW(0, message, title, 0x40)
