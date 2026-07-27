from dataclasses import dataclass
from pathlib import Path
import tomllib


@dataclass(frozen=True, slots=True)
class BuildConfig:
    name: str
    version: str
    entry: Path
    icon: Path | None
    width: int
    height: int

    @classmethod
    def from_project(cls, root: Path) -> "BuildConfig":
        data = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8"))
        tool = data.get("tool", {})
        pydesktop = tool.get("pydesktop", {})
        entry = root / str(pydesktop.get("entry", "main.py"))
        icon_value = pydesktop.get("icon")
        icon = root / str(icon_value) if icon_value else None
        return cls(
            name=str(pydesktop.get("name", root.name)),
            version=str(pydesktop.get("version", "0.1.0")),
            entry=entry,
            icon=icon,
            width=int(pydesktop.get("width", 900)),
            height=int(pydesktop.get("height", 600)),
        )

    def validate(self) -> list[str]:
        errors: list[str] = []
        if not self.entry.exists():
            errors.append(f"entry file does not exist: {self.entry}")
        if self.icon is not None and not self.icon.exists():
            errors.append(f"icon file does not exist: {self.icon}")
        return errors
