import json
import os


def load_json(filepath):
    if not os.path.exists(filepath):
        return []
    try:
        with open(filepath, 'r') as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []


def save_json(filepath, data):
    with open(filepath, 'w') as file:
        json.dump(data, file, indent=4)

# PASTIKAN FUNGSI INI ADA DI PALING BAWAH


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')
