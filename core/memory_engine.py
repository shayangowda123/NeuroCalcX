import json
import os

FILE = "data/history.json"

def load_memory():

    if not os.path.exists(FILE):
        return []

    with open(FILE, "r") as f:
        return json.load(f)

def save_memory(user, result):

    history = load_memory()

    history.append({
        "query": user,
        "result": result
    })

    with open(FILE, "w") as f:
        json.dump(history, f, indent=4)

def get_last_result():

    history = load_memory()

    if history:

        last = history[-1]["result"]

        return last

    return None