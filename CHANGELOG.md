# Changelog

## [0.1.0] - Unreleased

### Added

- Initial Python public API with `App`, `Window`, `state`, and `component`.
- UI components: `Text`, `Button`, `Input`, `Image`, `Row`, `Column`, `Spacer`, and `Dynamic`.
- Reactive state dependency tracking with partial UI patch generation.
- Event bridge for sync and async Python handlers.
- Internal WebView2 renderer using `pywebview`.
- Windows helpers for notifications, clipboard, file/folder dialogs, and window controls.
- CLI commands for project creation, running, diagnostics, and building.
- PyInstaller one-dir build support and Inno Setup script generation.
- Counter, Notes, and File Viewer examples.
- Cross-platform core test workflow.

### Changed

- Hardened state subscriptions, event error reporting, renderer patch validation, and CLI diagnostics.

### Known Limitations

- Windows is the only supported runtime target.
- Installer compilation requires Inno Setup.
- Hot reload is planned but not implemented.
- Clean Windows VM validation is not automated yet.
