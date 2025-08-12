import json
from datetime import datetime

def now_iso():
    return datetime.utcnow().isoformat() + "Z"

def save_json(path, obj):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)
