# Responsible for closing numbering gaps in a destination folder.
# Only changes if the reorganise logic changes (e.g. sort by date instead of current number).

import re
from pathlib import Path
from core.counter import set_counter
from ui.rule_manager import is_numbered_destination


def reorganise_folder(config, destination):
    if not is_numbered_destination(config, destination):
        return

    folder = Path(destination)
    if not folder.exists():
        return

    pattern = re.compile(r"^(\d{2})_(.+)$")
    numbered = []

    for f in sorted(folder.iterdir()):
        match = pattern.match(f.name)
        if match:
            numbered.append((int(match.group(1)), f))

    numbered.sort(key=lambda x: x[0])

    for new_num, f in enumerate(numbered, start=1):
        new_name = f"{new_num:02d}_" + pattern.match(f[1].name).group(2)
        new_path = folder / new_name
        if f[1] != new_path:
            f[1].rename(new_path)

    set_counter(config, destination, len(numbered))


def reorganise_all(config):
    for destination in config.get("counters", {}):
        reorganise_folder(config, destination)