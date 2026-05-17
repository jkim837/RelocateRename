# Responsible for window, widgets, and buttons only

import tkinter as tk
from ui.config_manager import load_config, save_config
from ui.rule_display import get_rule_display, get_rule_types
from ui.rule_manager import get_watch_folder, get_unmatched_folder, edit_rule
from ui.ui_actions import (
    on_drag_start, on_drag_motion, on_drag_release,
    on_move_up, on_move_down, on_delete, on_save, on_add_rule
)
from core.reorganiser import reorganise_folder, reorganise_all


def refresh_listbox():
    listbox.delete(0, tk.END)
    for rule in config["rules"]:
        listbox.insert(tk.END, get_rule_display(rule))


# ── Add Rule Popup ─────────────────────────────────────────────────
def open_add_rule():
    popup = tk.Toplevel(root)
    popup.title("Add Rule")
    popup.geometry("420x250")

    tk.Label(popup, text="Rule Type").grid(row=0, column=0, padx=10, pady=5, sticky="w")
    rule_type = tk.StringVar(value="extension")
    tk.OptionMenu(popup, rule_type, *get_rule_types()).grid(row=0, column=1, padx=10, pady=5)

    tk.Label(popup, text="Value").grid(row=1, column=0, padx=10, pady=5, sticky="w")
    value_entry = tk.Entry(popup, width=30)
    value_entry.grid(row=1, column=1, padx=10, pady=5)

    tk.Label(popup, text="Destination").grid(row=2, column=0, padx=10, pady=5, sticky="w")
    dest_entry = tk.Entry(popup, width=30)
    dest_entry.grid(row=2, column=1, padx=10, pady=5)

    tk.Label(popup, text="Certain?").grid(row=3, column=0, padx=10, pady=5, sticky="w")
    certain_var = tk.BooleanVar(value=True)
    tk.Checkbutton(popup, variable=certain_var).grid(row=3, column=1, padx=10, pady=5, sticky="w")

    tk.Label(popup, text="Number files?").grid(row=4, column=0, padx=10, pady=5, sticky="w")
    number_var = tk.BooleanVar(value=False)
    tk.Checkbutton(popup, variable=number_var).grid(row=4, column=1, padx=10, pady=5, sticky="w")

    tk.Button(popup, text="Add", command=lambda: on_add_rule(
        config, rule_type.get(), value_entry.get(),
        dest_entry.get(), certain_var.get(),
        number_var.get(), refresh_listbox, popup
    )).grid(row=5, column=1, padx=10, pady=10, sticky="e")



# ── Edit Rule Popup ────────────────────────────────────────────────
def open_edit_rule():
    sel = listbox.curselection()
    if not sel:
        return
    index = sel[0]
    rule = config["rules"][index]

    # find current type and value
    current_type = next(k for k in ["extension", "starts_with", "contains", "regex", "regex_start"] if k in rule)
    current_value = rule[current_type]

    popup = tk.Toplevel(root)
    popup.title("Edit Rule")
    popup.geometry("420x250")

    tk.Label(popup, text="Rule Type").grid(row=0, column=0, padx=10, pady=5, sticky="w")
    rule_type = tk.StringVar(value=current_type)
    tk.OptionMenu(popup, rule_type, *get_rule_types()).grid(row=0, column=1, padx=10, pady=5)

    tk.Label(popup, text="Value").grid(row=1, column=0, padx=10, pady=5, sticky="w")
    value_entry = tk.Entry(popup, width=30)
    value_entry.insert(0, current_value)
    value_entry.grid(row=1, column=1, padx=10, pady=5)

    tk.Label(popup, text="Destination").grid(row=2, column=0, padx=10, pady=5, sticky="w")
    dest_entry = tk.Entry(popup, width=30)
    dest_entry.insert(0, rule["destination"])
    dest_entry.grid(row=2, column=1, padx=10, pady=5)

    tk.Label(popup, text="Certain?").grid(row=3, column=0, padx=10, pady=5, sticky="w")
    certain_var = tk.BooleanVar(value=rule["certain"])
    tk.Checkbutton(popup, variable=certain_var).grid(row=3, column=1, padx=10, pady=5, sticky="w")

    tk.Label(popup, text="Number files?").grid(row=4, column=0, padx=10, pady=5, sticky="w")
    number_var = tk.BooleanVar(value=rule["number"])
    tk.Checkbutton(popup, variable=number_var).grid(row=4, column=1, padx=10, pady=5, sticky="w")

    def save_edit():
        edit_rule(config, index, rule_type.get(), value_entry.get(),
                  dest_entry.get(), certain_var.get(), number_var.get())
        refresh_listbox()
        popup.destroy()

    tk.Button(popup, text="Save", command=save_edit).grid(row=5, column=1, padx=10, pady=10, sticky="e")


# ── Reorganise Popup ───────────────────────────────────────────────
def open_reorganise():
    popup = tk.Toplevel(root)
    popup.title("Reorganise")
    popup.geometry("420x300")

    tk.Label(popup, text="Reorganise a folder to close numbering gaps.").pack(pady=10)

    tk.Button(popup, text="Reorganise All Folders", command=lambda: (
        reorganise_all(config),
        save_config(config),
        status_label.config(text="All folders reorganised."),
        popup.destroy()
    )).pack(pady=5)

    tk.Label(popup, text="— or pick a folder —").pack(pady=5)

    destinations = [r["destination"] for r in config["rules"] if r.get("number")]
    if not destinations:
        tk.Label(popup, text="No numbered rules found.", fg="grey").pack()
        return

    selected = tk.StringVar(value=destinations[0])
    tk.OptionMenu(popup, selected, *destinations).pack(pady=5)

    tk.Button(popup, text="Reorganise Selected", command=lambda: (
        reorganise_folder(config, selected.get()),
        save_config(config),
        status_label.config(text=f"Reorganised: {selected.get()}"),
        popup.destroy()
    )).pack(pady=5)


# ── Window Setup ───────────────────────────────────────────────────
config = load_config()

root = tk.Tk()
root.title("File Sorter Rules")
root.geometry("800x600")

# ── Folder Settings ────────────────────────────────────────────────
folder_frame = tk.Frame(root)
folder_frame.pack(padx=10, pady=5, fill="x")

tk.Label(folder_frame, text="Watch Folder").grid(row=0, column=0, padx=5, pady=3, sticky="w")
watch_entry = tk.Entry(folder_frame, width=80)
watch_entry.insert(0, get_watch_folder(config))
watch_entry.grid(row=0, column=1, padx=5, pady=3)

tk.Label(folder_frame, text="Unmatched Folder").grid(row=1, column=0, padx=5, pady=3, sticky="w")
unmatched_entry = tk.Entry(folder_frame, width=80)
unmatched_entry.insert(0, get_unmatched_folder(config))
unmatched_entry.grid(row=1, column=1, padx=5, pady=3)

# ── Rule List ──────────────────────────────────────────────────────
listbox = tk.Listbox(root, width=100, height=15)
listbox.pack(padx=10, pady=10)
listbox.bind("<ButtonPress-1>",   lambda e: on_drag_start(e, listbox))
listbox.bind("<B1-Motion>",       lambda e: on_drag_motion(e, listbox))
listbox.bind("<ButtonRelease-1>", lambda e: on_drag_release(e, config, listbox, refresh_listbox))

# ── Buttons ────────────────────────────────────────────────────────
btn_frame = tk.Frame(root)
btn_frame.pack()

tk.Button(btn_frame, text="⬆ Up",          command=lambda: on_move_up(config, listbox, refresh_listbox)).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="⬇ Down",        command=lambda: on_move_down(config, listbox, refresh_listbox)).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="➕ Add",         command=open_add_rule).grid(row=0, column=2, padx=5)
tk.Button(btn_frame, text="❌ Delete",      command=lambda: on_delete(config, listbox, refresh_listbox)).grid(row=0, column=3, padx=5)
tk.Button(btn_frame, text="✏️ Edit",         command=open_edit_rule).grid(row=0, column=4, padx=5)
tk.Button(btn_frame, text="🔢 Reorganise",  command=open_reorganise).grid(row=0, column=5, padx=5)
tk.Button(btn_frame, text="💾 Save",        command=lambda: on_save(config, status_label, watch_entry, unmatched_entry)).grid(row=0, column=6, padx=5)

status_label = tk.Label(root, text="")
status_label.pack()

refresh_listbox()
root.mainloop()