import shutil
from pathlib import Path
from core.sorter import matches_rule
from core.renamer import resolve_new_name
from core.printer import log_certain, log_uncertain, log_unmatched


def move_item(item, destination, certain, rule, config):
    destination.mkdir(parents=True, exist_ok=True)
    new_name = resolve_new_name(item, rule, config)

    shutil.move(item, destination / new_name)

    if certain:
        log_certain(item, destination)
    else:
        log_uncertain(item, destination)


def move_unmatched(item, unmatched_folder):
    unmatched_folder.mkdir(parents=True, exist_ok=True)
    shutil.move(item, unmatched_folder / item.name)
    log_unmatched(item, unmatched_folder)


def run_sorter(config):
    watch_folder = Path(config["watch_folder"])
    unmatched_folder = Path(config["unmatched_folder"])

    for item in watch_folder.iterdir():
        matched = False
        for rule in config["rules"]:
            if matches_rule(item, rule):
                destination = Path(rule["destination"])
                move_item(item, destination, rule["certain"], rule, config)
                matched = True
                break

        if not matched:
            move_unmatched(item, unmatched_folder)
