# RelocateRename

A Python tool that automatically moves and renames files/folders based on user-defined rules.

## Overview

RelocateRename watches a folder and organises its contents according to rules you set up — no manual sorting needed. It comes with three entry points to suit different workflows.

## Usage

### `UI` — Rule Manager
Launch the graphical interface to create, edit, and manage your sorting rules.

```bash
python UI.py
```

Use this to define which files go where and how they should be renamed.

---

### `Main` — Background Sorter
Runs in the background and automatically sorts the target folder **every hour**.

```bash
python Main.py
```

Set this up to run on startup if you want fully hands-off, continuous organisation.

---

### `Sort` — Immediate Sort
Sorts the target folder **right now**, once.

```bash
python Sort.py
```

Useful when you want to trigger a sort on demand without waiting for the hourly cycle.

## License

MIT — see [LICENSE](LICENSE) for details.
