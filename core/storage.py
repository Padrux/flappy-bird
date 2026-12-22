import json
import os

# File where best score is saved, next to main.py
SAVE_FILE = "best_score.json"

def load_best_score():
    # No save file yet? First time playing, best is 0
    if not os.path.exists(SAVE_FILE):
        return 0
    try:
        with open(SAVE_FILE, "r") as file:  # "r" = read mode
            data = json.load(file)           # turn JSON text into dict
            return data.get("best_score", 0) # get value, or 0 if missing
    except (json.JSONDecodeError, OSError):
        return 0  # file corrupted? Don't crash, start at 0

def save_best_score(score):
    # "w" = write mode, creates file if not exists, overwrites if exists
    with open(SAVE_FILE, "w") as file:
        json.dump({"best_score": score}, file)  # turn dict into JSON text