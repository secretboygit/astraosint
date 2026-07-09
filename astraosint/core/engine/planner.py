def detect_target_type(target: str):
    if "@" in target:
        return "email"
    elif target.startswith("http"):
        return "url"
    elif "." in target:
        return "domain"
    else:
        return "unknown"
