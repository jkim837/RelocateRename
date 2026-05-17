# Entry point - runs the sorter on a schedule with a system tray icon

import schedule
import time
import threading
import subprocess
import pystray
import core.logger
from PIL import Image, ImageDraw
from core.app_base import load_config, sort_and_notify
from core.mover import run_sorter


def create_icon_image():
    img = Image.new("RGB", (64, 64), color=(30, 20, 10))
    draw = ImageDraw.Draw(img)
    draw.rectangle([16, 16, 48, 48], fill=(200, 169, 110))
    return img


def run_scheduler():
    schedule.every(1).hours.do(sort_and_notify)
    while True:
        schedule.run_pending()
        time.sleep(60)


def open_ui():
    subprocess.Popen(
        ["pythonw", "-m", "ui.ui"],
        creationflags=0x08000000
    )


def main():
    config = load_config()

    run_sorter(config)

    thread = threading.Thread(target=run_scheduler, daemon=True)
    thread.start()

    menu = pystray.Menu(
        pystray.MenuItem("Sort Now", lambda icon, item: sort_and_notify()),
        pystray.MenuItem("Open UI", lambda icon, item: open_ui()),
        pystray.MenuItem("Exit", lambda icon, item: icon.stop())
    )

    icon = pystray.Icon("File Sorter", create_icon_image(), "File Sorter", menu)
    icon.run()


if __name__ == "__main__":
    main()