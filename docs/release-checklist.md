# v0.1.0-rc1 Public Release Checklist

Use this checklist after the final project name is approved and the rename branch is merged.

## Identity

- [ ] Final name approved in writing.
- [ ] Repository renamed to the approved brand.
- [ ] PyPI distribution name reserved or confirmed available immediately before release.
- [ ] Package/import/CLI names match unless a documented package-index constraint requires a split.
- [ ] Old `PyDesktop` / `pydesktop` references removed from public docs, examples, and templates.
- [ ] No unnecessary backward-compatibility alias remains for pre-release names.

## Rename Verification

- [ ] Package directory renamed.
- [ ] Python imports renamed.
- [ ] CLI entry point renamed.
- [ ] `[tool.<name>]` project config table renamed.
- [ ] Renderer package data paths renamed.
- [ ] Runtime JavaScript globals/placeholders renamed.
- [ ] Examples renamed and runnable.
- [ ] Tests renamed and passing.
- [ ] Migration guide reviewed.

## Clean Install And Tests

- [ ] Create clean virtual environment.
- [ ] `python -m pip install -e .[dev]`
- [ ] `python -m ruff check .`
- [ ] Python 3.11 tests pass.
- [ ] Python 3.12 tests pass.
- [ ] `python -m compileall -q <package> examples tests`
- [ ] `python -m pytest -q`
- [ ] Coverage report reviewed.

## Packaging

- [ ] `python -m build` creates wheel and sdist.
- [ ] Wheel installs in a separate clean virtual environment.
- [ ] CLI help works from installed wheel.
- [ ] Public core imports work from installed wheel.
- [ ] Public UI imports work from installed wheel.
- [ ] Renderer HTML/CSS/JavaScript package data exists in installed wheel.
- [ ] License included in wheel and sdist.
- [ ] README included in sdist and wheel metadata.

## Windows Build

- [ ] Windows executable build succeeds.
- [ ] Generated `.exe` launches for at least 5 seconds.
- [ ] Process exits or can be stopped cleanly.
- [ ] No child processes remain after failed builds.
- [ ] Installer script generation succeeds.
- [ ] Inno Setup installer compile succeeds.
- [ ] NSIS path either documented as unsupported or verified if kept as a target.
- [ ] Clean Windows VM install and run verified.

## Docs And Release Assets

- [ ] README examples executed.
- [ ] Screenshot captured for Counter or Notes example.
- [ ] Docs site or hosted documentation prepared.
- [ ] Changelog updated for `v0.1.0-rc1`.
- [ ] Security policy reflects release support branch.
- [ ] Name audit and rename plan linked from release notes if useful.

## Release Publication

- [ ] GitHub Actions green on release branch.
- [ ] Version bumped to `0.1.0rc1` or chosen release candidate scheme.
- [ ] Git tag created and pushed.
- [ ] GitHub Release draft prepared.
- [ ] TestPyPI upload succeeds.
- [ ] TestPyPI install and smoke checks pass.
- [ ] Production PyPI upload succeeds.
- [ ] Production PyPI install and smoke checks pass.
- [ ] GitHub Release published with artifacts and notes.
