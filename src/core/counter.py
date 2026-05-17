# Responsible for reading, writing, and initialising counters in config.
# Counters are stored under config["counters"][destination] = highest number used.

import re
from pathlib import Path


def get_counter(config, destination):
    counters = config.setdefault("counters", {})
    if destination not in counters:
        counters[destination] = _scan_highest(destination)
    return counters[destination]


def increment_counter(config, destination):
    counter = get_counter(config, destination)
    next_num = counter + 1
    config["counters"][destination] = next_num
    return next_num


def set_counter(config, destination, value):
    config.setdefault("counters", {})[destination] = value


def _scan_highest(destination):
    folder = Path(destination)
    if not folder.exists():
        return 0
    highest = 0
    pattern = re.compile(r"^(\d{2})_")
    for f in folder.iterdir():
        match = pattern.match(f.name)
        if match:
            highest = max(highest, int(match.group(1)))
    return highest
