import json

FILE_PATH = "main.json"


def load_data():
    try:
        with open(FILE_PATH, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        print("warning: corrupted json file...starting fresh")
        return {}


def save_data(data):
  
    with open(FILE_PATH, "w") as file:
        data_saved = json.dump(data, file, indent=4)
        if data_saved:
            return True
        return False
    