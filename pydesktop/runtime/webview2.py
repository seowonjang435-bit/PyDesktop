from __future__ import annotations

import base64
import json
from dataclasses import dataclass, field
from importlib import resources
from pathlib import Path

from pydesktop.protocol import Patch
from pydesktop.window import Window


@dataclass(slots=True)
class WebView2Runtime:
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
        try:
            payload = json.dumps(patch.to_json())
        except TypeError as exc:
            raise TypeError(f"Patch contains non-serializable values: {patch}") from exc
        script = f"window.PyDesktop.applyPatch({payload});"
        self._window.evaluate_js(script)

    def _html(self, window: Window) -> str:
        renderer = resources.files("pydesktop.renderer")
        html = (renderer / "index.html").read_text(encoding="utf-8")
        css = (renderer / "renderer.css").read_text(encoding="utf-8")
        js = (renderer / "renderer.js").read_text(encoding="utf-8")
        tree = base64.b64encode(json.dumps(window.to_tree()).encode("utf-8")).decode("ascii")
        return html.replace("/*PYDESKTOP_CSS*/", css).replace(
            "/*PYDESKTOP_JS*/",
            js.replace("__PYDESKTOP_TREE__", tree).replace(
                "__PYDESKTOP_DEBUG__",
                "true" if self.debug else "false",
            ),
        )


def renderer_path() -> Path:
    return Path(str(resources.files("pydesktop.renderer")))
