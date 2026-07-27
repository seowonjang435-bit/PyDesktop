from __future__ import annotations

import platform
import runpy
import shutil
import sys
from pathlib import Path

import typer
from rich.console import Console
from rich.table import Table

from pydesktop.build.builder import build_project
from pydesktop.build.config import BuildConfig, BuildConfigError
from pydesktop.runtime.webview2 import renderer_path

cli = typer.Typer(no_args_is_help=True)
console = Console()


def main() -> None:
    cli()


@cli.command()
def new(name: str) -> None:
    root = Path(name)
    if root.exists():
        raise typer.BadParameter(f"target already exists: {root}")
    root.mkdir(parents=True)
    (root / "assets").mkdir()
    (root / "main.py").write_text(_starter_main(name), encoding="utf-8")
    (root / "pyproject.toml").write_text(_starter_pyproject(name), encoding="utf-8")
    (root / ".gitignore").write_text(
        "build/\ndist/\n*.spec\n*.db\n__pycache__/\n",
        encoding="utf-8",
    )
    console.print(f"Created {root}")


@cli.command()
def run(entry: str | None = None) -> None:
    root = Path.cwd()
    try:
        config = BuildConfig.from_project(root)
    except BuildConfigError as exc:
        raise typer.BadParameter(str(exc)) from exc
    target = Path(entry) if entry is not None else config.entry
    if not target.exists():
        raise typer.BadParameter(f"entry file does not exist: {target}")
    sys.path.insert(0, str(root))
    try:
        runpy.run_path(str(target), run_name="__main__")
    except KeyboardInterrupt:
        console.print("Stopped.")


@cli.command()
def build() -> None:
    try:
        result = build_project(Path.cwd())
    except (BuildConfigError, RuntimeError) as exc:
        raise typer.BadParameter(str(exc)) from exc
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
    _add(table, "Python 3.11+", _status(sys.version_info >= (3, 11)), platform.python_version())
    _add(
        table,
        "Windows",
        _status(platform.system() == "Windows", optional=True),
        platform.platform(),
    )
    _add(table, "pywebview", _status(_has_module("webview")), "Python package")
    _add(
        table,
        "WebView2 Runtime",
        _status(_has_webview2(), optional=True),
        "registry or runtime directory",
    )
    _add(table, "PyInstaller", _status(shutil.which("pyinstaller") is not None), "pyinstaller")
    _add(
        table,
        "Inno Setup",
        _status(
            shutil.which("ISCC.exe") is not None or shutil.which("ISCC") is not None,
            optional=True,
        ),
        "ISCC",
    )
    _add(table, "NSIS", _status(shutil.which("makensis") is not None, optional=True), "makensis")
    _add(table, "Renderer resources", _status(renderer_path().exists()), str(renderer_path()))
    _add(table, "Build output writable", _status(_can_write(root / "dist")), str(root / "dist"))
    try:
        config = BuildConfig.from_project(root)
    except BuildConfigError as exc:
        _add(table, "pyproject.toml", "FAIL", str(exc))
    else:
        errors = config.validate()
        _add(table, "pyproject.toml", "PASS", str(root / "pyproject.toml"))
        _add(table, "Entry file", _status(config.entry.exists()), str(config.entry))
        _add(
            table,
            "Icon file",
            _status(config.icon is None or config.icon.exists(), optional=config.icon is None),
            str(config.icon),
        )
        _add(table, "Config validation", _status(len(errors) == 0), "; ".join(errors) or "ok")
    console.print(table)


def _add(table: Table, label: str, status: str, details: str) -> None:
    table.add_row(label, status, details)


def _status(passed: bool, optional: bool = False) -> str:
    if passed:
        return "PASS"
    if optional:
        return "WARN"
    return "FAIL"


def _has_module(name: str) -> bool:
    try:
        __import__(name)
    except ImportError:
        return False
    return True


def _has_installer() -> bool:
    return shutil.which("ISCC.exe") is not None or shutil.which("ISCC") is not None or shutil.which(
        "makensis",
    ) is not None


def _has_webview2() -> bool:
    if platform.system() != "Windows":
        return False
    runtime_dir = Path(r"C:\Program Files (x86)\Microsoft\EdgeWebView\Application")
    if runtime_dir.exists():
        return True
    import winreg

    try:
        with winreg.OpenKey(
            winreg.HKEY_LOCAL_MACHINE,
            r"SOFTWARE\WOW6432Node\Microsoft\EdgeUpdate\Clients\{F1E7DDDF-C9BC-4A78-BE1F-9D85CFE06BE5}",
        ):
            return True
    except OSError:
        return False


def _can_write(path: Path) -> bool:
    try:
        path.mkdir(exist_ok=True)
    except OSError:
        return False
    return True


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
