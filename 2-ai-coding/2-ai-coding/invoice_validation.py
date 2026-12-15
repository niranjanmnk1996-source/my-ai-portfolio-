import json

FIELDS = {"name", "date", "amount", "category"}

def validate(raw):
    obj = json.loads(raw)
    if not isinstance(obj, dict) or set(obj) != FIELDS:
        raise ValueError("Expected exactly name, date, amount, category")
    for key in ("name", "date", "category"):
        if not isinstance(obj[key], str) or not obj[key].strip():
            raise ValueError(f"Invalid {key}")
    if type(obj["amount"]) not in (int, float) or not 0 <= obj["amount"] < float("inf"):
        raise ValueError("Invalid amount")
    return obj
