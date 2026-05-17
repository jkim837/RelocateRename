# Responsible for handling user actions (button clicks, drag and drop)

from ui.rule_manager import add_rule, delete_rule, move_up, move_down, reorder_rule, set_unmatched_folder, set_watch_folder
from ui.config_manager import save_config

# tracks drag state
_drag_start_index = None


# ── Drag and Drop ──────────────────────────────────────────────────
def on_drag_start(event, listbox):
    global _drag_start_index
    _drag_start_index = listbox.nearest(event.y)


def on_drag_motion(event, listbox):
    i = listbox.nearest(event.y)
    if i != _drag_start_index:
        listbox.selection_clear(0, "end")
        listbox.selection_set(i)


def on_drag_release(event, config, listbox, refresh_listbox):
    global _drag_start_index
    if _drag_start_index is None:
        return
    target = listbox.nearest(event.y)
    if target != _drag_start_index:
        reorder_rule(config, _drag_start_index, target)
        refresh_listbox()
        listbox.select_set(target)
    _drag_start_index = None


# ── Buttons ────────────────────────────────────────────────────────
def on_move_up(config, listbox, refresh_listbox):
    selected = listbox.curselection()
    if not selected:
        return
    i = selected[0]
    move_up(config, i)
    refresh_listbox()
    listbox.select_set(i - 1)


def on_move_down(config, listbox, refresh_listbox):
    selected = listbox.curselection()
    if not selected:
        return
    i = selected[0]
    move_down(config, i)
    refresh_listbox()
    listbox.select_set(i + 1)


def on_delete(config, listbox, refresh_listbox):
    selected = listbox.curselection()
    if not selected:
        return
    delete_rule(config, selected[0])
    refresh_listbox()


def on_save(config, status_label, watch_entry, unmatched_entry):
    set_watch_folder(config, watch_entry.get())
    set_unmatched_folder(config, unmatched_entry.get())
    save_config(config)
    status_label.config(text="Saved!")


def on_add_rule(config, rule_type, value, destination, certain, number, refresh_listbox, popup):
    add_rule(config, rule_type, value, destination, certain, number)
    refresh_listbox()
    popup.destroy()