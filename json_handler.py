import json

FILE_PATH = "japanese_words.json"


def load_json():
    with open(FILE_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    return data


def save_json(data):
    with open(FILE_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

