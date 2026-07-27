from __future__ import annotations

from pathlib import Path
import platform
import runpy
import shutil
import sys
import winreg

import typer
from rich.console import Console
from rich.table import Table

from pydesktop.build.builder import build_project
from pydesktop.build.config import BuildConfig

cli = typer.Typer(no_args_is_help=True)
console = Console()


def main() -> None:
    cli()


@cli.command()
def new(name: str) -> None:
    root = Path(name)
    root.mkdir()
    (root / "assets").mkdir()
    (root / "main.py").write_text(_starter_main(name), encoding="utf-8")
    (root / "pyproject.toml").write_text(_starter_pyproject(name), encoding="utf-8")
    console.print(f"Created {root}")


@cli.command()
def run(entry: str | None = None) -> None:
    root = Path.cwd()
    config = BuildConfig.from_project(root)
    target = Path(entry) if entry is not None else config.entry
    sys.path.insert(0, str(root))
    runpy.run_path(str(target), run_name="__main__")


@cli.command()
def build() -> None:
    result = build_project(Path.cwd())
    console.print(f"Executable: {result.exe_path}")
    console.print(f"Installer script: {result.installer_script}")
    if result.installer_compiled:
        console.print(f"Installer output: {result.installer_dir}")
    else:
        console.print("Installer compiler not found; Inno Setup script was generated.")


@cli.command()
def doctor() -> None:
    root = Path.cwd()
    table = Table("Check", "Status", "Details")
    _add(table, "Python 3.11+", sys.version_info >= (3, 11), platform.python_version())
    _add(table, "Windows", platform.system() == "Windows", platform.platform())
    _add(table, "WebView2 Runtime", _has_webview2(), "registry or runtime directory")
    _add(table, "PyInstaller", shutil.which("pyinstaller") is not None, "pyinstaller")
    _add(table, "Inno Setup or NSIS", _has_installer(), "ISCC or makensis")
    if (root / "pyproject.toml").exists():
        config = BuildConfig.from_project(root)
        errors = config.validate()
        _add(table, "Entry file", config.entry.exists(), str(config.entry))
        _add(table, "Icon file", config.icon is None or config.icon.exists(), str(config.icon))
        _add(table, "Config validation", len(errors) == 0, "; ".join(errors) or "ok")
    else:
        _add(table, "Project config", False, "pyproject.toml missing")
    console.print(table)


def _add(table: Table, label: str, passed: bool, details: str) -> None:
    table.add_row(label, "ok" if passed else "missing", details)


def _has_installer() -> bool:
    return shutil.which("ISCC.exe") is not None or shutil.which("ISCC") is not None or shutil.which(
        "makensis",
    ) is not None


def _has_webview2() -> bool:
    runtime_dir = Path(r"C:\Program Files (x86)\Microsoft\EdgeWebView\Application")
    if runtime_dir.exists():
        return True
    try:
        with winreg.OpenKey(
            winreg.HKEY_LOCAL_MACHINE,
            r"SOFTWARE\WOW6432Node\Microsoft\EdgeUpdate\Clients\{F1E7DDDF-C9BC-4A78-BE1F-9D85CFE06BE5}",
        ):
            return True
    except OSError:
        return False


def _starter_main(app_name: str) -> str:
    title = app_name.replace("_", " ").title()
    return f'''from pydesktop import App, Window, state
from pydesktop.ui import Button, Column, Text

count = state(0)
app = App("{title}")


@app.window
def main() -> Window:
    return Window(
        title="{title}",
        width=900,
        height=600,
        content=Column(
            Text(lambda: f"Count: {{count.value}}"),
            Button("Increase", on_click=lambda: count.set(count.value + 1)),
            padding=24,
            gap=12,
            background="#171717",
        ),
    )


app.run()
'''


def _starter_pyproject(app_name: str) -> str:
    title = app_name.replace("_", " ").title()
    return f'''[project]
name = "{app_name.replace("_", "-")}"
version = "0.1.0"
requires-python = ">=3.11"
dependencies = ["pydesktop"]

[tool.pydesktop]
name = "{title}"
version = "0.1.0"
entry = "main.py"
width = 900
height = 600
'''
