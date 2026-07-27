def send(title: str, message: str) -> None:
    from ctypes import windll

    windll.user32.MessageBoxW(0, message, title, 0x40)
