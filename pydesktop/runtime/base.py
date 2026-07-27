from typing import Protocol

from pydesktop.protocol import Patch
from pydesktop.window import Window


class Runtime(Protocol):
    def run(self, window: Window, bridge: object) -> None:
        ...

    def apply_patch(self, patch: Patch) -> None:
        ...
