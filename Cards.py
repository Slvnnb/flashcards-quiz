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

    result = []
    for i in range(nb_questions):
        card = random.choices(deck, weights=weights, k=1)[0]
        pos = deck.index(card)
        deck.pop(pos)
        weights.pop(pos)
        result.append(words[card])

    return result, data

