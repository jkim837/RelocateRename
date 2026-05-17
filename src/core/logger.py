# Responsible for setting up log files

import sys
import logging
from pathlib import Path

# get correct base dir whether running as script or exe
if getattr(sys, 'frozen', False):
    BASE_DIR = Path(sys.executable).parent / "src"
else:
    BASE_DIR = Path(__file__).parent.parent

LOGS_DIR = BASE_DIR / "logs"
LOGS_DIR.mkdir(exist_ok=True)

# log format
formatter = logging.Formatter("%(message)s - %(asctime)s")

# main log - everything
main_logger = logging.getLogger("main")
main_logger.setLevel(logging.INFO)
handler = logging.FileHandler(LOGS_DIR / "sorter.log")
handler.setFormatter(formatter)
main_logger.addHandler(handler)

# review log - uncertain moves only
review_logger = logging.getLogger("review")
review_logger.setLevel(logging.INFO)
handler = logging.FileHandler(LOGS_DIR / "review.log")
handler.setFormatter(formatter)
review_logger.addHandler(handler)