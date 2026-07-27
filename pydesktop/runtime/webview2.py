from __future__ import annotations

from dataclasses import dataclass, field
from importlib import resources
import json
from pathlib import Path

from pydesktop.protocol import Patch
from pydesktop.window import Window


@dataclass(slots=True)
class WebView2Runtime:  # noqa: MUTABLE_OK
    debug: bool = True
    _window: object | None = None
    patches: list[Patch] = field(default_factory=list)

    def run(self, window: Window, bridge: object) -> None:
        import webview

        html = self._html(window)
        self._window = webview.create_window(
            window.title,
            html=html,
            width=window.width,
            height=window.height,
            js_api=bridge,
        )
        webview.start(debug=self.debug)

    def apply_patch(self, patch: Patch) -> None:
        self.patches.append(patch)
        if self._window is None:
            return
        script = f"window.PyDesktop.applyPatch({json.dumps(patch.to_json())});"
        self._window.evaluate_js(script)

    def _html(self, window: Window) -> str:
        renderer = resources.files("pydesktop.renderer")
        html = (renderer / "index.html").read_text(encoding="utf-8")
        css = (renderer / "renderer.css").read_text(encoding="utf-8")
        js = (renderer / "renderer.js").read_text(encoding="utf-8")
        tree = json.dumps(window.to_tree())
        return html.replace("/*PYDESKTOP_CSS*/", css).replace(
            "/*PYDESKTOP_JS*/",
            js.replace("__PYDESKTOP_TREE__", tree),
        )


def renderer_path() -> Path:
    return Path(str(resources.files("pydesktop.renderer")))
