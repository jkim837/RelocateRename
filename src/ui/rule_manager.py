# Responsible for all rule logic (add, delete, reorder, query)


def add_rule(config, rule_type, value, destination, certain, number=False):
    new_rule = {
        rule_type: value,
        "destination": destination,
        "certain": certain,
        "number": number
    }
    config["rules"].append(new_rule)


def delete_rule(config, index):
    config["rules"].pop(index)


def move_up(config, index):
    if index == 0:
        return
    config["rules"][index], config["rules"][index - 1] = config["rules"][index - 1], config["rules"][index]


def move_down(config, index):
    if index == len(config["rules"]) - 1:
        return
    config["rules"][index], config["rules"][index + 1] = config["rules"][index + 1], config["rules"][index]


def reorder_rule(config, from_index, to_index):
    rule = config["rules"].pop(from_index)
    config["rules"].insert(to_index, rule)


def is_numbered_destination(config, destination):
    return any(
        r.get("number") and r["destination"] == destination
        for r in config["rules"]
    )


def get_watch_folder(config):
    return config["watch_folder"]


def get_unmatched_folder(config):
    return config["unmatched_folder"]


def set_watch_folder(config, path):
    config["watch_folder"] = path


def set_unmatched_folder(config, path):
    config["unmatched_folder"] = path


def edit_rule(config, index, rule_type, value, destination, certain, number):
    rule = config["rules"][index]
    # remove old type key
    for key in ["extension", "starts_with", "contains", "regex", "regex_start", "keyword"]:
        rule.pop(key, None)
    rule[rule_type] = value
    rule["destination"] = destination
    rule["certain"] = certain
    rule["number"] = number
    