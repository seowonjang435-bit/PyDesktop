# PyDesktop

Build and ship modern Windows desktop apps using only Python.

No HTML. No CSS. No JavaScript.

PyDesktop is an early Windows-first framework for writing desktop applications in Python
and packaging them as distributable Windows executables. It uses WebView2 internally through
`pywebview`, but the application author works with Python components, state, and events.

Screenshot placeholder: add a Counter or Notes screenshot here before the first tagged release.

## Install

PyDesktop is not published to PyPI yet. Install from source for now:

```powershell
git clone https://github.com/seowonjang435-bit/PyDesktop
cd PyDesktop
python -m pip install -e .[dev]
```

The `pydesktop` package name is already present on PyPI for another project. See
`docs/naming-audit.md` before any public package release.

## 15-Line App

```python
from pydesktop import App, Window, state
from pydesktop.ui import Button, Column, Text

count = state(0)
app = App("Counter")

@app.window
def main() -> Window:
    return Window("Counter", 400, 300, Column(
        Text(lambda: f"Count: {count.value}"),
        Button("Increase", on_click=lambda: count.update(lambda n: n + 1)),
        padding=24,
        gap=12,
    ))

app.run()
```

## Core Features

- Python-only public API for app, window, UI components, state, and events.
- Reactive state with dependency tracking and partial UI patches.
- Components: `Text`, `Button`, `Input`, `Image`, `Row`, `Column`, `Spacer`, `Dynamic`.
- Events: `on_click`, `on_change`, `on_submit`, `on_focus`, `on_blur`.
- Windows helpers for notifications, clipboard, file/folder dialogs, and window control.
- WebView2 rendering through an internal renderer.
- CLI for project creation, running, diagnostics, and Windows builds.
- PyInstaller one-dir executable packaging with renderer resources included.
- Inno Setup script generation for installers.

## Status

| Feature               | PyDesktop v0.1          |
| --------------------- | ----------------------- |
| Windows               | Supported               |
| macOS                 | Planned                 |
| Linux                 | Planned                 |
| Reactive state        | Supported               |
| EXE packaging         | Supported               |
| Installer compilation | Requires Inno Setup     |
| Hot reload            | Planned                 |
| Native widgets        | Not currently supported |

## CLI

```powershell
pydesktop new demo
cd demo
pydesktop run
pydesktop doctor
pydesktop build
```

`pydesktop new` creates:

```text
demo/
├─ main.py
├─ pyproject.toml
├─ assets/
└─ .gitignore
```

`pydesktop build` creates a PyInstaller one-dir executable. If Inno Setup is not installed,
PyDesktop still writes an `.iss` installer script and reports a warning.

Hot reload is not implemented in v0.1.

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

## Examples

- `examples/counter`: state updates, click events, and text patching.
- `examples/notes`: input handling, dynamic rows, SQLite persistence, add/delete.
- `examples/file_viewer`: file dialog, text preview, image preview, and read errors.

Run an example from its directory:

```powershell
cd examples/counter
pydesktop run
```

## Documentation

- `implementation_plan.md`: implementation plan and verification strategy.
- `docs/naming-audit.md`: package and project name collision notes.
- `CONTRIBUTING.md`: development setup and contribution process.
- `CHANGELOG.md`: release notes.
- `SECURITY.md`: vulnerability reporting.

## Roadmap

- CI packaging smoke tests on Windows runners.
- Renderer integration tests.
- Hot reload or auto-restart for development mode.
- Installer compilation docs and release automation.
- More Windows APIs and production logging controls.
- macOS/Linux runtime exploration after Windows v0.1 stabilizes.

## Contributing

See `CONTRIBUTING.md`. Keep generated binaries, build outputs, virtual environments,
SQLite example databases, and local IDE files out of commits.

## License

Apache License 2.0. See `LICENSE`.
