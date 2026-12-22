import json
import random


def cards_generator(nb_questions):
    with open("japanese_words.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    words = data["Japanese_Words"]["Beginner"]
    deck = list(words.keys())

    weights = []
    for key in deck:
        weights.append(words[key]["Error"] + 1)

    cards = random.choices(deck, weights=weights, k=nb_questions)
    result = []
    for key in cards:
        result.append(words[key])

    return result, data

