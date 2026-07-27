from pathlib import Path

from typer.testing import CliRunner

from pydesktop.build.config import BuildConfig
from pydesktop.build.windows import build_windows, write_inno_script
from pydesktop.cli import cli
from pydesktop.protocol import Patch
from pydesktop.runtime.webview2 import WebView2Runtime, renderer_path
from pydesktop.ui import Text
from pydesktop.window import Window


def test_build_config_parses_tool_section(tmp_path: Path) -> None:
    (tmp_path / "main.py").write_text("print('hi')", encoding="utf-8")
    (tmp_path / "pyproject.toml").write_text(
        """
[tool.pydesktop]
name = "Demo"
version = "0.2.0"
entry = "main.py"
width = 500
height = 300
""".lstrip(),
        encoding="utf-8",
    )

    config = BuildConfig.from_project(tmp_path)

    assert config.name == "Demo"
    assert config.entry == tmp_path / "main.py"
    assert config.validate() == []


def test_build_config_reports_missing_entry(tmp_path: Path) -> None:
    (tmp_path / "pyproject.toml").write_text("[tool.pydesktop]\nentry = 'missing.py'\n")

    config = BuildConfig.from_project(tmp_path)

    assert config.validate() == [f"entry file does not exist: {tmp_path / 'missing.py'}"]


def test_patch_protocol_shape() -> None:
    patch = Patch("update_props", "node_1", {"value": "Updated"})

    assert patch.to_json() == {
        "operation": "update_props",
        "node_id": "node_1",
        "props": {"value": "Updated"},
    }


def test_cli_new_creates_project(tmp_path: Path) -> None:
    runner = CliRunner()

    result = runner.invoke(cli, ["new", str(tmp_path / "demo")])

    assert result.exit_code == 0
    assert (tmp_path / "demo" / "main.py").exists()
    assert (tmp_path / "demo" / "assets").is_dir()
    assert (tmp_path / "demo" / ".gitignore").exists()


def test_cli_doctor_reports_pass_warn_fail(tmp_path: Path) -> None:
    runner = CliRunner()
    with runner.isolated_filesystem(temp_dir=tmp_path):
        Path("pyproject.toml").write_text("[tool.pydesktop]\nentry = 'missing.py'\n")

        result = runner.invoke(cli, ["doctor"])

    assert result.exit_code == 0
    assert "FAIL" in result.output
    assert "WARN" in result.output or "PASS" in result.output



def test_inno_script_references_executable_folder(tmp_path: Path) -> None:
    installer = tmp_path / "dist" / "installer"
    installer.mkdir(parents=True)
    exe = tmp_path / "dist" / "Demo" / "Demo.exe"
    config = BuildConfig("Demo", "0.1.0", tmp_path / "main.py", None, 900, 600)

    script = write_inno_script(tmp_path, config, installer, exe)

    assert 'Source: "' in script.read_text(encoding="utf-8")


def test_renderer_assets_exist() -> None:
    renderer = renderer_path()

    assert (renderer / "index.html").exists()
    assert (renderer / "renderer.css").exists()
    assert (renderer / "renderer.js").exists()


def test_runtime_embeds_initial_tree_as_encoded_json() -> None:
    runtime = WebView2Runtime()

    html = runtime._html(Window("Safe", 300, 200, Text("</script>")))

    assert 'JSON.parse(atob("' in html
    assert "</script>" not in html.split("JSON.parse(atob(", 1)[1].split("));", 1)[0]


def test_build_includes_renderer_resources(tmp_path: Path, monkeypatch) -> None:
    commands: list[list[str]] = []
    (tmp_path / "main.py").write_text("print('hi')", encoding="utf-8")
    config = BuildConfig("Demo App", "0.1.0", tmp_path / "main.py", None, 900, 600)

    def run(command: list[str], cwd: Path, check: bool) -> None:
        commands.append(command)

    monkeypatch.setattr("pydesktop.build.windows.subprocess.run", run)
    monkeypatch.setattr("pydesktop.build.windows.shutil.which", lambda name: None)

    result = build_windows(tmp_path, config)

    assert "--collect-data" in commands[0]
    assert "pydesktop.renderer" in commands[0]
    assert "--exclude-module" in commands[0]
    assert result.installer_compiled is False
