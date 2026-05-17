import sys
import json
from pathlib import Path


def _get_config_path():
    if getattr(sys, 'frozen', False):
        # running as exe — sys.executable is the exe
        return Path(sys.executable).parent / "src" / "config.json"
    else:
        # running as python script — __file__ is config_manager.py in src/ui/
        return Path(__file__).parent.parent / "config.json"

CONFIG_PATH = _get_config_path()


def load_config():
    return json.loads(CONFIG_PATH.read_text())


def save_config(config):
    CONFIG_PATH.write_text(json.dumps(config, indent=4, ensure_ascii=False))