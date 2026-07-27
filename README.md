# PyDesktop

Write Python. Ship a desktop app.

PyDesktop is a Windows-first desktop framework that exposes a Python-only app API while
using WebView2 through `pywebview` internally. The public API stays in Python: users do not
write HTML, CSS, JavaScript, Electron, or PyQt code directly.

## Quick Start

```powershell
pip install -e .
pydesktop new demo
cd demo
pydesktop run
```

## Counter Example

```python
from pydesktop import App, Window, state
from pydesktop.ui import Button, Column, Text

count = state(0)
app = App("Counter")


@app.window
def main() -> Window:
    return Window(
        title="Counter",
        width=400,
        height=300,
        content=Column(
            Text(lambda: f"Count: {count.value}"),
            Button("Increase", on_click=lambda: count.set(count.value + 1)),
        ),
    )


app.run()
```

## CLI

- `pydesktop new my_app`: create a starter app.
- `pydesktop run`: run the configured entry file.
- `pydesktop build`: build a Windows executable with PyInstaller and create installer scripts.
- `pydesktop doctor`: check Python, Windows, WebView2, PyInstaller, installer tool, and config.

## Project Config

```toml
[tool.pydesktop]
name = "My App"
version = "0.1.0"
entry = "main.py"
icon = "assets/icon.ico"
width = 900
height = 600
```

## Included Examples

- `examples/counter`: state management, button events, and text patches.
- `examples/notes`: input, dynamic list rendering, note deletion, and SQLite persistence.
- `examples/file_viewer`: file dialog integration, text preview, image preview, and error display.

## Scope

v0.1 targets Windows only. The renderer uses internal HTML/CSS/JavaScript through WebView2,
but those details are intentionally hidden from application authors.
