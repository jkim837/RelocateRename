import re


def matches_rule(item, rule):
    if "extension" in rule:
        return item.suffix == rule["extension"]
    if "starts_with" in rule:
        return item.name.startswith(rule["starts_with"])
    if "contains" in rule:
        return rule["contains"] in item.name
    if "regex" in rule:
        return bool(re.search(rule["regex"], item.name))
    if "regex_start" in rule:
        return bool(re.match(rule["regex_start"], item.name))
    if "keyword" in rule:
        return item.name.startswith(rule["keyword"])
    return False