import json
import os
from datetime import datetime


def save_report(target, data):
    os.makedirs("storage/exports", exist_ok=True)

    safe_target = target.replace("/", "_").replace(" ", "_")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"storage/exports/{safe_target}_{timestamp}.json"

    with open(filename, "w") as f:
        json.dump(data, f, indent=4, default=str)

    return filename
