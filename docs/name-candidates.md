# Name Candidates

Date: 2026-07-31

This document evaluates possible replacement names for the temporary `PyDesktop` /
`pydesktop` identity. No rename is applied in this branch.

## Evidence Sources And Limits

- PyPI availability was checked with `https://pypi.org/pypi/<name>/json`.
  - `404` means no current project JSON was returned at check time.
  - `200` means a project already exists and should be treated as unavailable.
- GitHub conflict was checked with the public repository search API for the first batch.
  GitHub rate-limited later unauthenticated searches with `403`, so those entries are
  marked `Unverified/API limited` instead of being claimed as clear.
- Web search spot checks were used for a few names, but no legal trademark search was
  performed. Trademark/confusion risk remains a product/legal review item.

## Candidate Table

| Brand name | PyPI name | Import name | CLI command | PyPI availability | GitHub conflict | Search ambiguity | Trademark/confusion risk | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DeskletPy | `deskletpy` | `deskletpy` | `deskletpy` | Available by PyPI 404 | Low: one nearby `DeskletPyQt` hit | Medium: "desklet" is a known desktop-widget term | Medium | Clear Python signal, but less polished as a brand. |
| Framelet | `framelet` | `framelet` | `framelet` | Available by PyPI 404 | High: 26 GitHub hits, mostly ML/math | High | Medium | Memorable, but not desktop-specific and already used in research contexts. |
| Windowloom | `windowloom` | `windowloom` | `windowloom` | Available by PyPI 404 | None found by GitHub API | Low/medium | Low/medium | Strong "weave windows into apps" metaphor; unique enough for search. |
| Velora | `velora` | `velora` | `velora` | Unavailable: PyPI 200 | High: 3,270 GitHub hits | High | Medium/high | Attractive brand, but already taken and too ambiguous. |
| PyVelora | `pyvelora` | `pyvelora` | `pyvelora` | Unavailable: PyPI 200 | Low: one GitHub hit | Medium | Medium | Python signal, but PyPI is already taken. |
| Lumora | `lumora` | `lumora` | `lumora` | Available by PyPI 404 | High: 1,605 GitHub hits | High | Medium/high | Pleasant brand, but crowded search space. |
| PyLumora | `pylumora` | `pylumora` | `pylumora` | Available by PyPI 404 | None found by GitHub API | Low/medium | Medium | Available and Python-coded, but weaker desktop clarity. |
| Deskora | `deskora` | `deskora` | `deskora` | Available by PyPI 404 | Medium: 24 GitHub hits, including exact names | Medium | Medium | Desktop cue is strong, but exact GitHub overlap exists. |
| PyDeskora | `pydeskora` | `pydeskora` | `pydeskora` | Available by PyPI 404 | None found by GitHub API | Low | Low/medium | Best blend of Python signal, desktop cue, and observed availability. |
| Apploom | `apploom` | `apploom` | `apploom` | Available by PyPI 404 | Medium: 14 GitHub hits | Medium | Medium | Good app-building metaphor; less Python-specific. |
| PyApploom | `pyapploom` | `pyapploom` | `pyapploom` | Available by PyPI 404 | Unverified/API limited | Low/medium | Medium | Python signal and app metaphor, but GitHub conflict could not be verified. |
| Winora | `winora` | `winora` | `winora` | Available by PyPI 404 | Unverified/API limited | Medium | Medium/high | Windows cue is clear but may constrain future macOS/Linux positioning. |
| PyWinora | `pywinora` | `pywinora` | `pywinora` | Available by PyPI 404 | Unverified/API limited | Medium | Medium/high | Python + Windows cue, but too Windows-specific for eventual cross-platform work. |
| Deskweave | `deskweave` | `deskweave` | `deskweave` | Available by PyPI 404 | Unverified/API limited | Medium: "weave" is crowded | Medium | Good metaphor, but search results around "weave" are noisy. |
| PyDeskweave | `pydeskweave` | `pydeskweave` | `pydeskweave` | Available by PyPI 404 | Unverified/API limited | Low/medium | Low/medium | Distinct and descriptive, but slightly long. |
| Viewloom | `viewloom` | `viewloom` | `viewloom` | Available by PyPI 404 | Unverified/API limited | Medium | Medium | UI/view cue is useful, but less obviously desktop. |
| PyViewloom | `pyviewloom` | `pyviewloom` | `pyviewloom` | Available by PyPI 404 | Unverified/API limited | Low/medium | Medium | Python signal helps; "view" may imply web/frontend rather than desktop. |
| Windowforge | `windowforge` | `windowforge` | `windowforge` | Available by PyPI 404 | Unverified/API limited | Medium | Medium | Very clear technical meaning, but "forge" is common in developer tools. |
| PyWindowforge | `pywindowforge` | `pywindowforge` | `pywindowforge` | Available by PyPI 404 | Unverified/API limited | Low/medium | Medium | Clear but long; good fallback if shorter names are rejected. |
| PaneForge | `paneforge` | `paneforge` | `paneforge` | Unavailable: PyPI 200 placeholder | Unverified/API limited | Medium | Medium | Good UI metaphor, but PyPI is already occupied. |
| PyPaneForge | `pypaneforge` | `pypaneforge` | `pypaneforge` | Available by PyPI 404 | Unverified/API limited | Low/medium | Medium | Descriptive but long and less elegant. |
| AppForgePy | `appforgepy` | `appforgepy` | `appforgepy` | Available by PyPI 404 | Unverified/API limited | Medium/high | Medium/high | "AppForge" is generic and likely crowded. |
| DeskPilot | `deskpilot` | `deskpilot` | `deskpilot` | Available by PyPI 404 | Unverified/API limited | Medium | Medium | Memorable, but "pilot" suggests automation/assistant more than UI framework. |
| PyDeskPilot | `pydeskpilot` | `pydeskpilot` | `pydeskpilot` | Available by PyPI 404 | Unverified/API limited | Low/medium | Medium | Python + desktop cue, but "pilot" positioning is off-target. |
| FramePilot | `framepilot` | `framepilot` | `framepilot` | Available by PyPI 404 | Unverified/API limited | Medium | Medium | Good framework hint, but less desktop-specific. |
| PyFramePilot | `pyframepilot` | `pyframepilot` | `pyframepilot` | Available by PyPI 404 | Unverified/API limited | Low/medium | Medium | Available-looking fallback, but weaker brand expansion. |
| WindowNest | `windownest` | `windownest` | `windownest` | Available by PyPI 404 | Unverified/API limited | Medium | Medium | Friendly desktop metaphor, but can imply window management rather than app framework. |
| PyWindowNest | `pywindownest` | `pywindownest` | `pywindownest` | Available by PyPI 404 | Unverified/API limited | Low/medium | Medium | Clear but long. |
| CanvasDesk | `canvasdesk` | `canvasdesk` | `canvasdesk` | Available by PyPI 404 | Unverified/API limited | Medium | Medium | UI-building cue, but may imply drawing/canvas APIs. |
| PyCanvasDesk | `pycanvasdesk` | `pycanvasdesk` | `pycanvasdesk` | Available by PyPI 404 | Unverified/API limited | Low/medium | Medium | Descriptive, but too long for a primary CLI. |

## Scoring Method

| Criterion | Weight |
| --- | ---: |
| Memorability | 20 |
| Technical clarity | 15 |
| PyPI availability | 20 |
| Searchability | 15 |
| CLI usability | 10 |
| Import usability | 10 |
| Brand expansion | 10 |

## Top 5 Recommendation

| Rank | Brand | PyPI | Import | CLI | Score | Why |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | PyDeskora | `pydeskora` | `pydeskora` | `pydeskora` | 89 | PyPI 404, no GitHub hits returned, strong Python + desktop cue, short enough for imports and CLI. |
| 2 | Windowloom | `windowloom` | `windowloom` | `windowloom` | 86 | PyPI 404 and no GitHub hits returned; memorable brand with a window-building metaphor. |
| 3 | PyLumora | `pylumora` | `pylumora` | `pylumora` | 82 | PyPI 404 and no GitHub hits returned; clean Python brand, but weaker desktop clarity. |
| 4 | PyDeskweave | `pydeskweave` | `pydeskweave` | `pydeskweave` | 78 | PyPI 404 and distinctive; longer CLI/import and GitHub search was API-limited. |
| 5 | DeskletPy | `deskletpy` | `deskletpy` | `deskletpy` | 76 | PyPI 404 and only one nearby GitHub result; clear Python signal but less polished than top choices. |

## Primary Recommendation

```text
Brand: PyDeskora
PyPI package: pydeskora
Python import: pydeskora
CLI: pydeskora
Repository: PyDeskora
Tagline: Build Windows desktop apps with pure Python.
```

## Why PyDeskora Is First

`PyDeskora` is the safest observed choice in this pass because it keeps Python identity,
suggests desktop software, avoids the already-taken `pydesktop` PyPI distribution, and had no
GitHub repository-name hits in the public API result. It is also short enough that using one
name across brand, PyPI, import, CLI, and repository is practical.

Before final approval, run one last PyPI/GitHub/web/trademark pass for the selected name
because public indexes can change and this audit is not legal clearance.
