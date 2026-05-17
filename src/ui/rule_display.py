# Responsible for UI display of rules only


def get_rule_display(rule):
    if "extension" in rule:
        label = f"[EXT]         {rule['extension']}  →  {rule['destination']}"
    elif "starts_with" in rule:
        label = f"[STARTS]      {rule['starts_with']}  →  {rule['destination']}"
    elif "contains" in rule:
        label = f"[CONTAINS]    {rule['contains']}  →  {rule['destination']}"
    elif "regex" in rule:
        label = f"[REGEX]       {rule['regex']}  →  {rule['destination']}"
    elif "regex_start" in rule:
        label = f"[REGEX_START] {rule['regex_start']}  →  {rule['destination']}"
    elif "keyword" in rule:
        label = f"[KEYWORD]     {rule['keyword']}  →  {rule['destination']}"
    else:
        return "Unknown rule"

    label += "  [#]" if rule["number"] else "  [ ]"
    return label


def get_rule_types():
    return ["extension", "starts_with", "contains", "regex", "regex_start", "keyword"]