# Purpose
File Sorter is a personal automation tool I built to solve a specific, repetitive problem: files I download or generate tend to follow predictable naming patterns, and I was manually moving them into folders every time.
Rather than a general-purpose tool, this is deliberately scoped to my own use case — the rule types cover everything I actually need, and the numbering system lets me track the order files arrived over time. Because it contains personal folder paths and is tuned to my setup, it lives outside of version control rather than on a public repo. This is a sanitised version shared as a code sample.
The main goals beyond solving the problem were to keep the code clean and maintainable — specifically applying Single Responsibility Principle so that adding a new rule type, changing the numbering format, or swapping out config storage each touch exactly one file.

# File Sorter — Code Overview

A file sorting automation tool built in Python. This document covers architecture, design decisions, and how to extend the codebase.

---

## Architecture

The codebase is split into two layers — `core` for business logic and `ui` for the interface — with each module having a single responsibility.

```
src/
├── core/
│   ├── app_base.py       ← shared utilities (config path, popup, sort and notify)
│   ├── logger.py         ← log file setup
│   ├── printer.py        ← log message formatting
│   ├── sorter.py         ← rule matching
│   ├── mover.py          ← file moving and logging
│   ├── renamer.py        ← filename keyword stripping and numbering
│   ├── counter.py        ← counter persistence
│   └── reorganiser.py    ← gap closing in destination folders
│
└── ui/
    ├── ui.py             ← window and widgets
    ├── ui_actions.py     ← button and drag event handlers
    ├── rule_display.py   ← rule formatting for the listbox
    ├── rule_manager.py   ← rule CRUD and queries
    └── config_manager.py ← config load and save
```

---

## Single Responsibility

Each module has one reason to change:

| Module | Changes if... |
|---|---|
| `app_base.py` | Shared startup logic or config path resolution changes |
| `logger.py` | Log file setup or output location changes |
| `printer.py` | Log message formatting changes |
| `sorter.py` | A new rule match type is added |
| `mover.py` | File moving or logging behaviour changes |
| `renamer.py` | Keyword stripping or numbering format changes (e.g. `01_` → `001_`) |
| `counter.py` | Counter storage moves out of `config.json` |
| `reorganiser.py` | Reorganise logic changes (e.g. sort by date instead of number) |
| `rule_manager.py` | Rule data structure or query logic changes |
| `rule_display.py` | How rules are displayed in the UI changes |
| `config_manager.py` | How config is loaded or saved changes |
| `ui.py` | Window layout or widgets change |
| `ui_actions.py` | Button or drag behaviour changes |

---

## Core Modules

### `app_base.py`
Shared utilities used by both `main.py` and `sort_now.py` — config loading, popup display, and the `sort_and_notify` function that sorts and shows the result. Centralised here so neither entry point duplicates the logic.

### `logger.py`
Sets up two log file handlers — `sorter.log` for every move and `review.log` for uncertain and unmatched moves. Resolves the logs folder path correctly whether running as a Python script or a PyInstaller exe.

### `printer.py`
Formats and writes log messages. Each log type (`CERTAIN`, `UNCERTAIN`, `UNMATCHED`) has its own function that writes to the appropriate loggers. Kept separate from `mover.py` so log formatting can change without touching move logic.

### `sorter.py`
Matches a file against a rule. Supports six match types: `extension`, `starts_with`, `contains`, `regex`, `regex_start`, `keyword`. Returns a boolean, knows nothing about what happens after a match.

### `mover.py`
Moves a file to its destination and logs the result. Delegates naming to `renamer.py` — it calls `resolve_new_name` and gets a filename back without knowing how it was produced.

### `renamer.py`
Pure filename logic. Takes a file and a rule, returns a new filename. For `keyword` rules, strips the keyword from the start of the filename first. If `number` is true, prepends an auto-incrementing number after stripping.


### `counter.py`
Reads and writes counters stored in `config["counters"]`. On first access of a destination, scans the folder for the highest existing number and saves it — subsequent accesses read directly from config with no disk scan.


### `reorganiser.py`
Closes numbering gaps in a destination folder. Scans for numbered files, sorts by current number, renames sequentially, and updates the counter. Only processes destinations where the matching rule has `number: true` — delegates that check to `rule_manager.py`.

---

## Config Structure

`config.json` is the single source of truth for all runtime state.

```json
{
    "watch_folder": "...",
    "unmatched_folder": "...",
    "counters": {
        "C:/Destination": 6
    },
    "rules": [
        {
            "contains": "screenshot",
            "destination": "C:/Screenshots",
            "certain": false,
            "number": true
        },
        {
            "keyword": "abc",
            "destination": "C:/ABC",
            "certain": true,
            "number": false
        }
    ]
}
```

Every rule has `number` explicitly set (`true` or `false`) — no implicit defaults, always readable at a glance.

`counters` is populated automatically on first sort. Each key is a destination path, each value is the highest number used. Counters persist across sessions so numbering continues correctly without rescanning.

---

## Rule Types

| Type | Example | Matches | Extra behaviour |
|---|---|---|---|
| `extension` | `.pdf` | any file ending in `.pdf` | — |
| `starts_with` | `invoice_` | files starting with `invoice_` | — |
| `contains` | `screenshot` | files with `screenshot` anywhere in name | — |
| `regex` | `\\d{4}` | files matching a regex pattern anywhere | — |
| `regex_start` | `\\[.*\\]` | files matching a regex pattern from start | — |
| `keyword` | `abc` | files starting with `abc` | keyword stripped from filename after move |

Each rule also has:
- `certain: true/false` — certain moves log to `sorter.log` only; uncertain log to both
- `number: true/false` — if true, file is prefixed with an auto-incrementing number (e.g. `01_filename.txt`)

---

## Running Directly

```bash
cd src
python -m ui.ui      # open rule manager
python main.py       # run background sorter
python sort_now.py   # sort once and exit
```

---

## Dependencies

```bash
python -m pip install schedule pystray pillow
```