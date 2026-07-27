# PyDesktop Naming Audit

Date: 2026-07-28

This audit records publication and naming risks for the temporary project name
`PyDesktop` and Python package name `pydesktop`. It does not rename the project.

## PyPI

- `pydesktop` is already published on PyPI.
- The current PyPI project reports version `0.0.1` and summary `Desktop Entry parser`.
- This repository should not publish to PyPI as `pydesktop` unless ownership, transfer, or
  another distribution-name decision is resolved first.

## GitHub

GitHub repository search for `pydesktop` in repository names returned multiple existing
projects, including:

- `eight04/pyDesktop3`: simple desktop integration for Python.
- `MatiasGoyaCampanella/PyDesktop`
- `takumihayashi2018/PyDesktop`
- `RollinHugo/pydesktop`
- `Godbito/PyDesktop`
- `Flipp3rrr/PyDesktop`

The current repository `seowonjang435-bit/PyDesktop` is also present in those results.

## Python Import Name

The import package name `pydesktop` can work locally, but publishing under the same
distribution name would conflict with the existing PyPI project. A future release should
decide whether to rename the distribution, rename the import package, or coordinate a PyPI
name transfer.

## Trademark And Confusion Risk

No formal trademark clearance was performed. The name is descriptive and already appears in
several software repositories, so there is a practical confusion risk for package discovery,
documentation, and issue reports. Perform a fuller legal and package-index review before a
public package release.
