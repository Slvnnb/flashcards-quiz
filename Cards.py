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



def add_flashcards():

    with open("japanese_words.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    nb_new_cards = int(input("How many cards do you want to add ? "))

    for i in range(nb_new_cards):

        print(f"===== Card number {i+1} =====")   
        card_name = input("Whats is the name of your card ? ")
        kanji = input("Enter the Kanji: ")
        hiragana = input("Hiragana writting: ")
        traduction = input("What is the traduction of your word ? ")
        meaning = input("And finally what's the meaning ? ")

        data["Japanese_Words"]["Beginner"][card_name] = {
            "Kanji": kanji,
            "Hiragana": hiragana,
            "Traduction": traduction,
            "Sens": meaning,
            "Error": 0}

        with open("japanese_words.json", "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        

        
        


