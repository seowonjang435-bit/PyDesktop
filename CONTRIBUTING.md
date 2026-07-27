# Contributing

Thanks for helping improve PyDesktop.

## Development Setup

```powershell
git clone https://github.com/seowonjang435-bit/PyDesktop
cd PyDesktop
python -m pip install -e .[dev]
```

## Checks

Run these before opening a pull request:

```powershell
python -m compileall -q pydesktop examples tests
python -m pytest -q
```

On Windows, also run a packaging smoke test from a temporary directory:

```powershell
pydesktop new demo
cd demo
pydesktop doctor
pydesktop build
```

Do not commit virtual environments, build outputs, generated executables, installer files,
SQLite databases, local IDE settings, secrets, or temporary demo projects.

## Pull Requests

- Keep changes focused and explain user-visible behavior.
- Include tests for framework behavior changes.
- Update README or examples when public API changes.
- Use draft pull requests for incomplete work.
