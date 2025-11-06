# utils/storage.py
import json
import os

DATA_FILE = "images.json"

def load_images():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)

            # Si el JSON tiene formato {"images": [...]}
            if isinstance(data, dict) and "images" in data:
                return data["images"]

            # Si por error el archivo solo tiene lista
            if isinstance(data, list):
                return data

    return []  # siempre regresamos lista

def save_images(images):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump({"images": images}, f, indent=4)
