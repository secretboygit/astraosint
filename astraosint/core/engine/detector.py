def detect_target(target: str):
    if "@" in target:
        return "email"
    elif target.startswith("http") or "." in target:
        return "domain"
    else:
        return "file"
