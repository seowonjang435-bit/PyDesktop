# PyDesktop v0.1 Implementation Plan

## Scope

Build a Windows-first Python desktop framework with a Python-only public API:
UI components, state-driven partial patches, event handling, WebView2/pywebview runtime,
Windows system helpers, CLI scaffolding, PyInstaller build support, examples, tests, and docs.

## Phases

1. Create package metadata and strict project skeleton.
2. Implement serializable UI nodes and style validation.
3. Implement state dependency tracking and patch generation for callable props.
4. Implement sync/async event registration and dispatch with error records.
5. Implement App, Window, runtime abstraction, and pywebview-backed renderer.
6. Implement Windows system helpers for notification, clipboard, dialogs, and window controls.
7. Implement CLI commands: new, run, build, doctor.
8. Add Counter, Notes, and File Viewer examples.
9. Add pytest coverage for core behavior, protocol, events, CLI config, and build config.
10. Verify editable install, tests, scaffold command, doctor, and build command.

## Verification Strategy

- Unit tests cover UI nodes, serialization, children handling, state updates, dependency tracking,
  patch generation, events, style validation, protocol messages, and build config parsing.
- CLI tests use isolated temporary projects.
- Manual QA uses CLI surfaces in this workspace. Full clean-machine `.exe` validation is recorded as
  an environment limitation when an external clean Windows VM is unavailable.
