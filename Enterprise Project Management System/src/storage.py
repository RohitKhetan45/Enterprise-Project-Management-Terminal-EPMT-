import json
import os

DATA_DIR = "data"
DATA_FILE = os.path.join(DATA_DIR, "project_records.json")

def load_project_records():
    """
    Loads project data from the JSON file.
    """
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)

    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    return {}

def save_project_records(data):
    """
    Saves the current state of projects to the JSON file.
    """
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=2)
