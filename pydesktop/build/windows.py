import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path

from pydesktop.build.config import BuildConfig


@dataclass(frozen=True, slots=True)
class BuildResult:
    exe_path: Path
    installer_dir: Path
    installer_script: Path
    installer_compiled: bool


def build_windows(root: Path, config: BuildConfig) -> BuildResult:
    dist = root / "dist"
    installer_dir = dist / "installer"
    installer_dir.mkdir(parents=True, exist_ok=True)
    command = [
        "pyinstaller",
        "--noconfirm",
        "--clean",
        "--name",
        config.name,
        "--windowed",
        "--hidden-import",
        "pydesktop.renderer",
        "--collect-data",
        "pydesktop.renderer",
        str(config.entry),
    ]
    for module in ("PyQt5", "PyQt6", "PySide2", "PySide6", "gi"):
        command.extend(["--exclude-module", module])
    if config.icon is not None:
        command.extend(["--icon", str(config.icon)])
    subprocess.run(command, cwd=root, check=True)
    exe_path = dist / config.name / f"{config.name}.exe"
    script = write_inno_script(root, config, installer_dir, exe_path)
    compiler = shutil.which("ISCC.exe") or shutil.which("ISCC")
    compiled = False
    if compiler is not None:
        subprocess.run([compiler, str(script)], cwd=root, check=True)
        compiled = True
    return BuildResult(exe_path, installer_dir, script, compiled)


def write_inno_script(root: Path, config: BuildConfig, installer_dir: Path, exe_path: Path) -> Path:
    script = installer_dir / f"{config.name}.iss"
    content = f"""
[Setup]
AppName={config.name}
AppVersion={config.version}
DefaultDirName={{autopf}}\\{config.name}
DefaultGroupName={config.name}
OutputDir={installer_dir}
OutputBaseFilename={config.name}-setup

[Files]
Source: "{exe_path.parent}\\*"; DestDir: "{{app}}"; Flags: recursesubdirs

[Icons]
Name: "{{group}}\\{config.name}"; Filename: "{{app}}\\{config.name}.exe"
""".lstrip()
    script.write_text(content, encoding="utf-8")
    return script
