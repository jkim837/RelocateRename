# Responsible for applying keyword stripping and numbering to a filename.
# Only changes if numbering format changes (e.g. 01_ → 001_).


def format_number(n):
    return f"{n:02d}_" # format


def strip_keyword(item, rule):
    if "keyword" not in rule:
        return item.name
    keyword = rule["keyword"]
    if item.name.startswith(keyword):
        return item.name[len(keyword):]
    return item.name


def apply_numbering(name, number):
    return format_number(number) + name


def resolve_new_name(item, rule, config):
    # strip keyword first if applicable
    name = strip_keyword(item, rule)

    # then apply numbering if enabled
    if not rule.get("number"):
        return name
    from core.counter import increment_counter
    destination = rule["destination"]
    number = increment_counter(config, destination)
    return apply_numbering(name, number)