# Rename Plan

Date: 2026-07-31

This plan prepares a future rename after the user approves a final name. It does not rename
directories, imports, commands, package metadata, or public API in this branch.

The examples below use the recommended placeholder:

```text
Brand: PyDeskora
PyPI: pydeskora
Import: pydeskora
CLI: pydeskora
Repository: PyDeskora
```

Replace those values with the approved final name before executing the plan.

## Backward Compatibility Decision

- Prefer a complete rename because the project is pre-public-release.
- Do not add a deprecated `pydesktop` import alias unless external users or dependencies are
  discovered before release.
- Do not document the old name after the rename except in a short migration note.
- Existing docs and examples should use only the approved new name.
- If a public release happens before rename approval, revisit this decision and consider a
  temporary compatibility package or alias.

## Change Target Inventory

### Directories

| Current | Future example | Notes |
| --- | --- | --- |
| `pydesktop/` | `pydeskora/` | Main import package. |
| `pydesktop/renderer/` | `pydeskora/renderer/` | Package data path must move with package. |
| `pydesktop/build/`, `runtime/`, `system/`, `ui/` | Same subpaths under new package | Internal imports all update together. |

### Imports

- Replace internal imports from `pydesktop.*` to the approved import package.
- Replace example imports in `examples/**/main.py`.
- Replace test imports and monkeypatch paths in `tests/*.py`.
- Replace README code snippets and generated project templates.
- Replace `importlib.metadata.version("pydesktop")` with the approved PyPI distribution name.

### CLI

- Replace `[project.scripts] pydesktop = "pydesktop.cli:main"` with the approved command and
  module path.
- Replace CLI examples in README, CONTRIBUTING, GitHub Actions, and release docs.
- Replace generated app dependencies and usage strings in `pydesktop/cli.py` after the package
  directory is renamed.

### Package Metadata

- `[project].name`
- `[project].authors` if brand-specific
- `[project.urls]` repository and issue URLs
- `[tool.hatch.build.targets.wheel].packages`
- renderer artifact paths
- classifiers remain unless platform scope changes

### Project Config Namespace

- Rename `[tool.pydesktop]` to `[tool.<approved-import>]`.
- Update `BuildConfig.from_project()` to read the new namespace.
- Because there is no public release yet, do not support both old and new config tables unless
  external adopters are found.

### Runtime And Renderer Internals

- Rename `window.PyDesktop` in renderer JavaScript.
- Rename `__PYDESKTOP_TREE__`, `__PYDESKTOP_DEBUG__`, `PYDESKTOP_CSS`, and `PYDESKTOP_JS`
  placeholders to approved internal constants.
- Rename `pydesktop_reaction` context variable.
- Rename default error log file `pydesktop-errors.log`.
- Update PyInstaller `--hidden-import` and `--collect-data` targets.

### Documentation

- README title, install instructions, code snippets, CLI examples, status table, and roadmap.
- CONTRIBUTING setup commands.
- SECURITY project name.
- CHANGELOG project heading and initial release text.
- `implementation_plan.md` or replace it with a neutral architecture plan.
- `docs/naming-audit.md` can either be archived or superseded by this audit.
- `docs/name-candidates.md`, `docs/identity-audit.md`, and this file should remain as pre-release
  decision records.

### Tests

- Update import statements.
- Update config snippets from `[tool.pydesktop]`.
- Update CLI invocation expectations.
- Update renderer resource package assertions.
- Update monkeypatch paths such as `pydesktop.build.windows.subprocess.run`.
- Keep the existing coverage level at or above current baseline.

## Suggested Rename Automation Structure

Create a temporary script, run it once, inspect the diff, then delete the script before merge:

```text
scripts/rename_project.py
```

Recommended responsibilities:

1. Validate the approved names:
   - brand is display-safe
   - distribution/import/CLI are lowercase ASCII
   - import is a valid Python identifier
   - no path exists at the destination package directory
2. Move the package directory.
3. Apply structured text replacements from a mapping.
4. Rename `[tool.pydesktop]` tables in TOML snippets and tests.
5. Print a post-run checklist instead of committing automatically.

Suggested mapping:

```text
PyDesktop -> PyDeskora
pydesktop -> pydeskora
PYDESKTOP -> PYDESKORA
py-desktop -> py-deskora
```

Use structured TOML edits for `pyproject.toml` if the final rename is implemented by a script.
Broad text replacement is acceptable only for generated docs after code/config files are reviewed.

## Migration Guide Draft

### Summary

The project was renamed before the first public release to avoid collision with the existing
PyPI `pydesktop` project and reduce GitHub/search ambiguity.

### Application Changes

```python
# Before
from pydesktop import App, Window, state
from pydesktop.ui import Button, Column, Text

# After
from pydeskora import App, Window, state
from pydeskora.ui import Button, Column, Text
```

### Project Config

```toml
# Before
[tool.pydesktop]

# After
[tool.pydeskora]
```

### CLI

```powershell
# Before
pydesktop new demo
pydesktop build

# After
pydeskora new demo
pydeskora build
```

### Compatibility

No `pydesktop` alias is planned for the initial public release unless user evidence appears before
release. Users should update imports, config tables, dependencies, and CLI commands directly.

## Verification After Rename

Run at minimum:

```bash
python -m pip install -e .[dev]
python -m ruff check .
python -m compileall -q <new_package> examples tests
python -m pytest -q
python -m build
```

Then install the wheel into a clean environment and verify:

```bash
<new-cli> --help
python -c "from <new_package> import App, Window, state, component"
python -c "from <new_package>.ui import Text, Button, Input, Image, Row, Column, Spacer, Dynamic"
```
