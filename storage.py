import json

def default_data():
    return {"expenses":[], "rules":{}}

def save_records(records):
    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(records, f, indent = 2)