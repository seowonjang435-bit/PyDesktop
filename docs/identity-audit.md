# Project Identity Audit

Date: 2026-07-31

This audit documents where the current temporary names `PyDesktop`, `pydesktop`,
`py-desktop`, and `PYDESKTOP` appear before a public release rename. It is based on
tracked repository files after fast-forwarding `chore/project-identity` to the current
`feat/initial-framework` framework state at `6062f0e`.

## Current Names

| Form | Current role | Notes |
| --- | --- | --- |
| `PyDesktop` | Product brand, README title, renderer title, docs prose | Human-facing brand. |
| `pydesktop` | PyPI distribution, import package, CLI command, config namespace | Highest-risk collision: PyPI already has a separate `pydesktop` project. |
| `py-desktop` | Not found in tracked files | Only include in future redirects/search terms if the chosen name needs it. |
| `PYDESKTOP` | Renderer placeholders and JavaScript globals | Internal runtime constants, not public API. |

## Usage By Surface

| Surface | Current usage | Files |
| --- | --- | --- |
| Python package directory | Import package root is `pydesktop/` | `pydesktop/**` |
| Python imports | Internal, examples, tests, README snippets import from `pydesktop` | `pydesktop/*.py`, `pydesktop/**/*.py`, `examples/**/main.py`, `tests/*.py`, `README.md` |
| CLI entry point | Console script command is `pydesktop` | `pyproject.toml`, `.github/workflows/test.yml`, `README.md`, `CONTRIBUTING.md`, `pydesktop/cli.py` templates |
| PyPI distribution metadata | `[project].name = "pydesktop"` | `pyproject.toml` |
| Package data | `pydesktop.renderer` resource package and `pydesktop/renderer/*` artifacts | `pyproject.toml`, `pydesktop/build/windows.py`, `pydesktop/runtime/webview2.py` |
| Project config namespace | App projects use `[tool.pydesktop]` | `README.md`, `examples/*/pyproject.toml`, `tests/test_config_cli.py`, `pydesktop/cli.py`, `pydesktop/build/config.py` |
| Generated project templates | New projects import `pydesktop`, depend on `pydesktop`, and use `[tool.pydesktop]` | `pydesktop/cli.py` |
| Examples | Example packages are named `pydesktop-counter`, `pydesktop-notes`, `pydesktop-file-viewer` | `examples/*/pyproject.toml` |
| Documentation | Brand, repo URL, install commands, CLI commands, config snippets | `README.md`, `CONTRIBUTING.md`, `SECURITY.md`, `CHANGELOG.md`, `implementation_plan.md`, `docs/naming-audit.md` |
| GitHub Actions | Compile path and CLI smoke commands use `pydesktop` | `.github/workflows/test.yml` |
| Installer/build metadata | PyInstaller collects `pydesktop.renderer`; generated executable name comes from `[tool.pydesktop].name` | `pydesktop/build/windows.py`, `pydesktop/build/config.py`, `pydesktop/cli.py` |
| Runtime globals | JavaScript uses `window.PyDesktop`; HTML replacement tokens use `PYDESKTOP` | `pydesktop/renderer/index.html`, `pydesktop/renderer/renderer.js`, `pydesktop/runtime/webview2.py` |
| Runtime/logging names | Error log file and context variable include `pydesktop` | `.gitignore`, `pydesktop/events.py`, `pydesktop/state.py` |
| Executable names | Generated app executable uses user app name, not framework brand | `pydesktop/build/windows.py`, tests |
| Environment variables | No project-specific environment variables found | N/A |
| Internal protocol identifiers | Protocol operations are name-neutral; renderer globals are brand-specific | `pydesktop/protocol.py`, `pydesktop/renderer/renderer.js` |

## Rename Risk Summary

- A full rename touches public package/import/CLI/config surfaces plus many internal imports.
- The repo is still pre-public-release, so a clean rename is preferable to compatibility aliases.
- The renderer global `window.PyDesktop` and `PYDESKTOP_*` placeholders are internal, but they should be renamed with the package to avoid long-term identity drift.
- The `[tool.pydesktop]` config table is public-facing and should change with the CLI/import name.
- The generated project template is a high-priority rename surface because new users will copy it first.
