from pathlib import Path

from pydesktop import App, Window, state
from pydesktop.system import file_dialog
from pydesktop.ui import Button, Column, Dynamic, Image, Text

selected = state("No file selected")
body = state("")
image = state("")
error = state("")
app = App("File Viewer")


def choose_file() -> None:
    path = file_dialog.open_file()
    if path is None:
        return
    selected.set(str(path))
    error.set("")
    image.set("")
    body.set("")
    suffix = path.suffix.lower()
    if suffix in {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp"}:
        image.set(path.as_uri())
        return
    read_text(path)


def read_text(path: Path) -> None:
    try:
        body.set(path.read_text(encoding="utf-8"))
    except UnicodeDecodeError as exc:
        error.set(f"Cannot decode file as UTF-8: {exc}")
    except OSError as exc:
        error.set(f"Cannot read file: {exc}")


@app.window
def main() -> Window:
    return Window(
        title="File Viewer",
        width=800,
        height=600,
        content=Column(
            Button("Choose File", on_click=choose_file),
            Text(lambda: selected.value),
            Text(lambda: error.value, color="#ff9aa8"),
            Dynamic(preview),
            padding=24,
            gap=12,
            background="#171717",
        ),
    )


def preview() -> Image | Text:
    if image.value:
        return Image(lambda: image.value, height=320)
    return Text(lambda: body.value)


app.run()
