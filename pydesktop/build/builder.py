from pathlib import Path

from pydesktop.build.config import BuildConfig
from pydesktop.build.windows import BuildResult, build_windows


def build_project(root: Path) -> BuildResult:
    config = BuildConfig.from_project(root)
    errors = config.validate()
    if errors:
        raise RuntimeError("; ".join(errors))
    return build_windows(root, config)
