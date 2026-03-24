import json
import os

METADATA_FILE = "metadata.json"

def load_metadata():
    if not os.path.exists(METADATA_FILE):
        return {}

    with open(METADATA_FILE, "r") as f:
        return json.load(f)

def save_metadata(data):
    with open(METADATA_FILE, "w") as f:
        json.dump(data, f, indent=4)