# Shared base utilities for all entry point scripts

import sys
import json
import threading
import tkinter as tk
from tkinter import messagebox
from pathlib import Path



def get_base_dir():
    if getattr(sys, 'frozen', False):
        # running as exe - look in src/ folder next to exe
        return Path(sys.executable).parent / "src"
    else:
        # running as script - look in same folder as app_base.py's parent
        return Path(__file__).parent.parent


def load_config():
    return json.loads((get_base_dir() / "config.json").read_text())


def show_popup(message, success=True):
    def _show():
        root = tk.Tk()
        root.withdraw()
        root.attributes('-topmost', True)
        if success:
            messagebox.showinfo("File Sorter", message)
        else:
            messagebox.showerror("File Sorter", message)
        root.destroy()
    
    thread = threading.Thread(target=_show, daemon=True)
    thread.start()
    thread.join()


def sort_and_notify():
    from core.mover import run_sorter
    try:
        config = load_config()
        run_sorter(config)
        save_config(config)
        show_popup("Sorting Complete")
    except Exception as e:
        show_popup(f"❌ Error: {e}", success=False)
        
        
def save_config(config):
    config_path = get_base_dir() / "config.json"
    config_path.write_text(json.dumps(config, indent=4))